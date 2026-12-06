"""Validate the curated collection and embed reviewed, pinned reproductions."""
import base64
import hashlib
import json


def translated(value):
    return all(isinstance(value.get(lang), str) and value[lang].strip() for lang in ('cs', 'de'))


def load_memory(root, streets):
    data = json.loads((root / 'data/memory.json').read_text(encoding='utf-8'))
    sources = data['references']
    codes = {item['id'] for item in streets}
    ids = set()
    embedded = set()
    for key, source in sources.items():
        if not translated(source['title']) or not source['url'].startswith('https://'):
            raise ValueError(f'Incomplete source {key}')
    for item in data['records']:
        name = item['id']
        if name in ids or not isinstance(item['year'], int):
            raise ValueError(f'Invalid historical record {name}')
        ids.add(name)
        for key in ('title', 'description', 'place', 'dating', 'verification'):
            if not translated(item[key]):
                raise ValueError(f'Missing translation: {name} {key}')
        if not item['references'] or set(item['references']) - sources.keys() or set(item['street_ids']) - codes:
            raise ValueError(f'Unresolved reference: {name}')
        image = item['image']
        if item['access'] == 'link' and image is None:
            continue
        if item['access'] != 'embedded' or item['license'] not in {'CC0', 'Public domain', 'CC BY-SA 4.0'}:
            raise ValueError(f'Unreviewed reproduction: {name}')
        if not item['creator'] or not item['license_url'] or image['file'] != name + '.webp':
            raise ValueError(f'Incomplete credit: {name}')
        raw = (root / 'data/memory' / image['file']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != image['sha256']:
            raise ValueError(f'Reproduction changed: {name}')
        image['src'] = 'data:image/webp;base64,' + base64.b64encode(raw).decode('ascii')
        embedded.add(name)
    story_ids = set()
    for story in data['stories']:
        name = story['id']
        if name in story_ids or story['image'] not in embedded or set(story['related']) - ids:
            raise ValueError(f'Invalid story or illustration: {name}')
        story_ids.add(name)
        if not story['references'] or set(story['references']) - sources.keys() or set(story['street_ids']) - codes:
            raise ValueError(f'Unresolved story reference: {name}')
        if not translated(story['title']) or not translated(story['place']):
            raise ValueError(f'Untranslated story: {name}')
        for lang in ('cs', 'de'):
            if not story['paragraphs'][lang] or not all(story['paragraphs'][lang]):
                raise ValueError(f'Missing story text: {name}/{lang}')
    return data
