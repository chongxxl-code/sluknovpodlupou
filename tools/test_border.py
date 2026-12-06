"""Offline regression at desktop and mobile widths, and source consistency."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
data = json.loads((root/'data/evidence/border.json').read_text())
places = data['places']
assert len(places)==7
assert all(list(map(int,t['years']))==list(range(1990,2025)) for t in places.values())
demography=json.loads((root/'data/demography.json').read_text())
for row in demography['annual']:
    if row['year']<=2024: assert row['population']==places['562858']['years'][str(row['year'])]
for town in places.values():
    assert town['years']['2024']==town['profile']['residents']==town['lau']['2024']
    assert 0<town['profile']['senior']+(town['profile']['child'] or 0)<town['profile']['residents']
    assert town['seriesFile'] in data['sources']
# Test the displayed map cutout against each independently sourced locality.
def contains(ring,point):
    lat,lon=point
    crossings=0
    for (x1,y1),(x2,y2) in zip(ring,ring[1:]):
        if (y1>lat)!=(y2>lat) and lon < x1+(lat-y1)*(x2-x1)/(y2-y1):
            crossings+=1
    return crossings%2
for town in places.values():
    inside=sum(contains(ring,town['point']) for ring in data['czechArea'])%2
    assert bool(inside)==(town['country']=='CZ'),town['name']
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    for width in [1280,390,320]:
        page=browser.new_page(viewport={'width':width,'height':900})
        page.context.set_offline(True)
        errors=[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.goto((root/'public/index.html').as_uri())
        for lang in ['cs','de']:
            page.locator('#'+lang).click()
            page.locator('#navborder').click()
            for code,town in places.items():
                if code=='562858':continue
                page.select_option('#border-town',code)
                assert page.locator('#border-map [aria-pressed=true]').get_attribute('data-town')==code
                assert page.locator('#border-table tbody tr').count()==35
                assert page.locator('#border-series svg circle').count()==70
                rows=page.locator('#border-table tbody tr').all_text_contents()
                for y in [1990,2011,2024]:
                    page.select_option('#border-year',str(y))
                    number=page.locator('#border-summary strong').inner_text()
                    assert int(''.join(c for c in number if c.isdigit()))==town['years'][str(y)]
                assert page.locator('#border-table a').last.get_attribute('href')==data['sources'][town['seriesFile']]['url']
                assert page.locator('#border-profile').inner_text().count('65+')>=2
                assert page.locator('#border').evaluate('(e)=>e.scrollWidth<=e.clientWidth+1')
            page.locator('#border-map [data-town="14626410"]').focus()
            page.keyboard.press('Enter')
            assert page.input_value('#border-town')=='14626410'
            assert page.locator('#border-title').inner_text()==('Za hranicemi' if lang=='cs' else 'Über die Grenze')
        assert not errors,errors
        page.close()
    browser.close()
print('PASS: 245 annual observations, 7 territorial identities, national and LAU totals, age groups, 6 pairs x 2 languages x 3 widths, keyboard map, source links, offline.')
