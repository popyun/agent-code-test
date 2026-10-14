"""Check local Markdown links and the committed reference-model baseline."""
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
issues = []
files = sorted(ROOT.rglob('*.md'))
for path in files:
    content = path.read_text(encoding='utf-8')
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', content):
        if target.startswith(('https://', 'http://', '#', 'mailto:')):
            continue
        target = unquote(target.split('#', 1)[0])
        if not (path.parent / target).is_file():
            issues.append(f'{path.relative_to(ROOT)}: missing link {target}')

baseline = json.loads((ROOT / 'docs' / 'verification-baseline.json').read_text(encoding='utf-8'))
model_path = ROOT / baseline['source_path']
if hashlib.sha256(model_path.read_bytes()).hexdigest() != baseline['source_sha256']:
    issues.append('Reference source differs from committed verification baseline')
spec = importlib.util.spec_from_file_location('checked_gate_model', model_path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
result = module.run_checks()
if result != baseline['result']:
    issues.append('Reference result differs from committed verification baseline')
if issues:
    for issue in issues:
        print(issue, file=sys.stderr)
    raise SystemExit(1)
print(json.dumps({'markdown_files_checked': len(files), 'local_links': 'passed',
                  'reference_source': 'matched', 'reference_result': 'matched',
                  'targeted_assertions': result['targeted_assertions']}, indent=2))
