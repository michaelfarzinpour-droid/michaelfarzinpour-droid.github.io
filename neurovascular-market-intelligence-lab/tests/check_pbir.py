"""Validate public Power BI JSON schemas, plus cross-file reference checks.
Requires jsonschema and internet for schemas; does not execute DAX or Power BI."""
import json,sys,urllib.request
from pathlib import Path
from functools import lru_cache
from jsonschema import validators
from referencing import Registry, Resource
ROOT=Path(__file__).resolve().parents[1]/'powerbi'
@lru_cache(maxsize=None)
def get(uri):
 with urllib.request.urlopen(uri,timeout=30) as h:return json.load(h)
registry=Registry(retrieve=lambda uri: Resource.from_contents(get(uri)))
files=[p for p in ROOT.rglob('*') if p.is_file() and (p.suffix in ['.json','.pbip','.pbir','.pbism'])]
errors=[]
for p in files:
 obj=json.loads(p.read_text());url=obj.get('$schema')
 if not url: continue
 try:
  s=get(url); V=validators.validator_for(s)
  for e in V(s,registry=registry).iter_errors(obj):errors.append(f'{p.relative_to(ROOT)}: {list(e.path)} {e.message}')
 except Exception as e:errors.append(f'{p.relative_to(ROOT)}: {type(e).__name__}: {e}')
# verify semantic references and page metadata; model.bim is structurally checked, not TMSL-schema validated
model=json.loads((ROOT/'Neurovascular.SemanticModel/model.bim').read_text())
tables={t['name']:{'Column':{c['name'] for c in t['columns']},'Measure':{m['name'] for m in t['measures']}} for t in model['model']['tables']}
for p in ROOT.rglob('visual.json'):
 v=json.loads(p.read_text())
 for role in v['visual']['query']['queryState'].values():
  for proj in role['projections']:
   typ,field=next(iter(proj['field'].items())); t=field['Expression']['SourceRef']['Entity'];n=field['Property']
   if n not in tables[t][typ]:errors.append(f'{p.name}: unknown model field {t}.{n}')
report=ROOT/'Neurovascular.Report/definition/pages'
order=json.loads((report/'pages.json').read_text())['pageOrder']
if set(order)!={x.name for x in report.iterdir() if x.is_dir()}:errors.append('page order mismatch')
if errors: print('\n'.join(errors));sys.exit(1)
print(f'Passed public schema validation for {len(files)} report/project files and semantic reference checks.')
