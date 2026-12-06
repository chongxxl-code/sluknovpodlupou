"""Draw a deterministic stratified sample and reread the primary publications."""
import calendar, csv, hashlib, io, json, random, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
import openpyxl
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from climate import read_snapshot
from economy import load_economy
rng=random.Random(9501)
def obj(name):return json.loads((root/'data'/name).read_text())
geo=obj('ruian.json')
border=obj('evidence/border.json')
econ=obj('evidence/economy.json')
climate=read_snapshot()
eco=load_economy()
with zipfile.ZipFile(root/'data/climate-source.zip') as archive:
    manifest=json.loads(archive.read('manifest.json'))['files']
jobs=[]
def add(key,url,func):jobs.append((key,url,func))
def check(where,actual,published):return dict(locator=where,original=actual,atlas=published,match=actual==published)
for code in rng.sample([k for k,t in border['places'].items() if t['country']=='CZ'],2)+rng.sample([k for k,t in border['places'].items() if t['country']=='DE'],2):
    town=border['places'][code];years=rng.sample(sorted(town['years']),3)
    def population(blob,code=code,t=town,years=years):
        wb=openpyxl.load_workbook(io.BytesIO(blob),read_only=True,data_only=True)
        if t['country']=='CZ':
            rows={str(r[0]):r[13] for r in wb['CZ0421'].values if str(r[1])==code}
        else:
            it=iter(wb['Daten Gebietseinheit'].values);h=next(r for r in it if r[0]=='Schlüssel')
            row=next(r for r in it if str(r[0])==code and r[3:6]==('Bevölkerung','Bevölkerung','Insgesamt'))
            rows={y:row[h.index('FS '+y)] for y in years}
        wb.close();return [check(code+' / '+y,rows[y],t['years'][y]) for y in years]
    add('population-'+code,border['sources'][town['seriesFile']]['url'],population)
for station,elem,indicator in [('Šluknov','SRA','rain'),('Varnsdorf','TMI','frost')]:
    rows=climate['stations'][station][elem]; years=rng.sample([r for r in rows if indicator in r],2)
    f=next(k for k in manifest if k.endswith('-'+elem+'.csv') and ('11501049001' in k)==(station=='Šluknov'));fn='06:00' if elem=='SRA' else '20:00'
    def weather(blob,years=years,indicator=indicator,fn=fn):
        records=list(csv.DictReader(io.StringIO(blob.decode('utf-8-sig'))));out=[]
        for r in years:
            ds=[float(x['VALUE']) for x in records if x['DT'].startswith(str(r['year'])+'-') and x['TIMEFUNC']==fn and float(x['QUALITY'])==0]
            assert len(ds)==365+calendar.isleap(r['year'])
            actual=round(sum(ds),1) if indicator=='rain' else sum(x<0 for x in ds)
            out.append(check(str(r['year'])+' '+indicator,actual,r[indicator]))
        return out
    add(station+' '+elem,manifest[f]['url'],weather)
y=rng.choice(sorted(econ['monitor']));s=next(p[1] for p in eco['series']['debt']['points'] if p[0]==y)
add('MONITOR '+y,econ['manifest']['mon-'+y+'.json']['url'],lambda b:[check('u16 / 1 000 000',next(r['valueNumber'] for r in json.loads(b) if r['code']=='u16')/1e6,s)])
y2=rng.choice(sorted(econ['rent']));r=econ['rent'][y2]
def rent(b):
    w=openpyxl.load_workbook(io.BytesIO(b),read_only=True,data_only=True);v=next(row for row in w['Cenové mapy nájemného'].values if str(row[3])=='562858' and row[1] is None and row[14]==2);w.close()
    return [check(y2+' VK2 '+k,v[i],r[k]) for k,i in [('rent',15),('lower',16),('upper',17)]]
add('rent '+y2,econ['manifest'][r['file']]['url'],rent)
features=rng.sample(sorted(geo['streets'],key=lambda f:f['properties']['kod']),3)
def streets(b):
    bycode={x['properties']['kod']:x for x in json.loads(b)['features']}
    return [check(str(x['properties']['kod']),bycode[x['properties']['kod']]['properties']['nazev'],x['properties']['nazev']) for x in features]
add('streets',geo['urls']['streets'],streets)
def run(job):
    key,url,func=job
    with urlopen(url,timeout=120) as f:raw=f.read()
    return dict(stratum=key,url=url,sha256=hashlib.sha256(raw).hexdigest(),checks=func(raw))
with ThreadPoolExecutor(8) as pool:out=list(pool.map(run,jobs))
(root/'audit/sample.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
assert all(e['match'] for row in out for e in row['checks'])
print(sum(len(row['checks']) for row in out),'matched')
