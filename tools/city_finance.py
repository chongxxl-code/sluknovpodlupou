"""December municipal budget returns, amounts in integer haléře."""
import json
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/'data/evidence/city-finance.json'
def url(year):
    return f'https://monitor.statnipokladna.gov.cz/api/rozpocet/souhrnny?ic=00261688&obdobi={year%100:02}12'
def amounts(node):
    return [int((Decimal(str(node['budget'][k]))*100).to_integral_value()) for k in ('approved','afterChanges','reality')]
def parse(raw):
    obj=json.loads(raw,parse_float=Decimal)
    if obj['name']!='Město Šluknov':raise ValueError('Wrong municipality')
    groups={g['name']:g for g in obj['children']}
    result={}
    for group,key,codes in [('Revenues','income','1234'),('Expenditures','expenses','56')]:
        node=groups[group]
        parts={p['code']:amounts(p) for p in node['children']}
        if set(parts)!=set(codes):raise ValueError('Classification changed')
        result[key]=amounts(node)
        if any(abs(sum(v[i] for v in parts.values())-result[key][i])>1 for i in range(3)):raise ValueError('Totals disagree')
        result['transfers' if key=='income' else 'capital']=parts[codes[-1]]
        if min(result[key])<=0:raise ValueError('Incomplete year')
    return result
def validate(rows):
    for y,proof in json.loads((ROOT/'data/evidence/economy.json').read_text(encoding='utf-8'))['fin'].items():
        for key,code in [('income','4200'),('expenses','4430'),('capital','4220')]:
            if rows[y][key][2]!=int(Decimal(proof[code])*100):raise ValueError('Municipal account disagrees '+y)
def monitoring_url(year):
    return f'https://monitor.statnipokladna.gov.cz/api/ucetni-jednotka/00261688/monitoring?obdobi={year%100:02}12'
def read_debt(raw, year):
    name='Dluh' if year>=2022 else ('Zadluženost' if year>=2017 else 'Zadluženost celkem')
    matches=[r for r in json.loads(raw,parse_float=Decimal) if r['name']==name]
    if len(matches)!=1:
        if year>=2022:raise ValueError('Debt methodology changed')
        return None
    return int(Decimal(matches[0]['valueNumber'])*100)
def refresh():
    rows=json.loads(FILE.read_text())
    year=date.today().year-1
    with urlopen(url(year),timeout=45) as f:new=parse(f.read())
    with urlopen(monitoring_url(year),timeout=45) as f:new['debt']=read_debt(f.read(),year)
    if str(year-1) not in rows:raise ValueError('Missing prior year')
    rows[str(year)]=new
    validate(rows)
    from spending import refresh as refresh_spending
    refresh_spending(year,new)
    FILE.write_text(json.dumps(rows,sort_keys=True,indent=2)+'\n')
