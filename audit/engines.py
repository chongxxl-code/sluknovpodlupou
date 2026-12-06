"""Cross-engine user journeys against local HTTP with the generated Pages policy."""
import json,os,sys,threading,time
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
dist=root/'dist'
policy=next(line.split(': ',1)[1] for line in (dist/'_headers').read_text().splitlines() if 'Content-Security-Policy:' in line)
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def end_headers(self):
        self.send_header('Content-Security-Policy',policy)
        super().end_headers()
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(dist)))
threading.Thread(target=server.serve_forever,daemon=True).start()
results=[]
try:
 with sync_playwright() as pw:
    for engine in sys.argv[1:] or ['chromium','firefox','webkit']:
        opts={'executable_path':os.environ.get('CHROMIUM_PATH'),'args':['--no-sandbox']} if engine=='chromium' else {}
        b=getattr(pw,engine).launch(**opts)
        for width,lang in [(320,'de'),(1280,'cs')]:
            page=b.new_page(viewport={'width':width,'height':844},has_touch=width==320,reduced_motion='reduce')
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.add_init_script("window.violations=[];document.addEventListener('securitypolicyviolation',e=>violations.push(e.violatedDirective))")
            page.goto('http://127.0.0.1:'+str(server.server_port)+'/?lang='+lang)
            assert page.locator('html').get_attribute('lang')==lang
            assert page.locator('#cover-image').evaluate('async e=>{await e.decode();return e.naturalWidth}')==1505
            page.click('#cover-zoom');assert page.locator('#mem-dialog').is_visible();page.keyboard.press('Escape')
            page.click('#navdem');page.locator('#tabs button').nth(1).focus();page.keyboard.press('Enter')
            assert page.locator('#tabs [aria-pressed=true]').evaluate('e=>document.activeElement===e')
            page.click('#navstreets');page.fill('#streetsearch','Stadtmuhlgasse');assert page.locator('.streetrow').count()==1
            page.click('.streetrow summary');page.click('.mapjump');assert 'Pivovarská' in page.inner_text('#mapdetail')
            page.click('#navborder');page.select_option('#border-town','14626410');assert 'Oppach' in page.inner_text('#border-summary')
            page.click('#navabout');page.fill('#issue-text','Doplnění / Hinweis')
            with page.expect_download() as save:page.click('#issue-save')
            assert '1.0-RC' in Path(save.value.path()).read_text()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors and not page.evaluate('window.violations'),(errors,page.evaluate('window.violations'))
            perf=page.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd")
            results.append(dict(engine=engine,version=b.version,width=width,lang=lang,domContentLoadedMs=round(perf),errors=errors))
            print(results[-1],flush=True);page.close()
        b.close()
finally:
 server.shutdown()
 (root/'audit/engines.json').write_text(json.dumps(results,indent=2))
