"""Populate the existing HTML shell with the atlas's own offline renderers at build time."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = 'https://sluknovpodlupou.pages.dev'
DESCRIPTIONS = {
    'cs': 'Nezávislý atlas Šluknova. Prozkoumejte dějiny ulic, vývoj obyvatelstva, počasí, ekonomiku a život na obou stranách hranice.',
    'de': 'Unabhängiger Atlas von Schluckenau (Šluknov). Entdecken Sie Straßengeschichte, Bevölkerungsentwicklung, Wetter, Wirtschaft und das Leben beiderseits der Grenze.',
}
# Copy into the original containers. The interactive renderers retain ownership
# of these same nodes when the page loads. Never serialize browser event handlers.
CAPTURE = """({shell,base,language,descriptions})=>{
  const doc=new DOMParser().parseFromString(shell,'text/html');
  const get=id=>document.getElementById(id);
  const expanded=get('street-more');if(expanded.getAttribute('aria-expanded')!=='true')expanded.click();
  const containers=new Set('brand cards primary table flow agelegend sources streetlist partlist eco-content border-summary border-table border-profile border-story mem-body'.split(' '));
  for(const node of doc.querySelectorAll('body [id]')){
    const rendered=get(node.id);
    if(!rendered)continue;
    if(containers.has(node.id)||node.matches('h1,h2,h3,p,label:not(:has(input)),span,a,strong,small,summary,th,footer,button:not(:has(img))')){
      node.innerHTML=rendered.innerHTML;
    }
    if(node.matches('a,img,input')){
      for(const attr of ['href','alt','src','placeholder','target','rel']){
        if(rendered.hasAttribute(attr))node.setAttribute(attr,rendered.getAttribute(attr));
      }
    }
  }
  doc.documentElement.lang=language;doc.title=document.title;
  doc.querySelector('meta[name=description]').content=descriptions[language];
  for(const [rel,code,path] of [['canonical',null,language==='de'?'/de/':'/'],['alternate','cs','/'],['alternate','de','/de/'],['alternate','x-default','/']]){
    const link=doc.createElement('link');link.rel=rel;link.href=base+path;if(code)link.hreflang=code;doc.head.append(link);
  }
  for(const code of ['cs','de']){
    const button=doc.getElementById(code),a=doc.createElement('a');
    a.id=code;a.hreflang=code;a.lang=code;a.href=code==='de'?'/de/':'/';a.textContent=button.textContent;
    a.dataset.description=descriptions[code];a.setAttribute('aria-pressed',String(code===language));
    a.setAttribute('aria-current',code===language?'page':'false');button.replaceWith(a);
  }
  const css=doc.createElement('style');css.textContent='.language a{font:inherit;color:var(--ink);padding:8px 11px;text-decoration:none;border-bottom:1px solid transparent}.language a[aria-current=page]{color:var(--accent);border-color:currentColor}@media(max-width:620px){.language a{font-size:12px;padding:7px}}';doc.head.append(css);
  return '<!doctype html>'+doc.documentElement.outerHTML;
}"""

def publish(html, out):
    # Root-relative asset references work at both language URLs.
    html = html.replace('media/context-', '/media/context-')
    import re
    html = re.sub(r'(?<!/)media/([\w-]+\.webp)', r'/media/\1', html)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), args=['--no-sandbox'])
        for lang, path in [('cs','/'), ('de','/de/')]:
            page = browser.new_page()
            def route(request):
                if request.request.resource_type == 'document':
                    request.fulfill(content_type='text/html; charset=utf-8', body=html)
                else:
                    request.abort()
            page.route('**/*',route)
            page.goto('https://atlas.invalid/?lang='+lang)
            rendered = page.evaluate(CAPTURE,dict(shell=html,base=BASE,language=lang,descriptions=DESCRIPTIONS))
            page.close()
            # DOMParser treats noscript as markup; emit a real no-JS style in the head.
            css = ('button:not(#cover-zoom),input,select,textarea,.mapbar,.mapzoom,.map-picker,'
                   '#mem-nav,#eco-nav,#issue-form,#chart,#cx-chart,#border-map,#streetresults,'
                   '#tabs,.mapside,.streetfilters,#street-more{display:none!important}')
            rendered=rendered.replace('</head>','<noscript><style>'+css+'</style></noscript></head>',1)
            target=out/path.strip('/')/'index.html'
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(rendered.encode())
        browser.close()
    (out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
    from xml.etree import ElementTree as ET
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    tree=ET.Element('urlset',xmlns=ns)
    for path in ['/','/de/']:
        ET.SubElement(ET.SubElement(tree,'url'),'loc').text=BASE+path
    ET.ElementTree(tree).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
