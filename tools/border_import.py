"""Rebuild the seven-municipality extract from official releases and GeoNames."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import zipfile
from pathlib import Path
from urllib.request import urlretrieve

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/evidence/border.json'
PLACES = {
    '562858': ('Šluknov', 3065768), '14625560': ('Sohland an der Spree', 2831685),
    '14626410': ('Oppach', 2857182), '14626350': ('Neusalza-Spremberg', 2864265),
    '14626085': ('Ebersbach-Neugersdorf', 2933965), '562777': ('Rumburk', 3066578),
    '562581': ('Jiříkov', 3074119)}
SKI = {
    'age': r'Durchschnittsalter \(in Lebensjahren\)',
    'old': r'Altenquotient: Verhältnis der Personen im Alter von 65 Jahren\s+und älter zu Personen im Alter von 20 bis unter 65 Jahren \(in',
    'migration': r'Wanderungssaldo \(RBB, Gebietsgrenze\) je 1\.000',
    'work': 'Sozialversicherungspflichtig Beschäftigte am Arbeitsort',
    'factories': 'Betriebe des verarbeitenden Gewerbes mit 20 und mehr',
    'homes': r'Wohnungsbestand: Wohnungen \(Wohn-/Nichtwohngebäude, inkl\.',
    'schools': 'Grundschulen', 'nights': 'Übernachtungen in Beherbergungseinrichtungen',
    'residents': r'Bevölkerung zum 31\.12\.'}
MOS = {'child':'110930', 'residents':'110900','age':'113000', 'senior':'110990', 'net':'110600', 'business':'160100',
       'finished':'121800', 'seats':'150160', 'beds':'170201'}
SKI_URL = 'https://www.statistik.sachsen.de/download/regional/statistik-sachsen_ski_'
MOS_URL = 'https://opendata.csu.gov.cz/soubory/od/od_mos01/mos_data_2024.csv'

def extract(cache):
    cache.mkdir(parents=True, exist_ok=True)
    manifest = {}
    def obtain(key, url):
        path = cache / key
        if not path.exists():
            tmp = path.with_suffix('.partial')
            urlretrieve(url, tmp)
            tmp.replace(path)
        with path.open('rb') as src:
            digest = hashlib.file_digest(src, 'sha256').hexdigest()
        manifest[key] = {'url':url, 'sha256':digest}
        return path
    towns = {k:{'name':n,'geonames':g,'country':'CZ' if len(k)==6 else 'DE',
                'years':{},'profile':{}} for k,(n,g) in PLACES.items()}
    urls = json.loads((ROOT/'data/evidence/lau-files.json').read_text())
    for edition, url in sorted(urls.items()):
        wb = openpyxl.load_workbook(obtain(edition+'.xlsx',url),read_only=True,data_only=True)
        for country in ('CZ','DE'):
            rows = iter(wb[country].values)
            cols = list(next(rows))
            area = next(c for c in cols if c and 'TOTAL AREA' in c)
            for row in rows:
                code = str(row[cols.index('LAU CODE')])
                if code not in towns: continue
                value = row[cols.index('POPULATION')]
                if int(edition)-1 in towns[code]['years'] or not isinstance(value,int) or value<=0:
                    raise ValueError((edition,code,value))
                towns[code]['years'][int(edition)-1] = value
                if edition=='2025':
                    assert row[cols.index('PERIOD')]==2024 and area=='TOTAL AREA (m2)'
                    towns[code]['m2'] = round(row[cols.index(area)])
        wb.close()
    with zipfile.ZipFile(obtain('cities.zip','https://download.geonames.org/export/dump/cities500.zip')) as z:
        ids = {str(t['geonames']):t for t in towns.values()}
        for line in z.open('cities500.txt'):
            row = line.decode().split('\t')
            if row[0] in ids:
                town = ids[row[0]]
                assert row[8]==town['country']
                town['point'] = list(map(float,row[4:6]))
    with obtain('mos.csv',MOS_URL).open(encoding='utf-8-sig',newline='') as f:
        codes = {v:k for k,v in MOS.items()}
        for row in csv.DictReader(f):
            code = row['koduzemi']
            if code in towns and row['kodukaz'] in codes:
                assert row['rok']=='2024'
                key=codes[row['kodukaz']]
                value=row['hodnota '].strip()
                assert key not in towns[code]['profile']
                towns[code]['profile'][key]=float(value.replace(',','.')) if re.fullmatch(r'-?\d+(?:[.,]\d+)?',value) else None
    for code,town in towns.items():
        assert len(town['years'])==len(urls) and 'point' in town
        if town['country']=='CZ':
            assert town['profile'].get('age',0)>0
            continue
        pdf = obtain(code+'.pdf',SKI_URL+code+'.pdf')
        doc = subprocess.check_output(['pdftotext','-layout',pdf,'-']).decode()
        for key,label in SKI.items():
            matches = re.findall(r'(?m)^\s*'+label+r'\s+2024\s+([\d.,-]+)\s',doc)
            if len(matches)!=1: raise ValueError((code,key,matches))
            value=matches[0]
            town['profile'][key] = None if value in ('.','-') else float(value.replace('.','').replace(',','.'))
        assert town['profile']['residents']==town['years'][2024]
    baseline = json.loads((ROOT/'data/demography.json').read_text())
    official = {r['year']:r['population'] for r in baseline['annual']}
    excluded={y for y,v in towns['562858']['years'].items() if v!=official[y]}
    if excluded!={2021,2022}: raise ValueError(('Review edition discrepancy',excluded))
    # National balances provide the same year-end concept over a longer interval.
    annual_url = 'https://csu.gov.cz/docs/107516/5d42e436-9eae-4818-8b44-d3f5f199c66f/cz0421.xlsx'
    czbook = openpyxl.load_workbook(obtain('annual.xlsx',annual_url),read_only=True,data_only=True)
    for town in towns.values():
        town['lau'] = town.pop('years')
        town['years'] = {}
    for r in czbook['CZ0421'].values:
        code=str(r[1])
        if code not in towns or not 1990<=int(r[0])<=2024: continue
        assert r[4]+r[5]-r[6]+r[7]-r[8]==r[13] and int(r[0]) not in towns[code]['years']
        towns[code]['years'][int(r[0])]=r[13]
    czbook.close()
    slugs={'14625560':'sohland-an-der-spree','14626085':'ebersbach-neugersdorf-stadt',
           '14626350':'neusalza-spremberg-stadt','14626410':'oppach'}
    for code,slug in slugs.items():
        key=slug+'.xlsx'
        url='https://www.bevoelkerungsmonitor.sachsen.de/download/RBV%20Gemeinden/rbv_gemeinde_'+key
        book=openpyxl.load_workbook(obtain(key,url),read_only=True,data_only=True)
        rows=iter(book['Daten Gebietseinheit'].values)
        headers=next(r for r in rows if r[0]=='Schlüssel')
        town=towns[code]
        town['seriesFile']=key
        children=[]
        for r in rows:
            if str(r[0])!=code or r[5]!='Insgesamt': continue
            if r[3:5]==('Bevölkerung','Bevölkerung'):
                town['years']={y:r[headers.index('FS '+str(y))] for y in range(1990,2025)}
            last=r[headers.index('FS 2024')]
            if r[3:5]==('AG1','65 und mehr'): town['profile']['senior']=last
            if r[3]=='AG2' and r[4] in ('unter 6','6 bis unter 15'): children.append(last)
        assert len(children) in (0,2)
        town['profile']['child']=sum(children) if children else None
        book.close()
    for town in towns.values():
        town.setdefault('seriesFile','annual.xlsx')
        assert set(town['years'])==set(range(1990,2025))
        assert town['years'][2024]==town['lau'][2024]==town['profile']['residents']
        assert 0<(town['profile']['child'] or 0)+town['profile']['senior']<town['years'][2024]
    state_url = ('https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer/19/query'
                 '?where=1%3D1&outFields=kod%2Cnazev&returnGeometry=true&outSR=4326'
                 '&maxAllowableOffset=0.0001&geometryPrecision=5&f=geojson')
    state = obtain('state.geojson',state_url)
    clipped = json.loads(subprocess.check_output([
        'ogr2ogr','-f','GeoJSON','/vsistdout/',str(state),'-clipsrc',
        '14.36787','50.94102','14.62545','51.08142','-simplify','0.00012']))
    feature, = clipped['features']
    assert feature['properties']['kod']==1 and feature['geometry']['type']=='Polygon'
    rings = [[[round(x,5),round(y,5)] for x,y in ring] for ring in feature['geometry']['coordinates']]
    result={'czechArea':rings,'places':towns,'exclude':sorted(excluded),'sources':manifest}
    out=OUT.with_suffix('.tmp')
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    out.replace(OUT)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cache',type=Path,required=True)
    extract(parser.parse_args().cache)
