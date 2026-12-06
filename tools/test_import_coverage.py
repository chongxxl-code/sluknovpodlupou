"""Loss of an existing month, trailing range or days must require source review."""
from copy import deepcopy
import json
from pathlib import Path
from climate import read_snapshot,check_coverage as climate_check
from economy import compile_economy
from economy_import import check_coverage as economy_check

def rejected(call,*args):
    try:call(*args)
    except ValueError:return
    raise AssertionError('Incomplete series accepted')

root=Path(__file__).resolve().parents[1]
old=json.loads((root/'data/evidence/economy.json').read_text())
month=deepcopy(old)
del month['monthly']['2025-08-31']
rejected(compile_economy,month)
short=deepcopy(old)
short['monthly'].pop(max(short['monthly']))
published=compile_economy(old)
rejected(economy_check,published,compile_economy(short))
economy_check(published,published)
original=read_snapshot()
changed=deepcopy(original)
year=next(r for r in changed['stations']['Šluknov']['SRA'] if 'rain' in r)
year['n']-=1
rejected(climate_check,original,changed)
climate_check(original,original)
print('PASS: interior month, trailing month and loss of valid climate days rejected')
