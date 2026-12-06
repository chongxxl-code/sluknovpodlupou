"""Static map sheet for the offline reader and the Pages edition."""
import base64
import json
from pathlib import Path
from xml.etree import ElementTree as ET

def sheet(root):
    data=json.loads((root/'data/map-context.json').read_text())
    svg=ET.Element('svg',xmlns='http://www.w3.org/2000/svg',viewBox='-9300 -8500 18300 15700')
    for layer,color in [('meadow','#e4e6d3'),('forest','#bbcbb3'),('garden','#d2ddbf'),('water','#a9cbd0')]:
        ET.SubElement(svg,'path',d=data[layer],fill=color,**{'fill-rule':'evenodd'})
    for layer,color,width in [('stream','#95bdc4','4'),('track','#d6cdb9','4'),('road','#d4c3a9','17'),('road','#fff8e6','10'),('rail','#978e82','5')]:
        ET.SubElement(svg,'path',d=data[layer],stroke=color,fill='none',**{'stroke-width':width})
    for layer,color in [('building','#d4c6b7'),('houses','#c4b4a4')]:
        ET.SubElement(svg,'path',d=data[layer],fill=color,**{'fill-rule':'evenodd'})
    return ET.tostring(svg,encoding='utf-8'),{k:data[k] for k in ('castle','church','station')}

def uri(raw):
    return 'data:image/svg+xml;base64,'+base64.b64encode(raw).decode('ascii')
