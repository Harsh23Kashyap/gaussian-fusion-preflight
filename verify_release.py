"""Verify frozen inputs, first/fresh scientific outputs and website projection."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root=Path(__file__).resolve().parent
for name,expected in json.loads((root/'seal.json').read_text()).items():
 assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected,name
before={name:(root/name).read_bytes() for name in ['analysis/results.json','analysis/independent-check.json']}
subprocess.run([sys.executable,'study.py'],cwd=root,check=True)
subprocess.run([sys.executable,'check.py'],cwd=root,check=True)
for name,body in before.items():assert (root/name).read_bytes()==body,name
assert (root/'web/results.json').read_bytes()==before['analysis/results.json']
print('Four sealed inputs and both first/fresh outputs preserved; full website projection exact')
