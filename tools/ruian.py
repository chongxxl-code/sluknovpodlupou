"""Obtain all three official layers and validate before replacing the snapshot."""
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlencode
from urllib.request import urlopen

DATA = Path(__file__).resolve().parents[1] / 'data'
BASE = 'https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer'
LAYERS = {'streets':4, 'parts':11, 'boundary':12}

def valid_point(p):
    return len(p) >= 2 and 14 < p[0] < 15 and 50.5 < p[1] < 51.5

def validate(kind, features):
    if not features:
        raise ValueError(f'Empty {kind}')
    ids = set()
    for f in features:
        props, g = f['properties'], f['geometry']
        code = str(props['kod'])
        if not code.isdigit() or code in ids or not props['nazev'].strip():
            raise ValueError(f'Invalid identity in {kind}')
        ids.add(code)
        c = g['coordinates']
        if kind == 'parts':
            ok = g['type']=='Point' and valid_point(c)
        elif kind == 'streets':
            lines = [c] if g['type']=='LineString' else c
            ok = g['type'] in ('LineString','MultiLineString') and lines and all(
                len(line)>=2 and all(map(valid_point,line)) for line in lines)
        else:
            rings = c if g['type']=='Polygon' else [r for polygon in c for r in polygon]
            ok = g['type'] in ('Polygon','MultiPolygon') and rings and all(
                len(r)>=4 and r[0]==r[-1] and all(map(valid_point,r)) for r in rings)
        if not ok:
            raise ValueError(f'Invalid {kind} geometry for {code}')
    if kind=='boundary' and ids!={'562858'}:
        raise ValueError('Wrong municipality')

def fetch(kind):
    layer = LAYERS[kind]
    where = 'kod=562858' if kind=='boundary' else 'obec=562858'
    def query(fields):
        url = f'{BASE}/{layer}/query?'+urlencode({'where':where, **fields})
        with urlopen(url, timeout=60) as response:
            return url,json.load(response)
    _, count = query({'returnCountOnly':'true','f':'json'})
    url, result = query({'outFields':'kod,nazev','returnGeometry':'true','outSR':'4326','f':'geojson'})
    features = result['features']
    if result.get('exceededTransferLimit') or len(features)!=count['count']:
        raise ValueError('Incomplete service response')
    validate(kind,features)
    return url,features

def refresh():
    result = {'retrieved':date.today().isoformat(),'urls':{}}
    with ThreadPoolExecutor(3) as pool:
        for kind,(url,features) in zip(LAYERS,pool.map(fetch,LAYERS)):
            result['urls'][kind]=url
            result[kind]=features
    with NamedTemporaryFile(mode='w',encoding='utf-8',dir=DATA,delete=False) as out:
        json.dump(result,out,ensure_ascii=False,separators=(',',':'),allow_nan=False)
    Path(out.name).replace(DATA/'ruian.json')

if __name__=='__main__':
    refresh()
