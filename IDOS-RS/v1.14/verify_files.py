"""Check that all listed files still match the supplied local manifest."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
lines=(root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
for line in lines:
    expected,name=line.split('  ',1)
    path=(root/name).resolve()
    if not path.is_relative_to(root) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        raise SystemExit('Mismatch or absent file: '+name)
print(len(lines),'listed files match the manifest')
