"""Refresh a disposable checkout. A nonzero exit always vetoes publication."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess
import sys
from urllib.request import urlopen
import demography
import ruian

root = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def geometry(snapshot):
    return {key: sorted(snapshot[key], key=lambda f: str(f['properties']['kod']))
            for key in ruian.LAYERS}

def registry(snapshot):
    return {key: {(str(f['properties']['kod']), f['properties']['nazev']) for f in rows}
            for key, rows in geometry(snapshot).items()}

def main(month):
    path = root/'data/ruian.json'
    original = path.read_bytes()
    old = json.loads(original)
    ruian.refresh()
    new = read(path)
    if registry(old) != registry(new):
        raise ValueError('Street or district registry changed; editorial review required')
    if geometry(old) == geometry(new):
        path.write_bytes(original)

    if month in (6,9,12):
        from city_finance import refresh
        refresh()

    if month in (3,6,9,12):
        proof = demography.EVIDENCE
        previous = proof.read_bytes()
        evidence = json.loads(previous)
        with urlopen(demography.URLS['annual0.xlsx'], timeout=90) as response:
            checksum = hashlib.sha256(response.read()).hexdigest()
        if checksum != evidence['files']['annual0.xlsx']['sha256']:
            demography.refresh()
            before, after = (demography.derive(x) for x in (evidence,read(proof)))
            for data in (before,after):
                data.pop('retrieved')
            if after['annual'][-1]['year'] < before['annual'][-1]['year']:
                raise ValueError('Annual series regressed')
            if before == after:
                proof.write_bytes(previous)
    subprocess.run(['git','diff','--stat','--','data'],cwd=root,check=True)

if __name__ == '__main__':
    main(datetime.now(timezone.utc).month)
