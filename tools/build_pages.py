"""Generate the lightweight hosted edition from the verified standalone HTML."""
import base64
import hashlib
import json
import re
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

root = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'tools/build.py')],check=True)
out=root/'dist'
assets=out/'media'
assets.mkdir(parents=True,exist_ok=True)
# Preserve the Search Console proof byte-for-byte on every Pages build.
proof = root/'public/google3ae851d89d2bfddf.html'
proof_bytes = proof.read_bytes()
if hashlib.sha256(proof_bytes).hexdigest() != '552b932548880d745db20228f240a5d45e0532ae02fa803424c319dae1832d87':
    raise ValueError('Search Console verification file changed')
(out/proof.name).write_bytes(proof_bytes)
html=(root/'public/index.html').read_text(encoding='utf-8')
from map_art import sheet,uri
art,_=sheet(root)
filename='context-'+hashlib.sha256(art).hexdigest()[:16]+'.svg'
assert html.count(uri(art))==1
(assets/filename).write_bytes(art)
html=html.replace(uri(art),'media/'+filename)
for record in json.loads((root/'data/memory.json').read_text())['records']:
    image=record['image']
    if not image: continue
    raw=(root/'data/memory'/image['file']).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=image['sha256']:
        raise ValueError('Image checksum mismatch: '+record['id'])
    uri='data:image/webp;base64,'+base64.b64encode(raw).decode('ascii')
    if html.count(uri)!=1: raise ValueError('Unexpected embedded image count')
    filename=record['id']+'-'+image['sha256'][:16]+'.webp'
    (assets/filename).write_bytes(raw)
    html=html.replace(uri,'media/'+filename)
if 'data:image/webp;base64,' in html: raise ValueError('Unreviewed inline image')
from static_pages import publish
publish(html,out)
html=(out/'index.html').read_text(encoding='utf-8')
# Only the emitted executable script may run. Dataset script tags contain JSON.
scripts=re.findall(r'<script>(.*?)</script>',html,re.S)
if len(scripts)!=1: raise ValueError('Review hosted script policy')
digest=base64.b64encode(hashlib.sha256(scripts[0].encode('utf-8')).digest()).decode('ascii')
policy=(f"default-src 'self'; script-src 'sha256-{digest}'; "
        "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
        "connect-src 'self' https://ags.cuzk.gov.cz; object-src 'none'; "
        "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
(out/'_headers').write_text('/media/*\n  Cache-Control: public, max-age=31536000, immutable\n'
                           '/*\n  X-Content-Type-Options: nosniff\n'
                           '  Referrer-Policy: strict-origin-when-cross-origin\n'
                           '  Content-Security-Policy: '+policy+'\n')
(out/'404.html').write_text('<!doctype html><html lang="cs"><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>404 · Šluknov</title><h1>Stránka nenalezena / <span lang="de">Seite nicht gefunden</span></h1>'
    '<p><a href="/">Šluknov pod lupou</a> · <a lang="de" href="/de/">Schluckenau unter der Lupe</a></p></html>')
