"""Read-only comparison of visible notices. Print links for editorial review."""
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
from urllib.request import urlopen
import json,re,sys
from pathlib import Path
INDEX='https://www.mestosluknov.cz/cz/urad-uredni-deska.html'
BASE=Path(__file__).resolve().parents[1]/'data/evidence/city-notices.json'
class Notices(HTMLParser):
    def __init__(self):
        super().__init__()
        self.documents={}
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if tag!='a' or 'reclnk' not in a.get('class','').split():return
        title=' '.join(a.get('title','').split())
        link=urljoin(INDEX,a.get('href',''))
        if urlsplit(link).hostname=='www.mestosluknov.cz' and re.search(r'rozpoč|výhled|závěrečn|dotac|investic|usnesení',title,re.I):
            self.documents[link]=title
if __name__=='__main__':
    parser=Notices()
    with urlopen(INDEX,timeout=30) as f:parser.feed(f.read().decode('utf-8'))
    if not parser.documents:sys.exit('Empty listing: review source')
    previous=json.loads(BASE.read_text(encoding='utf-8'))
    print(json.dumps({k:v for k,v in parser.documents.items() if previous.get(k)!=v},ensure_ascii=False,indent=2))
