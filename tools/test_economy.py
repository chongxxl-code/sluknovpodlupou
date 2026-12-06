"""Release regression checks for the municipal economy dataset and its offline reader."""
import json
import os
from collections import Counter
from decimal import Decimal
from pathlib import Path
from playwright.sync_api import sync_playwright
from economy import compile_economy
from economy_import import inside_ring

root=Path(__file__).resolve().parents[1]
e=json.loads((root/'data/evidence/economy.json').read_text())
d=compile_economy(e)
s=d['series']
assert e['identity']=={'ico':'00261688','municipality':'562858','name':'Město Šluknov'}
assert all(len(f.get('sha256',''))==64 for f in e['manifest'].values())
assert len(s)==25
assert e['mos']['2025']['160100']=='0'
assert next(v for y,v,_ in s['registered']['points'] if y=='2025')==827
assert dict((p[0],p[1]) for p in s['registered']['points'])['2003']==913
assert next(p[1] for p in s['active']['points'] if p[0]=='2025')==437
snap=d['sectors']['2026-Q3']
assert [snap['0'][k] for k in ('4958_reg','4958_akt')]==[844,428]
assert e['fin']['2025']['4440']=='-19799771.07' and e['monitor']['2025']['u16']==3954742.11
assert abs(e['monitor']['2025']['u6']+19799771.07)<.01
assert s['rent']['points'][0][1]==106
r=e['rent']['2026']
assert [r[k] for k in ('rent','lower','upper','coverage')]==[179,164,196,1]
for y in ('2011','2021'):
    def yvalue(key): return next(p[1] for p in s[key]['points'] if p[0]==y)
    assert yvalue('flats')==yvalue('occupied')+yvalue('unoccupied')
assert [p[1] for p in s['employed']['points']]==[1891,2138]
assert dict((p[0],p[1]) for p in s['monthly']['points'])['2026-10']==11.0723
assert len(set((p['Node'],p['Post']) for p in d['stops']))==len(d['stops'])
polygon=json.loads((root/'data/ruian.json').read_text())['boundary'][0]['geometry']
polys=polygon['coordinates'] if polygon['type']=='MultiPolygon' else [polygon['coordinates']]
assert all(any(inside_ring((s['Longitude'],s['Latitude']),poly[0]) and not any(
    inside_ring((s['Longitude'],s['Latitude']),h) for h in poly[1:]) for poly in polys) for s in d['stops'])
assert d['times']['Bad Schandau']==58 and d['times']['Děčín hlavní nádraží']==91
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    for width in (1280,390,320):
        page=browser.new_page(viewport={'width':width,'height':900})
        page.context.set_offline(True)
        errors=[];external=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
        page.goto((root/'public/index.html').as_uri())
        page.locator('#naveconomy').click()
        def fits():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,page.locator('#eco-content').inner_text()[:100])
        for lang in ('cs','de'):
            page.locator('#'+lang).click()
            for group in ('business','work','housing','services','finance'):
                page.locator('#eco-group-'+group).click()
                for key in [k for k,x in s.items() if x['group']==group]:
                    page.select_option('#eco-metric',key)
                    item=s[key]
                    assert page.inner_text('.eco-spread h3')==item['title'][lang]
                    assert page.locator('#eco-period option').count()==len(item['points'])
                    assert page.locator('.eco-details tbody tr').count()==len(item['points'])
                    assert page.locator('.eco-plot [role=button]').count()==sum(p[1] is not None for p in item['points'])
                    year,val,file=next(p for p in item['points'] if p[1] is not None)
                    page.select_option('#eco-period',year)
                    assert page.locator('.eco-reading a').last.get_attribute('href')==d['files'][file]
                    expected=page.evaluate("([v,l])=>new Intl.NumberFormat(l,{maximumFractionDigits:2}).format(v)",[val,lang])
                    assert page.inner_text('.eco-amount')==expected
                    fits()
            page.locator('#eco-group-services').click()
            page.select_option('#eco-metric','gp');page.select_option('#eco-period','2023')
            assert page.inner_text('.eco-amount')=='—'
            page.locator('#eco-group-finance').click();page.select_option('#eco-metric','balance');page.select_option('#eco-period','2025')
            assert page.inner_text('.eco-amount').startswith('-')
            page.locator('.eco-plot [aria-pressed=true]').focus();page.keyboard.press('ArrowLeft')
            assert page.input_value('#eco-period')=='2024'
            page.locator('#eco-group-business').click();page.select_option('#eco-quarter','2026-Q1')
            page.locator('#eco-rank-4958_reg').click()
            assert sum(map(int,page.locator('.eco-rank b').all_text_contents()))==847
            page.locator('#eco-rank-4958_akt').click();page.select_option('#eco-quarter','2026-Q3')
            assert sum(map(int,page.locator('.eco-rank b').all_text_contents()))==428
            page.locator('#eco-group-transport').click()
            assert page.locator('.eco-map [data-point]').count()==len(d['stops'])
            page.select_option('#eco-post','2264/92')
            assert page.inner_text('.eco-reading h3')=='Šluknov'
            page.locator('.eco-map [data-point="2265/92"]').dispatch_event('click')
            assert page.input_value('#eco-post')=='2265/92'
            assert '91 min' in page.inner_text('.eco-route')
            fits()
        assert not errors and not external,(errors,external)
        page.close()
    browser.close()
print('PASS: 25 series, RES / MOS, FIN / MONITOR, census, MPSV, rent intervals, sectors and real transport geometry. All series in Czech and German at 1280, 390 and 320 px; offline, keyboard, chart, links, missing values.')
