"""One-off editorial export, never called during builds. Requires shapely."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from shapely.geometry import shape, box
root=Path(__file__).resolve().parents[1]
clip=box(14.32,50.94,14.58,51.08)
layers={'meadow':66,'forest':67,'garden':70,'water':62,'stream':63,'track':42,'road':41,'rail':37,'building':57,'church':11,'castle':14,'station':27}
def project(pt):return [round((pt[0]-14.45258)*70000),round(-(pt[1]-51.00369)*111000)]
def path(g):
    if g.geom_type=='Polygon':return ''.join('M'+' '.join(','.join(map(str,project(c))) for c in ring.coords)+'Z' for ring in [g.exterior,*g.interiors])
    if g.geom_type=='LineString':return 'M'+' '.join(','.join(map(str,project(c))) for c in g.coords)
    return ''.join(path(part) for part in getattr(g,'geoms',[]))
def get(item):
    key,layer=item
    service='RUIAN' if key=='houses' else 'DATA50'
    area=box(14.431,50.99,14.479,51.016) if key=='houses' else clip
    url=f'https://ags.cuzk.gov.cz/arcgis/rest/services/{service}/MapServer/{layer}/query?'
    params=dict(geometry=','.join(map(str,area.bounds)),geometryType='esriGeometryEnvelope',inSR=4326,spatialRel='esriSpatialRelIntersects',where='1=1')
    def query(**kw):
        with urlopen(url+urlencode(params|kw),timeout=90) as f:return json.load(f)
    ids=sorted(query(returnIdsOnly='true',f='json')['objectIds'])
    result=[]
    for i in range(0,len(ids),300):
        batch=ids[i:i+300]
        features=query(objectIds=','.join(map(str,batch)),outSR=4326,outFields='OBJECTID',returnGeometry='true',f='geojson')['features']
        assert len(features)==len(batch),(key,len(features),len(batch))
        for f in features:
            g=shape(f['geometry']).intersection(area)
            if g.is_empty:continue
            if g.geom_type=='Point':result.append(project(g.coords[0]))
            else:result.append(path(g.simplify(.000017,preserve_topology=True)))
    print(key,len(result),flush=True)
    return key,result if key in ['castle','church','station'] else ''.join(result)
if __name__ != '__main__':raise SystemExit
import sys
if '--houses-only' in sys.argv:
    out=json.loads((root/'data/map-context.json').read_text())
else:
    with ThreadPoolExecutor(4) as pool:out=dict(pool.map(get,layers.items()))
out.update([get(('houses',3))])
assert all(out.values())
(root/'data/map-context.json').write_text(json.dumps(out,separators=(',',':')))
