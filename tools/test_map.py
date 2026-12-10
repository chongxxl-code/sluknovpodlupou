"""Exercise the actual release snapshot and browser refresh, including failed refresh."""
import argparse
import json
import os
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
geo=json.loads((root/'data/ruian.json').read_text())
atlas=json.loads((root/'data/streets.json').read_text())
parser=argparse.ArgumentParser()
parser.add_argument('--live', action='store_true',help='Also obtain geometry directly from ČÚZK in Chromium')
args=parser.parse_args()
proxy=None
if args.live and os.environ.get('HTTPS_PROXY'):
    u=urlsplit(os.environ['HTTPS_PROXY'])
    proxy={'server':f'{u.scheme}://{u.hostname}:{u.port}'}
    if u.username:proxy.update(username=u.username,password=u.password)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),proxy=proxy,args=['--no-sandbox'])
    for width in [1280,390]:
        p=browser.new_page(viewport={'width':width,'height':900},
                           ignore_https_errors=os.environ.get('TEST_PROXY_TLS')=='1')
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto((root/'public/index.html').as_uri())
        def verify_layers():
            assert p.locator('[data-street]').count()==len(atlas['streets'])
            assert p.locator('[data-mappoint]').count()==len(atlas['parts'])
            assert p.locator('#mapfeatures > path:not([data-street])').count()==1
        verify_layers()
        p.locator('#map-info-title').click()
        if args.live:
            p.locator('#mapload').click()
            p.wait_for_function("!document.querySelector('#mapload').disabled",timeout=35000)
            status=p.inner_text('#mapstatus')
            print(f'Live response ({width}px): {status}',flush=True)
            assert 'Živá data' in status, status
            verify_layers()
        layers={'4':'streets','11':'parts','12':'boundary'}
        outcome=['complete']
        def route(r):
            key=layers[r.request.url.split('/')[-2]]
            rows=geo[key]
            if outcome[0]=='offline':
                return r.abort()
            if key=='parts' and outcome[0]=='partial':rows=rows[:-1]
            r.fulfill(json={'type':'FeatureCollection','features':rows})
        p.route('**/MapServer/*/query?**',route)
        p.locator('#mapload').click()
        p.wait_for_function("document.querySelector('#mapstatus').textContent.includes('Živá data') && !document.querySelector('#mapload').disabled")
        verify_layers()
        for failure in ('partial','offline'):
            outcome[0]=failure
            p.locator('#mapload').click()
            p.wait_for_function("document.querySelector('#mapstatus').textContent.includes('nezdařila')")
            verify_layers()
        p.locator('#maphistoric').click()
        assert p.locator('[data-street][stroke="#bc452e"]').count()==len([r for r in atlas['streets'] if r['history']])
        street=next(r for r in atlas['streets'] if r['name']=='Pivovarská')
        p.fill('#mapselect','Stadtmuhlgasse')
        p.keyboard.press('ArrowDown')
        assert p.locator('#mapselect').get_attribute('aria-activedescendant')=='map-choice-'+street['id']
        p.keyboard.press('Enter')
        p.wait_for_timeout(350)
        assert 'Stadtmühlgasse' in p.inner_text('#mapdetail')
        old=p.locator('#atlasmap').get_attribute('viewBox')
        p.locator('#mapplus').click()
        assert old!=p.locator('#atlasmap').get_attribute('viewBox')
        svg=p.locator('#atlasmap')
        zoomed=svg.get_attribute('viewBox')
        svg.focus();p.keyboard.press('ArrowLeft')
        assert svg.get_attribute('viewBox')!=zoomed
        svg.scroll_into_view_if_needed()
        box=svg.bounding_box()
        start=svg.get_attribute('viewBox')
        x=box['x']+box['width']/2; y=box['y']+box['height']/2
        p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+18,y+12,steps=4);p.mouse.up()
        assert svg.get_attribute('viewBox')!=start
        p.locator('#mapreset').click()
        p.locator('#de').click()
        p.locator('#mapdetail summary').click()
        assert 'unterer Ausschnitt' in p.inner_text('#mapdetail')
        assert p.locator('#mapselect').input_value()==street['name']
        p.locator('#mapparts').uncheck()
        assert p.locator('#map-part-layer').evaluate("e=>getComputedStyle(e).display==='none'")
        p.fill('#streetsearch','Stadtmuhlgasse')
        assert p.locator('.streetrow').count()==1
        p.locator('.streetrow summary').click()
        p.locator('.mapjump').click()
        assert p.locator('#mapselect').input_value()==street['name']
        assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors,errors
        p.close()
    browser.close()
print('PASS: complete offline geometry, refresh, failed and partial service responses, history, zoom, reset, layer toggle, search, CZ/DE at 390 and 1280 px'+('; live ČÚZK in Chromium' if args.live else ''))
