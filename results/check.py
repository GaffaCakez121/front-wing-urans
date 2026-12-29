"""Check published totals and report the measured timing windows. Python 3, standard library."""
from pathlib import Path
import csv
here = Path(__file__).resolve().parent
def rows(path):
    with (here/path).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))
m = rows('mesh-results.csv')
assert len(m) == 5 and len({r['cells'] for r in m}) == 5
ref = float(m[-1]['Cd'])
for r in m:
    drag = float(r['Cd'])
    assert abs(float(r['Cdown'])/drag - float(r['efficiency'])) < 1e-6
    print(r['cells'], 'drag difference %', round(100*(drag/ref-1),2))
for case in ('grid98555','grid150827','wingfinish'):
    group = [r for r in rows('component-loads.csv') if r['case']==case and r['window']=='combined']
    assert len(group)==4
    for key in ('Cd','Cdown','Cm'):
        v = sum(float(r[key])*(-1 if r['part']=='total' else 1) for r in group)
        assert abs(v)<1e-6,(case,key,v)
for r in rows('scaling.csv'):
    duration = int(r['clock570_s'])-int(r['clock50_s'])
    assert duration > 0 and float(r['peak_Co']) < 0.7
    assert abs(float(r['Cd_last']) - 0.13943310815)<9e-8
    print(r['ranks'], 'ms/step',round(duration*1000/520,2),'speedup',round(62/duration,3),
          'core h/1000 steps',round(int(r['ranks'])*duration/520*1000/3600,4))
