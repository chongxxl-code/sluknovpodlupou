"""Reproduce the seven reviewed web images; leave the issued files intact."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image, ImageOps

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--originals', type=Path, help='Use locally archived JPEGs named <record id>.jpg')
args = parser.parse_args()
catalog = json.loads((root / 'data/memory.json').read_text(encoding='utf-8'))
for record in catalog['records']:
    image = record['image']
    if image is None:
        continue
    name = record['id']
    if args.originals:
        original = (args.originals / (name + '.jpg')).read_bytes()
    else:
        request = Request(image['original_url'], headers={'User-Agent': 'SluknovAtlas-source-verification/0.7'})
        with urlopen(request, timeout=60) as response:
            original = response.read()
    if hashlib.sha256(original).hexdigest() != image['original_sha256']:
        raise ValueError(f'{name}: upstream original differs; review the new file and licence')
    if hashlib.sha1(original).hexdigest() != image['original_sha1']:
        raise ValueError(f'{name}: imageinfo SHA-1 mismatch')
    with Image.open(io.BytesIO(original)) as jpg:
        reduced = ImageOps.exif_transpose(jpg).convert('RGB')
    reduced.thumbnail((1850, 1550), Image.Resampling.LANCZOS)
    output = io.BytesIO()
    reduced.save(output, 'WEBP', quality=90, method=6)
    if hashlib.sha256(output.getvalue()).hexdigest() != image['sha256']:
        raise ValueError(f'{name}: WebP checksum differs; check your Pillow/libwebp versions')
    if output.getvalue() != (root / 'data/memory' / image['file']).read_bytes():
        raise ValueError(f'{name}: packaged copy differs')
    print(f'{name}: original and WebP verified')
