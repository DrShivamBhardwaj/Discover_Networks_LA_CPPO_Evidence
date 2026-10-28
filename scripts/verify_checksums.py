"""Verify every packaged artifact using stdlib only."""
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'SHA256_MANIFEST.json').read_text())
fail=[]
for rel,expected in manifest.items():
 p=root/rel
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:fail.append(rel)
print(f'Checked {len(manifest)} files; mismatches: {len(fail)}')
for item in fail:print('MISMATCH',item)
sys.exit(bool(fail))
