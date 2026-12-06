"""Extract and pin primary ČSÚ rows for municipality 562858."""
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import tempfile
import zipfile
from datetime import date
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT/'data/evidence/csu.json'
CODE = '562858'
URLS = {
 'census.zip':'https://csu.gov.cz/docs/107516/0c242a34-ca97-0209-581f-dde18a20a25f/170240-17data.zip',
 'lex.xlsx':'https://csu.gov.cz/docs/107508/b66d008f-cc3e-c40e-55f6-bc73ba1e73e6/17200124k5_06.xlsx?version=1.0',
 'annual0.xlsx':'https://csu.gov.cz/docs/107516/5d42e436-9eae-4818-8b44-d3f5f199c66f/cz0421.xlsx',
 'OBY02F.data':'https://data.csu.gov.cz/opendata/sady/OBY02F/distribuce/csv',
 'jan2025.pdf':'https://csu.gov.cz/docs/107855/30643a86-9bb2-a6ec-0134-44a01baadb33/obyvUK1_1_2025.pdf?version=1.0',
 'balance.pdf':'https://csu.gov.cz/docs/107855/ff14a54d-bafe-6e90-fc43-b3d0528ad5fa/mesta_ulk_2024.pdf?version=1.0'
}
AGE = {'2406VP014':'children_pct','2406VP1564':'working_age_pct','2406VP65AV':'senior_pct','5436':'mean'}
def derive(e):
    census={}
    for r in e['census']:
        year=int(r['rok'])
        row=census.setdefault(year,{'year':year,'source':'census'})
        key={'2406':'population','2409':'houses'}[r['stapro_kod']]
        if key in row or r['vuzemi_kod']!=CODE: raise ValueError('Duplicate or foreign census row')
        row[key]=int(r['hodnota'])
    if len(census)!=14 or any(len(row)!=4 for row in census.values()):raise ValueError('Incomplete census')
    r=e['lex']['values']
    if str(r[3]).replace(' ','')!=CODE or r[1]!='Šluknov':raise ValueError('Census level')
    census[2021]={'year':2021,'population':r[4],'houses':r[13],'source':'lex'}
    annual=[]; movement=[]
    for item in e['annual']:
        r=item['values']; y=int(r[0])
        if str(r[1])!=CODE or r[4]+r[5]-r[6]+r[7]-r[8]!=r[13]:raise ValueError('Balance mismatch')
        annual.append({'year':y,'date':f'{y}-12-31','population':r[13],'source':'annual'})
        if y>=2020:
            movement.append(dict(zip(('births','deaths','arrivals','departures'),r[5:9]),year=y,source='annual'))
    annual.sort(key=lambda r:r['year']);movement.sort(key=lambda r:r['year'])
    years=[r['year'] for r in annual]
    if years!=list(range(2015,years[-1]+1)) or years[-1]<2025:raise ValueError('Incomplete annual series')
    age={'source':'age','date':annual[-1]['date']}
    for r in e['age']:
        if r['UZ012345C']!=CODE or int(r['CasRB'])!=years[-1] or r['POHL2']!='0':raise ValueError('Age filter')
        key=AGE[r['IndicatorType']]
        if key in age:raise ValueError('Duplicate age row')
        age[key]=round(float(r['Hodnota']),1)
    if not set(AGE.values())<=age.keys():raise ValueError('Incomplete age data')
    old=e['jan'].split()
    if old!=['562858','Šluknov','2','846','2','783','5','629','40,0','42,8','41,4']:raise ValueError('Recheck 2025-01-01 PDF')
    pdf=re.split(r'\s{2,}',e['balance'].strip())
    vals=[int(v.replace(' ','')) for v in pdf[1:]]
    check=next(r for r in e['annual'] if int(r['values'][0])==2024)['values']
    if vals[:5]!=[check[i] for i in [4,5,6,7,8]] or vals[7]!=check[13]:raise ValueError('Regional PDF mismatch')
    return {'schema_version':2,'place':{'code':CODE,'name_cs':'Šluknov','name_de':'Schluckenau','level':'municipality'},
            'retrieved':e['retrieved'],'status':'primary_verified','census':[census[y] for y in sorted(census)],
            'annual':annual,'movement':movement,'age':age,'verified_snapshot':{'date':'2025-01-01','population':5629,'mean_age':41.4,'men':2846,'women':2783,'source':'jan'}}

def refresh(local=None):
    from openpyxl import load_workbook
    e={'retrieved':date.today().isoformat(),'files':{}}
    with tempfile.TemporaryDirectory() as folder:
        cache=Path(local or folder)
        for name,url in URLS.items():
            if name=='OBY02F.data':continue
            path=cache/name
            if not local:
                with urlopen(url,timeout=90) as response:path.write_bytes(response.read())
            e['files'][name]={'url':url,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        with zipfile.ZipFile(cache/'census.zip') as archive, archive.open('OD_SLDB_HD_at.csv') as raw:
            e['census']=[r for r in csv.DictReader(io.TextIOWrapper(raw,encoding='utf-8-sig')) if r['vuzemi_kod']==CODE and r['vuzemi_cis']=='43']
        for name,key in [('lex.xlsx','lex'),('annual0.xlsx','annual')]:
            book=load_workbook(cache/name,read_only=True,data_only=True)
            sheet=book.active
            rows=[]
            if key=='annual':
                header=[re.sub(r'\s+',' ',str(v)).strip() for v in next(sheet.values)]
                if header[4:9]!=['Stav 1.1.','Narození','Zemřelí','Přistě- hovalí','Vystě- hovalí'] or header[13]!='Stav 31.12.':
                    raise ValueError('Annual workbook columns changed')
            elif sheet['E2'].value!='Obyvatelstvo' or sheet['N2'].value!='Domy' or sheet['E3'].value!='celkem' or sheet['N3'].value!='celkem':
                raise ValueError('Census workbook columns changed')
            for i,r in enumerate(sheet.values,1):
                if str(r[3 if key=='lex' else 1]).replace(' ','')!=CODE:continue
                if key=='annual' and int(r[0])<2015:continue
                rows.append({'sheet':sheet.title,'row':i,'values':r})
            book.close()
            if key=='lex':
                if len(rows)!=1:raise ValueError('Ambiguous 2021 census')
                e[key]=rows[0]
            else:e[key]=rows
        target=str(max(int(r['values'][0]) for r in e['annual']))
        url=URLS['OBY02F.data']
        with ((cache/'OBY02F.data').open('rb') if local else urlopen(url,timeout=180)) as stream:
            # One reading per indicator. Close the national download once all four have arrived.
            header=stream.readline().decode('utf-8-sig')
            fields=next(csv.reader([header]))
            e['age']=[]
            for line in stream:
                if b'"562858"' not in line:continue
                r=dict(zip(fields,next(csv.reader([line.decode('utf-8')]))))
                if r['POHL2']=='0' and r['CasRB']==target and r['IndicatorType'] in AGE:
                    e['age'].append(r)
                    if len(e['age'])==len(AGE):break
        e['files']['OBY02F.data']={'url':url,'selection':'IndicatorType × POHL2=0 × CasRB='+target+' × UZ012345C=562858'}
        for name,key in [('balance.pdf','balance'),('jan2025.pdf','jan')]:
            page=subprocess.check_output(['pdftotext','-layout','-f','1','-l','1',str(cache/name),'-']).decode()
            matches=[r.strip() for r in page.splitlines() if 'Šluknov' in r]
            if len(matches)!=1:raise ValueError('Ambiguous PDF row')
            e[key]=matches[0]
    derive(e)
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=EVIDENCE.parent,delete=False) as out:
        json.dump(e,out,ensure_ascii=False,indent=2)
    Path(out.name).replace(EVIDENCE)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--local',help='Use previously downloaded files')
    refresh(parser.parse_args().local)
