"""Fingerprint validated source payloads independently of download dates."""
import hashlib
import json
from pathlib import Path
import zipfile

def digest(data):
    return hashlib.sha256(data).hexdigest()

def observation(name, raw):
    if not name.endswith('.json'):
        return digest(raw)
    obj = json.loads(raw)
    if isinstance(obj, dict):
        obj.pop('retrieved', None)
        if name == 'manifest.json':
            obj.pop('date', None)
    return digest(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode())

def state(root):
    result = {}
    for path in sorted(root.rglob('*')):
        if not path.is_file():
            continue
        name = path.relative_to(root).as_posix()
        if path.suffix == '.zip':
            with zipfile.ZipFile(path) as archive:
                result[name] = {k: observation(k, archive.read(k)) for k in archive.namelist()}
        else:
            result[name] = observation(name, path.read_bytes())
    return result
