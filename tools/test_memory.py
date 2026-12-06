"""Offline gallery, chronology, essays, then/now, attribution and map integration."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
db=json.loads((root/'data/memory.json').read_text(encoding='utf-8'))
rows={r['id']:r for r in db['records']}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
    for width in (1280,390,320):
        page=browser.new_page(viewport={'width':width,'height':900})
        page.context.set_offline(True)
        errors=[];network=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http://','https://')) else None)
        page.goto((root/'public/index.html').as_uri())
        page.locator('#navmemory').click()
        def mode(name):
            page.locator(f'#mem-nav [data-mode="{name}"]').click()
        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),width
        for lang in ('cs','de'):
            page.locator('#'+lang).click()
            mode('gallery')
            for r in (r for r in rows.values() if r['image']):
                page.locator(f'.mem-thumb[data-item="{r["id"]}"]').click()
                assert page.inner_text('.mem-copy h3')==r['title'][lang]
                page.locator('.mem-spread .mem-zoom img').evaluate('im=>im.decode()')
                assert page.locator('.mem-spread .mem-zoom img').evaluate('im=>im.naturalWidth')==r['image']['width']
            fit()
            mode('timeline')
            assert page.locator('.mem-time li').count()==len(rows)
            years=list(map(int,page.locator('.mem-time li span:first-child').all_text_contents()))
            assert years==sorted(years)
            for r in rows.values():
                page.locator(f'.mem-time [data-item="{r["id"]}"]').click()
                d=page.locator('#mem-dialog')
                assert d.is_visible() and r['title'][lang] in d.inner_text()
                assert d.locator('.mem-large img').count()==int(bool(r['image']))
                assert d.locator('.mem-refs a').first.get_attribute('href')==db['references'][r['references'][0]]['url']
                if r['image']:
                    assert d.locator('.mem-meta a').first.get_attribute('href')==r['license_url']
                    d.locator('#mem-modal-body > button').click()
                    assert d.locator('.mem-large').get_attribute('data-zoom')=='true'
                page.keyboard.press('Escape')
                assert not d.is_visible()
            mode('stories')
            assert page.locator('.mem-story').count()==2
            page.locator('.mem-story').first.locator('.mem-actions button').first.click()
            assert page.locator('#mapselect').get_attribute('data-selected')=='94781'
            page.locator('.mem-linked button').first.click()
            assert page.locator('#mem-dialog').is_visible()
            page.locator('#mem-close').click()
            page.click('#mapselect')
            page.click('#map-choice-94790')
            page.locator('.mem-linked [data-story="fountain-journey"]').click()
            assert page.locator('#mem-story-fountain-journey').evaluate('e=>e===document.activeElement')
            mode('pair')
            assert page.locator('.mem-pair b').all_text_contents()==['1916','2014']
            assert page.locator('.mem-pair img').count()==2
            page.locator('#mem-body > .mem-link').click()
            assert page.locator('#mapselect').get_attribute('data-selected')=='94498'
            fit()
        assert not errors,errors
        assert not network,network
        page.close()
    browser.close()
print('PASS: offline gallery and zoom, all catalog records, rights and sources, chronological order, essays, dated comparison, bidirectional map links, Czech/German, 1280/390/320 px, no external requests')
