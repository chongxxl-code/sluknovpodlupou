from pathlib import Path
import json
import unicodedata
from demography import derive
from ruian import validate, LAYERS
from tempfile import NamedTemporaryFile

p = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((p/'data'/name).read_text(encoding='utf-8'))

def write(path, text):
    with NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as out:
        out.write(text)
    Path(out.name).chmod(0o644)
    Path(out.name).replace(path)

catalog = read('sources.json')
evidence = read('evidence/csu.json')
d = derive(evidence)
geo = read('ruian.json')
history = read('evidence/history.json')
stories = read('evidence/street-guide.json')
a = {'schema_version':2,'place_code':'562858','retrieved':geo['retrieved']}
for kind in LAYERS:
    validate(kind,geo[kind])
    if kind=='boundary': continue
    rows=[]
    for feature in geo[kind]:
        props=feature['properties']
        code=str(props['kod'])
        item={'id':code,'name':props['nazev'],'source':'ruian_'+kind}
        if kind=='streets':
            h=history.get(code)
            if h and (h['review_name']!=item['name'] or h['source'] not in catalog):
                raise ValueError(f'Historical assignment requires review: {code}')
            story=stories[code]
            if story['name'] != item['name'] or len(story['text']) != 2:
                raise ValueError(f'Street guide needs review: {code}')
            item['guide']=story
            item['history']=h
        rows.append(item)
    a[kind]=sorted(rows,key=lambda r:unicodedata.normalize('NFKD',r['name'].lower()).encode('ascii','ignore'))
if set(history)-{r['id'] for r in a['streets']}:raise ValueError('Historical street missing')
for series in ('census','annual','movement'):
    if any(r['source'] not in catalog for r in d[series]):raise ValueError('Unknown source')
(p/'public').mkdir(exist_ok=True)
from climate import read_snapshot
from memory import load_memory
from economy import load_economy

html = (p/'tools/template.html').read_text(encoding='utf-8')
for module in ('map', 'climate', 'memory', 'economy', 'border'):
    for ext in ('css', 'html', 'js'):
        marker = f'__{module.upper()}_{ext.upper()}__'
        html = html.replace(marker, (p/f'tools/{module}.{ext}').read_text(encoding='utf-8'))
for asset in ('cover.css','cover.html','about.html','cover.js'):
    html = html.replace('__'+asset.upper().replace('.','_')+'__',(p/'tools'/asset).read_text(encoding='utf-8'))
from map_art import sheet,uri
art,places=sheet(p)
html=html.replace('__MAP_SHEET__',uri(art)).replace('__MAP_PLACES__',json.dumps(places))
climate = read_snapshot()
for key in ('census','lex','annual','age','jan','balance'):
    catalog[key]['retrieved']=evidence['retrieved']
for kind in LAYERS:
    catalog['ruian_'+kind]['retrieved']=geo['retrieved']
catalog['climate']['retrieved']=climate['date']
for marker, payload in [('__BORDER_DATA__',read('evidence/border.json')),('__ECONOMY_DATA__',load_economy()),('__MEMORY_DATA__',load_memory(p,a['streets'])),('__GEO__',geo),('__CATALOG__',catalog),('__CLIMATE_DATA__', climate), ('__STREETS__', a), ('__DATA__', d)]:
    html = html.replace(marker, json.dumps(payload, ensure_ascii=False).replace('</', '<\\/'))
for name, payload in [('demography.json',d),('streets.json',a)]:
    write(p/'data'/name,json.dumps(payload,ensure_ascii=False,indent=2))
from finance_article import article
html=html.replace('__CITY_FINANCE__',article(d))
write(p/'public/index.html',html)
print('Validated and built public/index.html')
