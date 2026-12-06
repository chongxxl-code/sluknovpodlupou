"""Refresh a separate working copy. Expose it only after a successful offline build."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('destination',type=Path,help='A new directory outside the project')
parser.add_argument('--only',choices=['demography','ruian','climate','economy','border'])
args=parser.parse_args()
target=args.destination.resolve()
if target.exists() or root in target.parents:
    parser.error('Choose a new sibling directory outside the current project')
target.parent.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
    stage=Path(tmp)/'atlas'
    shutil.copytree(root,stage,ignore=shutil.ignore_patterns('__pycache__','.git','.venv','dist'))
    for module in ([args.only] if args.only else ['demography','ruian','climate','economy','border'])+['build']:
        if module=='border':
            subprocess.run([sys.executable,str(stage/'tools/border_import.py'),'--cache',str(Path(tmp)/'border-cache')],check=True)
            continue
        if module=='economy': module='economy_import'
        subprocess.run([sys.executable,str(stage/'tools'/f'{module}.py')],check=True)
    (stage/'public/index.html').chmod(0o644)
    os.rename(stage,target)
print(target/'public/index.html')
