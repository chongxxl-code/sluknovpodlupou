"""Probe catalogue, evidence and fixed UI links, writing SOURCE_CHECK.json."""
from pathlib import Path
import json,re,zipfile,concurrent.futures,urllib.request,urllib.parse,ssl
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
urls=defaultdict(set)
def walk(value,source):
 if isinstance(value,dict):
  for v in value.values():walk(v,source)
 elif isinstance(value,list):
  for v in value:walk(v,source)
 elif isinstance(value,str) and value.startswith(('https://','http://')) and not any(c in value for c in (' ','{','\n')):
  urls[value.split('#')[0]].add(source)
for p in (root/'data').rglob('*.json'):walk(json.loads(p.read_text()),p.name)
with zipfile.ZipFile(root/'data/climate-source.zip') as z:walk(json.loads(z.read('manifest.json')),'climate')
import sys
sys.path.insert(0,str(root/'tools'))
from economy import load_economy
walk(load_economy(),'economy.py')
for p in (root/'tools').iterdir():
 if p.suffix in ('.html','.js'):
  for u in re.findall(r"""https?://[^\s<>"'\x60]+""",p.read_text()):
   if not any(c in u for c in ('{','}','+','$')) and not u.endswith(('=','/query?')) and 'w3.org' not in u: urls[u.split('#')[0]].add(p.name)
def probe(u):
 addr=urllib.parse.quote(u,safe=":/?%&=;,@!$()*+~")
 for method in ('HEAD','GET'):
  try:
   with urllib.request.urlopen(urllib.request.Request(addr,method=method,headers={'User-Agent':'SluknovAtlas-LinkReview/0.95'}),timeout=15) as r:
    return [r.status,r.headers.get_content_type(),sorted(urls[u])]
  except Exception as e: err=str(e)[:90]
 return [err,'',sorted(urls[u])]
with concurrent.futures.ThreadPoolExecutor(12) as ex: report=dict(zip(urls,ex.map(probe,urls)))
(root/'SOURCE_CHECK.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
print(len(report),sum(isinstance(r[0],int) for r in report.values()))
