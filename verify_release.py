"""Verify preserved evidence and a separate cross-platform numerical reproduction."""
import hashlib
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
for name, expected in json.loads((root / 'seal.json').read_text()).items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == expected, name
assert (root / 'web/results.json').read_bytes() == (root / 'analysis/results.json').read_bytes()
report = dict(passed=False, absolute_tolerance=1e-10, relative_tolerance=1e-12,
              raw_numerical_differences=0, max_absolute_difference=0.,
              identical_control_nonunique_weights=[], examples=[])

def compare(a, b, path):
    if isinstance(a, dict):
        assert set(a) == set(b), path
        for key in a:
            # Identical-density objective is identically zero: grid argmax/min
            # may differ by machine roundoff. Preserve every raw choice in report.
            if a.get('identical') is True and key in {'integral_weight','printed_min_weight','printed_max_weight'}:
                if a[key] != b[key]:
                    report['identical_control_nonunique_weights'].append(dict(case=a['id'],field=key,saved=a[key],fresh=b[key]))
                continue
            compare(a[key], b[key], f'{path}/{key}')
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x,y) in enumerate(zip(a,b)):
            compare(x,y,f'{path}/{i}')
    elif isinstance(a, (float,int)) and not isinstance(a,bool):
        assert math.isfinite(a) and math.isfinite(b), path
        assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-10), (path,a,b)
        if a != b:
            report['raw_numerical_differences'] += 1
            report['max_absolute_difference'] = max(report['max_absolute_difference'],abs(a-b))
            if len(report['examples'])<20:
                report['examples'].append(dict(path=path,saved=a,fresh=b))
    else:
        assert a == b, (path,a,b)

with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)
    (target/'analysis').mkdir()
    for name in ['study.py','check.py']:
        shutil.copy2(root/name,target/name)
    subprocess.run([sys.executable,'study.py'],cwd=target,check=True)
    subprocess.run([sys.executable,'check.py'],cwd=target,check=True)
    for name in ['results.json','independent-check.json']:
        compare(json.loads((root/'analysis'/name).read_text()),json.loads((target/'analysis'/name).read_text()),name)
    # Confirm every identical control remains numerically zero on the sampled curve.
    for row in json.loads((target/'analysis/results.json').read_text())['cases']:
        if row['identical']:
            assert abs(row['information'])<1e-10
            assert all(abs(point[key])<1e-10 for point in row['grid'] for key in ['integral','printed'])
report['passed']=True
(root/'PORTABILITY_REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
