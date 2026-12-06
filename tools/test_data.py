"""Offline cross-checks of the source extracts and every rendered demographic series."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import zipfile
from playwright.sync_api import sync_playwright
from demography import derive
from ruian import validate

root=Path(__file__).resolve().parents[1]
def data(name):
    return json.loads((root/'data'/name).read_text(encoding='utf-8'))

html=root/'public/index.html'
before=hashlib.sha256(html.read_bytes()).digest()
subprocess.run([sys.executable,str(root/'tools/build.py')],check=True)
assert hashlib.sha256(html.read_bytes()).digest()==before
demo=data('demography.json')
proof=data('evidence/csu.json')
assert demo==derive(proof)
assert len(demo['census'])==15
raw={int(r['values'][0]):r['values'] for r in proof['annual']}
for r in demo['annual']:assert raw[r['year']][13]==r['population']
for r in demo['movement']:assert raw[r['year']][5:9]==[r[k] for k in ('births','deaths','arrivals','departures')]
history=data('evidence/history.json')
geo=data('ruian.json')
street=data('streets.json')
catalog=data('sources.json')
for layer in ('streets','parts','boundary'):
    validate(layer,geo[layer])
    if layer in street:
        assert {(r['id'],r['name']) for r in street[layer]}=={(str(r['properties']['kod']),r['properties']['nazev']) for r in geo[layer]}
assert len({(h['panel'],h['row']) for h in history.values()})==len(history)
for r in street['streets']:
    assert r['history']==history.get(r['id'])
with zipfile.ZipFile(root/'data/climate-source.zip') as archive:
    manifest=json.loads(archive.read('manifest.json'))
    assert len(manifest['files'])==10
    for name,r in manifest['files'].items():assert hashlib.sha256(archive.read(name)).hexdigest()==r['sha256']
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page()
    p.context.set_offline(True)
    p.goto(html.as_uri())
    for lang in ('cs','de'):
        p.locator('#'+lang).click()
        for index,(series,key) in enumerate([('census','population'),('annual','population'),('census','houses')]):
            p.locator('#tabs button').nth(index).click()
            assert p.locator('#chart polyline').count()==(2 if series=='annual' else 1)
            rows=p.locator('#table tbody tr')
            for i,r in enumerate(demo[series]):
                cols=rows.nth(i).locator('td')
                assert int(cols.nth(1).text_content().replace('.','').replace('\xa0','').replace(' ','').replace('\u202f',''))==r[key]
                assert cols.nth(2).locator('a').get_attribute('href')==catalog[r['source']]['url']
            p.locator('#chart circle').first.focus()
            assert str(demo[series][0]['year']) in p.inner_text('#detail')
        assert p.locator('#sources p').count()==len(catalog)
        assert len(p.inner_text('#flow').strip())>0
    browser.close()
print('PASS: identical rebuild, census and year-end tables, 2021 break, PDF cross-checks, register identity, historical locators, ten ČHMÚ checksums, CZ/DE sources')
