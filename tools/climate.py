"""Rebuild annual observations from a pinned, byte-for-byte ČHMÚ snapshot."""
import calendar
import csv
import hashlib
import io
import json
import math
import os
import statistics
import tempfile
import zipfile
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'data/climate-source.zip'
BASE = 'https://opendata.chmi.cz/meteorology/climate/historical_csv/'
STATIONS = {'Šluknov': '0-203-0-11501049001', 'Varnsdorf': '0-203-0-11551'}
FUNCS = {'SRA': '06:00', 'T': 'AVG', 'TMI': '20:00', 'TMA': '20:00'}


def sources():
    for station, wsi in STATIONS.items():
        for element in FUNCS:
            if station == 'Varnsdorf' and element == 'SRA':
                continue
            name = f'dly-{wsi}-{element}.csv'
            group = 'precipitation' if element == 'SRA' else 'temperature'
            yield name, BASE + f'data/daily/{group}/{name}'
    for name in ('meta1.csv', 'meta3.csv', 'meta4.csv'):
        yield name, BASE + 'metadata/' + name


def series(blob, wsi, element):
    observed = defaultdict(dict)
    seen = set()
    for row in csv.DictReader(io.StringIO(blob.decode('utf-8-sig'))):
        if (row['STATION'], row['ELEMENT']) != (wsi, element):
            raise ValueError('Unexpected station or element')
        if row['TIMEFUNC'] != FUNCS[element]:
            continue
        day = date.fromisoformat(row['DT'][:10])
        if day in seen:
            raise ValueError(f'Duplicate {element} on {day}')
        seen.add(day)
        if float(row['QUALITY']) != 0:
            continue
        value = float(row['VALUE'])
        if not math.isfinite(value) or (element == 'SRA' and value < 0):
            raise ValueError(f'Invalid measurement on {day}')
        allowed = ('', 'T', 'M') if element == 'SRA' else ('',)
        if row['FLAG'] not in allowed or (row['FLAG'] == 'T' and value != 0):
            raise ValueError(f'Unexpected flag on {day}')
        observed[day.year][day] = value

    result = []
    for year in range(min(seen).year, max(seen).year + 1):
        days = observed[year]
        n = len(days)
        entry = {'year': year, 'n': n}
        if n == 365 + calendar.isleap(year):
            values = days.values()
            if element == 'T':
                entry['avg'] = round(statistics.mean(values), 4)
            elif element == 'SRA':
                entry['rain'] = round(math.fsum(values), 1)
            else:
                entry['frost' if element == 'TMI' else 'hot'] = sum(
                    v < 0 if element == 'TMI' else v >= 30 for v in values)
            if element != 'T':
                key = {'TMI': 'low', 'TMA': 'high', 'SRA': 'wet'}[element]
                extreme = (min if element == 'TMI' else max)(values)
                entry[key] = extreme
                entry['date'] = min(d for d in days if days[d] == extreme).isoformat()
        result.append(entry)
    if not any(len(r) > 2 for r in result):
        raise ValueError('No complete calendar year')
    return result


def read_snapshot(path=SNAPSHOT):
    with zipfile.ZipFile(path) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        for name, url in sources():
            item = manifest['files'][name]
            if url != item['url'] or hashlib.sha256(archive.read(name)).hexdigest() != item['sha256']:
                raise ValueError(f'Snapshot mismatch: {name}')
        stations = {}
        for station, wsi in STATIONS.items():
            stations[station] = {}
            for element in FUNCS:
                name = f'dly-{wsi}-{element}.csv'
                if name in manifest['files']:
                    stations[station][element] = series(archive.read(name), wsi, element)
        return {'date': manifest['date'], 'stations': stations}


def check_coverage(old,new):
    for station,datasets in old['stations'].items():
        for element,rows in datasets.items():
            fresh={r['year']:r['n'] for r in new['stations'][station][element]}
            for row in rows:
                if fresh.get(row['year'],-1)<row['n']:
                    raise ValueError(f'Review lost daily coverage: {station} {element} {row["year"]}')


def refresh():
    # Build and validate the entire replacement next to the original before swapping.
    with tempfile.NamedTemporaryFile(dir=SNAPSHOT.parent, delete=False) as temp:
        path = Path(temp.name)
    try:
        manifest = {'date': date.today().isoformat(), 'files': {}}
        with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for name, url in sources():
                with urlopen(url, timeout=90) as response:
                    blob = response.read()
                archive.writestr(name, blob)
                manifest['files'][name] = {'url': url, 'sha256': hashlib.sha256(blob).hexdigest()}
            archive.writestr('manifest.json', json.dumps(manifest, indent=2))
        new = read_snapshot(path)
        if SNAPSHOT.exists():
            old = read_snapshot()
            check_coverage(old,new)
        os.replace(path, SNAPSHOT)
    finally:
        path.unlink(missing_ok=True)


if __name__ == '__main__':
    refresh()
    print('Updated climate-source.zip. Run python tools/build.py to rebuild the atlas.')
