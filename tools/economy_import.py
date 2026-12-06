"""Public-source import for Šluknov. Build in staging via tools/update.py."""
import argparse
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import time
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urljoin
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
TOWN = '562858'
ICO = '00261688'
CAT = 'https://csu.gov.cz/produkty/databaze-mos-otevrena-data'
MOS = 'https://opendata.csu.gov.cz/soubory/od/od_mos01/'
RES = 'https://data.csu.gov.cz/opendata/sady/{}/distribuce/csv'
MFIN = 'https://monitor.statnipokladna.gov.cz/api/ucetni-jednotka/00261688/monitoring?obdobi='
RENT = 'https://mf.gov.cz/cs/rozpoctova-politika/podpora-projektoveho-rizeni/cenova-mapa/cenova-mapa-infografika'
MPSV = 'https://data.mpsv.cz/portal/api/reports/by-table/evid_pno_adresa_agr_frz_odata/'
LABOUR = MPSV+'data/csv?fileName=podil_nezamestnanych_osob_trvala_kontaktni_adresa_data&unbounded=true'
POINTS = 'https://tabule.portabo.cz/api/v1-tabule/cis/GetStations'
TRAIN = 'https://jr.kr-ustecky.cz/PortalJR_DATA/928/20251214/U28Mn-251214-%282265_92%29z.pdf'
FIN = {2024: 'https://www.mestosluknov.cz/gallery/clanky15445/zaverecny_ucet.pdf',
       2025: 'https://www.mestosluknov.cz/gallery/clanky15941/zaverecny_ucet.pdf'}
CODES = set('040310 070700 071000 150160 121800 160100 160510 160560 160570 160590 200402 200602 200702 200802 500020 501000 410402 420402 410701 420701 410702 420702 410709 420709 410713 420713'.split())
SERIES_CODES = {'4200':'200402','4220':'200602','4430':'200702','4440':'200802'}
ENDPOINT = 'data/evidence/economy.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def retry_read(reader):
    """Retry transient transfers before publishing any partial response."""
    for attempt in range(3):
        try:
            return reader()
        except (OSError, EOFError, URLError) as exc:
            status=getattr(exc,'code',None)
            if attempt==2 or (status and status<500 and status not in (408,429)):
                raise
            time.sleep(2**attempt)


def cached_write(path, data):
    with NamedTemporaryFile('wb',dir=path.parent,delete=False) as out:
        out.write(data)
    Path(out.name).replace(path)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a' and (url := dict(attrs).get('href')):
            self.urls.append(url)


class Sources:
    def __init__(self, cache):
        self.cache = cache
        self.manifest = {}
        if cache:
            cache.mkdir(exist_ok=True, parents=True)

    def bytes(self, key, url):
        path = self.cache / key if self.cache else None
        if path and path.exists():
            data = path.read_bytes()
        else:
            def read_all():
                with urlopen(Request(url, headers={'User-Agent':'SluknovAtlas/0.8'}), timeout=180) as res:
                    return res.read()
            data=retry_read(read_all)
            if path:
                cached_write(path,data)
        self.manifest[key] = {'url':url, 'sha256':sha(data)}
        return data

    def rows(self, key, url):
        # Cache only the matching lines and a digest of the complete distribution.
        local = self.cache / key if self.cache else None
        digest = self.cache / (key+'.sha') if self.cache else None
        if local and local.exists() and digest.exists():
            selected = local.read_bytes()
            full_hash = digest.read_text().strip()
        else:
            def stream_selection():
                h = hashlib.sha256()
                with urlopen(Request(url, headers={'User-Agent':'SluknovAtlas/0.8'}), timeout=180) as res:
                    header = res.readline()
                    h.update(header)
                    keep = [header]
                    tail = b''
                    while block := res.read(1024*1024):
                        h.update(block)
                        lines = (tail+block).split(b'\n')
                        tail = lines.pop()
                        keep.extend(line+b'\n' for line in lines if b'"562858"' in line)
                    if b'"562858"' in tail:
                        keep.append(tail)
                return b''.join(keep), h.hexdigest()
            selected,full_hash=retry_read(stream_selection)
            if local:
                cached_write(local,selected)
                cached_write(digest,full_hash.encode())
        self.manifest[key] = {'url':url,'sha256':full_hash}
        return list(csv.DictReader(io.StringIO(selected.decode('utf-8-sig'))))

    def links(self, key, url):
        parser = Links()
        parser.feed(self.bytes(key,url).decode('utf-8'))
        return sorted({urljoin(url,path) for path in parser.urls})


def mos_records(src):
    urls = [u for u in src.links('mos-page.html', CAT) if re.fullmatch(re.escape(MOS)+r'mos_data_\d{4}\.csv',u)]
    if not urls:
        raise ValueError('Missing annual MOS files')
    def one(url):
        key = url.rsplit('/',1)[1]
        year = key[-8:-4]
        values = {}
        for row in src.rows(key,url):
            if row['koduzemi'] != TOWN:
                continue
            if row['rok'] != year:
                raise ValueError(key)
            code = row['kodukaz']
            if code in CODES:
                if code in values:
                    raise ValueError(f'Duplicate {key} {code}')
                values[code] = row['hodnota '].strip()
        if not values:
            raise ValueError(f'No town records in {key}')
        return year,values
    with ThreadPoolExecutor(3) as pool:
        return dict(pool.map(one,urls))


def res_records(src):
    output = {}
    for key, dim in [('RES03QOBCE','KATP'),('RES02QNACEOBCE','CZNACERES2025')]:
        table = {}
        for r in src.rows(key, RES.format(key)):
            if r['UZ25.OBEC'] != TOWN or r['UZ25.KRAJ'] != 'CZ042':
                continue
            code, ind = r[dim],r['IndicatorType']
            if key=='RES03QOBCE' and code!='0':
                continue
            if ind not in ('4958_reg','4958_akt'):
                continue
            if r['Kraje a obce-Obec']!='Šluknov':
                raise ValueError('RES municipality identity')
            v=Decimal(r['Hodnota'])
            if v!=int(v) or v<0:
                raise ValueError('Invalid registry count')
            entry = table.setdefault(r['CasQ'],{}).setdefault(code, {})
            if ind in entry:
                raise ValueError('Duplicate RES cell')
            entry[ind] = int(v)
            entry['label'] = r['Počet zaměstnanců' if dim=='KATP' else 'Odvětví ekonomické činnosti CZ-NACE 2025']
        if not table:
            raise ValueError('RES filter returned no rows')
        output[key] = table
    return output


def rent_records(src):
    from openpyxl import load_workbook
    urls = [u for u in src.links('rent-page.html',RENT) if re.search(r'/20\d\d-11-\d\d_Cenova-mapa[^/]*\.xlsx$',u)]
    result = {}
    for url in urls:
        key = url.rsplit('/',1)[1]
        year = key[:4]
        wb = load_workbook(io.BytesIO(src.bytes(key,url)),read_only=True,data_only=True)
        try:
            sheet = wb['Cenové mapy nájemného']
            rows = enumerate(sheet.values,1)
            _, header=next(rows)
            if header[3]!='Kód obce' or header[14]!='VK' or not str(header[15]).startswith('Nájemné referenčního bytu'):
                raise ValueError(f'Unrecognised rent schema: {key}')
            matched = [(i,r) for i,r in rows if str(r[3])==TOWN and r[2]=='Šluknov' and not r[1]]
            if len(matched)!=1 or year in result:
                raise ValueError(f'Ambiguous rent observation: {key}')
            i,r = matched[0]
            if r[14]!=2 or not (0 < r[16] <= r[15] <= r[17]) or r[22] not in range(1,6):
                raise ValueError(key)
            result[year]={'file':key,'row':i,'rent':r[15],'lower':r[16],'upper':r[17],'coverage':r[22]}
        finally:
            wb.close()
    if not result:
        raise ValueError('Missing MF workbooks')
    return result


def monitor_records(src,last_year):
    result = {}
    for y in range(2022,last_year+1):
        key=f'mon-{y}.json'
        rows=json.loads(src.bytes(key,MFIN+str(y)[2:]+'12'))
        chosen={r['code']:r for r in rows if r['code'] in ('u6','u16','u22')}
        if ([chosen[k]['name'] for k in ('u6','u16','u22')] !=
            ['Saldo příjmů a výdajů po konsolidaci','Dluh','Pravidlo rozpočtové odpovědnosti (v %)']):
            raise ValueError('Monitoring method changed')
        if any(not isinstance(r['valueNumber'],(int,float)) for r in chosen.values()):
            raise ValueError(f'Incomplete annual monitoring {y}')
        result[str(y)]={k:r['valueNumber'] for k,r in chosen.items()}
    return result


def pdf_text(data):
    return subprocess.run(['pdftotext','-layout','-','-'],input=data,stdout=subprocess.PIPE,check=True).stdout.decode()


def finance_checks(src):
    result = {}
    for y,url in FIN.items():
        doc=pdf_text(src.bytes('account'+str(y)[2:]+'.pdf',url))
        if ICO not in doc or str(y) not in doc[:100]:
            raise ValueError('FIN identity')
        values={}
        for code in SERIES_CODES:
            found=re.findall(r'^.*?\s'+code+r'\s{2,}(.+)$',doc,re.M)
            if len(found)!=1:
                raise ValueError('FIN row '+code)
            cols=re.split(r'\s{2,}',found[0].strip())
            actual=cols[2].replace(' ','').replace(',','.')
            values[code]=str(Decimal(actual))
        result[str(y)]=values
    return result


def monthly(src):
    rows = csv.DictReader(io.StringIO(src.bytes('pno',LABOUR).decode('utf-8-sig')),delimiter=';')
    src.bytes('pnometa',MPSV+'schema/csv?fileName=podil_nezamestnanych_osob_trvala_kontaktni_adresa_metadata')
    result={}
    for r in rows:
        if r['obec_kod']!=TOWN:
            continue
        if r['obec']!='Šluknov':
            raise ValueError('MPSV identity')
        group=result.setdefault(r['rozhodne_datum'],{})
        sex=r['uchazec_pohlavi']
        if sex in group or sex not in ('M','Ž'):
            raise ValueError('MPSV group')
        group[sex]={k:int(r[k]) for k in ('pocet_obyvatel_vek_15_64','pocet_uchazeci_dosazitelni_trvala','pocet_uchazeci_v_evidenci_trvala')}
    if not result or any(set(g)!={'M','Ž'} for g in result.values()):
        raise ValueError('Incomplete monthly data')
    return result


def inside_ring(p, ring):
    x,y=p
    hit=False
    for (x1,y1),(x2,y2) in zip(ring,ring[1:]):
        if (y1>y)!=(y2>y) and x < x1+(y-y1)*(x2-x1)/(y2-y1):
            hit=not hit
    return hit


def stops(src):
    boundary=json.loads((ROOT/'data/ruian.json').read_text())['boundary'][0]['geometry']
    polys=boundary['coordinates'] if boundary['type']=='MultiPolygon' else [boundary['coordinates']]
    result={}
    for s in json.loads(src.bytes('duks',POINTS))['ItemList']:
        p=(s['Longitude'],s['Latitude'])
        if all(isinstance(v,(int,float)) and math.isfinite(v) for v in p) and any(
            inside_ring(p,poly[0]) and not any(inside_ring(p,h) for h in poly[1:]) for poly in polys):
            key=f"{s['Node']}/{s['Post']}"
            if key in result and result[key]!=s:
                raise ValueError(f'Duplicate stop {key}')
            result[key]=s
    if '2265/92' not in result:
        raise ValueError('Timetable starting stop absent from geometry')
    return [result[k] for k in sorted(result)]


def timetable(src):
    doc=pdf_text(src.bytes('train.pdf',TRAIN))
    if 'Zastávka: Šluknov zastávka' not in doc or '14.12.2025 do 12.12.2026' not in doc or 'U28' not in doc:
        raise ValueError('Unexpected stop timetable')
    places=['Velký Šenov','Lipová u Šluknova','Mikulášovice dolní nádraží','Dolní Poustevna','Sebnitz (Sachs)','Bad Schandau','Děčín hlavní nádraží']
    result={}
    for name in places:
        match=re.search(r'(\d+) '+re.escape(name)+r'\s{2,}',doc)
        if not match:
            raise ValueError(name)
        result[name]=int(match.group(1))
    return result


def check_coverage(previous,candidate):
    """Previously published observations must survive an unattended refresh."""
    for key,series in previous['series'].items():
        old={p for p,v,_ in series['points'] if v is not None}
        new={p for p,v,_ in candidate['series'][key]['points'] if v is not None}
        missing=old-new
        if missing:
            raise ValueError(f'Review lost published observations: {key} {sorted(missing)}')


def refresh(cache=None):
    src=Sources(cache)
    observations=mos_records(src)
    defs=csv.DictReader(io.StringIO(src.bytes('ind.csv',MOS+'mos_ukaz.csv').decode('utf-8-sig')))
    dictionary={r['kodukaz']:r for r in defs if r['kodukaz'] in CODES}
    historical=json.loads(src.bytes('year2014','https://data.mpsv.cz/od/soubory/nezamestnanost-v-obcich/nezamestnanost-v-obcich-12-2024.json'))
    matches=[r for r in historical['polozky'] if r['obec']=='Obec/'+TOWN]
    if len(matches)!=1:
        raise ValueError('Historical MPSV identity')
    ares=json.loads(src.bytes('ares.json','https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/'+ICO))
    if (ares['ico'],str(ares['sidlo']['kodObce']),ares['obchodniJmeno'])!=(ICO,TOWN,'Město Šluknov'):
        raise ValueError('ARES municipal accounting identity')
    evidence={'identity':{'ico':ICO,'municipality':TOWN,'name':ares['obchodniJmeno']},'labour_check':matches[0],'retrieved':date.today().isoformat(),'municipality':TOWN,'ico':ICO,'mos':observations,
              'dictionary':dictionary,'res':res_records(src),'rent':rent_records(src),
              'monitor':monitor_records(src,max(map(int,observations))),'fin':finance_checks(src),
              'monthly':monthly(src),'stops':stops(src),'timetable':timetable(src),'manifest':src.manifest}
    from economy import compile_economy
    candidate=compile_economy(evidence)
    dest=ROOT/ENDPOINT
    if dest.exists():
        previous=compile_economy(json.loads(dest.read_text(encoding='utf-8')))
        check_coverage(previous,candidate)
    with NamedTemporaryFile('w',dir=dest.parent,encoding='utf-8',delete=False) as out:
        json.dump(evidence,out,ensure_ascii=False,indent=2,sort_keys=True)
        out.write('\n')
    Path(out.name).replace(dest)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,help='Optional directory for reusable source snapshots')
    refresh(parser.parse_args().cache)
