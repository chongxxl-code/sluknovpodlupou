"""Shared fail-closed policy and Direct Upload transaction. Run from trusted main."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone, date
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen
from uuid import UUID

PROJECT = 'sluknovpodlupou'
HOST = f'https://{PROJECT}.pages.dev'
DATA = {'data/ruian.json', 'data/evidence/csu.json', 'data/evidence/city-finance.json',
        'data/evidence/spending.json'}
GENERATED = {'public/index.html', 'data/demography.json', 'data/streets.json'}
PENDING = 'refs/heads/atlas-pending'
LIVE = 'refs/heads/atlas-live'
MAIN = 'refs/heads/main'
PROOF = 'google3ae851d89d2bfddf.html'


def require(value, message):
    if not value:
        raise ValueError(message)


def git(*args):
    env = os.environ.copy()
    env.pop('CLOUDFLARE_API_TOKEN', None)
    return subprocess.check_output(['git', *args], env=env, text=True).strip()


def remote(ref):
    return git('ls-remote', 'origin', ref).split('\t')[0]


def sha(value):
    require(re.fullmatch('[a-f0-9]{40}', value), 'Expected full commit SHA')
    return value


def budget():
    today = datetime.now(timezone.utc).date()
    until = date.fromisoformat(os.environ['ATLAS_BUDGET_UNTIL'])
    require(today < until, 'Shared reservation expired')
    return 'refs/tags/atlas-slot-' + today.strftime('%Y-%m')


def changed(*refs):
    return set(filter(None, git('diff', '--name-only', '--no-renames', *refs).splitlines()))


def data_scope(paths, generated=False):
    require(paths & DATA and paths <= (DATA | (GENERATED if generated else set())),
            'Data changes outside approved scope or empty')


def review_input():
    paths = changed('HEAD')
    data_scope(paths)
    for name in paths - {'data/ruian.json'}:
        old = json.loads(git('show', 'HEAD:' + name))
        new = json.loads(Path(name).read_bytes())
        if name.endswith('/csu.json'):
            for key in ('census', 'lex', 'balance', 'jan'):
                require(new[key] == old[key], 'Historical evidence changed')
            years = lambda rows: [int(row['values'][0]) for row in rows]
            a, b = years(old['annual']), years(new['annual'])
            require(b == list(range(a[0], b[-1] + 1)) and new['annual'][:len(a)] == old['annual'],
                    'Missing year or historical revision')
        else:
            year = str(datetime.now(timezone.utc).year - 1)
            require({k:v for k,v in old.items() if k != year} ==
                    {k:v for k,v in new.items() if k != year} and year in new,
                    'Financial revision outside last closed year')


def manifest(root):
    result = {}
    for path in sorted(root.rglob('*')):
        require(not path.is_symlink(), 'Unexpected symlink')
        if path.is_dir():
            continue
        name = path.relative_to(root).as_posix()
        require(path.is_file() and all(re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9._-]*', p)
                for p in Path(name).parts), 'Unsupported static path')
        require(not ({'_worker.js', '_routes.json', 'functions', '_redirects'} & set(Path(name).parts)),
                'Dynamic routing requires review')
        result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    require({'index.html', 'de/index.html', PROOF, 'sitemap.xml', 'robots.txt', '_headers', '404.html'} <= result.keys(),
            'Incomplete site')
    require(result[PROOF] == '552b932548880d745db20228f240a5d45e0532ae02fa803424c319dae1832d87',
            'Search Console proof changed')
    return result


def public_hash(base, path):
    request = Request(base + '/' + quote(path), headers={'User-Agent': 'Atlas release verifier/1.0',
                                                         'Cache-Control': 'no-cache'})
    with urlopen(request, timeout=25) as response:
        require(urlsplit(response.url).netloc == urlsplit(base).netloc and response.status == 200,
                'Unexpected public response: ' + path)
        return hashlib.sha256(response.read()).hexdigest()


def anchors():
    return [public_hash(HOST, path) for path in ('', 'de/', 'sitemap.xml', 'robots.txt', PROOF)]


def verify(files, base=HOST):
    for name, digest in files.items():
        if name == '_headers':
            continue
        path = name.removesuffix('index.html') if name.split('/')[-1] == 'index.html' else name
        if name.endswith('.html') and name not in (PROOF, '404.html') and path == name:
            path = name[:-5]
        require(public_hash(base, path) == digest, 'Public mismatch: ' + name)


def api(suffix='', method='GET'):
    account = os.environ['CLOUDFLARE_ACCOUNT_ID']
    require(re.fullmatch('[0-9a-f]{32}', account), 'Invalid account ID')
    req = Request(f'https://api.cloudflare.com/client/v4/accounts/{account}/pages/projects/{PROJECT}' + suffix,
                  method=method, headers={'Authorization': 'Bearer ' + os.environ['CLOUDFLARE_API_TOKEN']})
    with urlopen(req, timeout=30) as response:
        payload = json.load(response)
    require(payload['success'], 'Pages API failed')
    return payload['result']


def active():
    project = api()
    require(project['name'] == PROJECT and project['production_branch'] == 'production' and not project.get('source'),
            'Unexpected hosting configuration')
    dep = project['canonical_deployment']
    require(dep['environment'] == 'production' and dep['latest_stage']['status'] == 'success',
            'Unverified current production')
    meta = dep['deployment_trigger']['metadata']
    return str(UUID(dep['id'])), meta['commit_hash'], meta.get('commit_message')


def settled(files, target, previous, marker):
    error = 'Unknown deployment result'
    for delay in (2, 5, 10, 20):
        time.sleep(delay)
        try:
            now, commit, message = active()
            if now != previous and commit == target and message == marker:
                verify(files)
                return now
        except (OSError, ValueError) as exc:
            error = str(exc)
    raise RuntimeError(error)


def publish(folder, mode, base, target):
    sha(base)
    sha(target)
    require(mode in ('data', 'release'), 'Unknown publication mode')
    slot = budget()
    files = manifest(folder / 'dist')
    require(not remote(PENDING) and not remote(slot) and remote(MAIN) == base,
            'Pending transaction, monthly reservation used, or main moved')
    live = remote(LIVE)
    previous, deployed, _ = active()
    marker = 'atlas-' + os.environ['GITHUB_RUN_ID'] + '-' + os.environ['GITHUB_RUN_ATTEMPT']
    if live:
        require(deployed == live, 'Git and Pages production records disagree')
    if mode == 'data':
        require(live, 'Managed first release required')
        git('fetch', 'origin', LIVE)
        git('merge-base', '--is-ancestor', live, base)
        # No unpublished source, configuration or editorial changes may ride with data.
        require(all(p.endswith('.md') and '/' not in p for p in changed(live, base)),
                'Unreleased changes on main require owner approval')
        git('fetch', str(folder / 'candidate.bundle'), 'HEAD')
        require(git('rev-parse', 'FETCH_HEAD') == target and git('show', '-s', '--format=%P', target) == base,
                'Unexpected candidate ancestry')
        data_scope(changed(base, target), generated=True)
    else:
        require(target == base, 'Managed release must match approved main SHA')
    if live == target:
        verify(files)
        return
    previous_pages = anchors()
    require(previous_pages[-1] == files[PROOF], 'Existing public proof differs')
    print(f'Before upload: production {previous}, source {deployed}, candidate {target}', flush=True)
    require(budget() == slot, 'Monthly reservation changed')
    git('push', '--atomic', '--force-with-lease=' + PENDING + ':', '--force-with-lease=' + slot + ':',
        'origin', target + ':' + PENDING, target + ':' + slot)
    require(remote(MAIN) == base and active()[0] == previous, 'Production or main moved')
    env = {k: os.environ[k] for k in ('PATH', 'HOME', 'CLOUDFLARE_ACCOUNT_ID', 'CLOUDFLARE_API_TOKEN')}
    env.update(CI='true', WRANGLER_SEND_METRICS='false')
    # A CLI error can occur after acceptance. Never repeat the upload.
    subprocess.run(['wrangler', 'pages', 'deploy', 'dist', '--project-name', PROJECT, '--branch', 'production',
                    '--commit-hash', target, '--commit-message', marker], cwd=folder, env=env, check=False)
    try:
        deployed_id = settled(files, target, previous, marker)
        require(remote(MAIN) == base and active() == (deployed_id, target, marker), 'Concurrent production change')
        updates = [target + ':' + LIVE, ':' + PENDING]
        if mode == 'data':
            updates.append(target + ':' + MAIN)
        git('push', '--atomic', '--force-with-lease=' + LIVE + ':' + live,
            '--force-with-lease=' + PENDING + ':' + target, 'origin', *updates)
    except Exception:
        # A lost Git response may follow a successful atomic transaction.
        if remote(LIVE) == target and not remote(PENDING):
            return
        now, commit, message = active()
        if now != previous and commit == target and message == marker and remote(PENDING) == target:
            api('/deployments/' + previous + '/rollback', 'POST')
            require(active()[0] == previous and anchors() == previous_pages, 'Rollback not confirmed; inspect Pages')
            print('Cloudflare rollback confirmed:', previous)
        raise


if __name__ == '__main__':
    if sys.argv[1] == 'budget':
        budget()
    elif sys.argv[1] == 'scope':
        review_input()
    elif sys.argv[1] == 'publish':
        publish(Path(sys.argv[2]).resolve(), *sys.argv[3:])
