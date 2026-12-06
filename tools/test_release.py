"""Public and portable RC entry points, offline use, translations and correction export."""
import hashlib
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
import threading
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
    def end_headers(self):
        headers=(root/'dist/_headers').read_text().splitlines()
        policy=next(line.split(': ',1)[1] for line in headers if 'Content-Security-Policy:' in line)
        self.send_header('Content-Security-Policy',policy)
        super().end_headers()

def main():
    subprocess.run([sys.executable,str(root/'tools/build_pages.py')],check=True)
    dist=root/'dist'
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(dist)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
            from xml.etree import ElementTree as ET
            base='https://sluknovpodlupou.pages.dev'
            assert {e.text for e in ET.parse(dist/'sitemap.xml').findall('.//{*}loc')} == {base+'/',base+'/de/'}
            assert 'Sitemap: '+base+'/sitemap.xml' in (dist/'robots.txt').read_text()
            names={r['name'] for r in json.loads((root/'data/streets.json').read_text())['streets']}
            for code,path in [('cs','/'),('de','/de/')]:
                page=browser.new_page(java_script_enabled=False)
                page.goto('http://127.0.0.1:'+str(server.server_port)+path)
                assert page.locator('html').get_attribute('lang')==code
                assert page.locator('link[rel=canonical]').get_attribute('href')==base+path
                for other,target in [('cs','/'),('de','/de/')]:
                    assert page.locator(f'link[hreflang="{other}"]').get_attribute('href')==base+target
                    assert page.locator('#'+other).get_attribute('href')==target
                assert set(page.locator('.streetrow summary strong').all_text_contents())==names
                assert page.locator('#sources a[href^="https://"]').count()>0
                assert all(page.locator('#'+i).inner_text().strip() for i in
                           'cover-title headline primary cx-value eco-content border-summary about-purpose'.split())
                assert page.locator('#cover-image').evaluate('img=>img.complete && img.naturalWidth>0')
                page.locator('.streetrow summary').first.click()
                assert page.locator('.streetstory').first.is_visible()
                page.close()
            for hosted in [True,False]:
                url='http://127.0.0.1:'+str(server.server_port)+'/' if hosted else (root/'public/index.html').as_uri()
                for width in [320,390,1280]:
                    page=browser.new_page(viewport={'width':width,'height':810},reduced_motion='reduce')
                    errors=[];external=[]
                    page.on('pageerror',lambda e:errors.append(str(e)))
                    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) and not r.url.startswith(url) else None)
                    if not hosted:page.context.set_offline(True)
                    page.goto(url+'?lang=de')
                    assert page.locator('html').get_attribute('lang')=='de'
                    page.keyboard.press('Tab');assert page.locator('#skip').evaluate('e=>e===document.activeElement')
                    page.keyboard.press('Enter');assert page.url.endswith('#chapters')
                    for lang in ['de','cs']:
                        page.click('#'+lang)
                        if hosted:assert page.url.split('#')[0]==url+('de/' if lang=='de' else '')
                        assert page.locator('h1').count()==1
                        assert page.locator('#cover-image').evaluate('async e=>{await e.decode();return e.naturalWidth}')==1505
                        page.click('#cover-zoom');assert page.locator('#mem-dialog').is_visible()
                        page.keyboard.press('Escape');assert page.locator('#cover-zoom').evaluate('e=>e===document.activeElement')
                        for selector in ('#chapters a','.rc-related a'):
                            assert page.locator(selector).evaluate_all("aa=>aa.every(a=>a.textContent.trim() && document.getElementById(a.hash.slice(1)))")
                        page.click('#navabout');page.select_option('#issue-chapter','border');page.fill('#issue-text','Oprava / Korrektur – 1990')
                        with page.expect_download() as waiting:page.click('#issue-save')
                        download=waiting.value
                        assert '#border' in Path(download.path()).read_text() and download.suggested_filename.endswith('-border.txt')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        assert page.evaluate('getComputedStyle(document.documentElement).scrollBehavior')=='auto'
                    assert not errors and not external,(errors,external)
                    page.close()
            browser.close()
    finally:server.shutdown();server.server_close()
    for path in (dist/'media').glob('*.webp'):
        assert hashlib.sha256(path.read_bytes()).hexdigest()[:16] in path.name
    print('PASS: offline file and hosted build, keyboard, dialog focus, bilingual cross-links, correction download, mobile widths, no third-party requests')
if __name__=='__main__':main()
