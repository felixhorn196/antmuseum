from collections import Counter
from pathlib import Path
import json, sys

def main(path):
    data = json.loads(Path(path).read_text())
    specs = data.get('specimens', [])
    subfamilies = Counter(s.get('clade','Unknown') for s in specs)
    roles = Counter(s.get('role','Unknown') for s in specs)
    body = Counter(s.get('bodyPlan','Unknown') for s in specs)
    lines = []
    lines.append(f'Specimens: {len(specs)}')
    lines.append('Subfamilies: ' + ', '.join(f'{k}={v}' for k,v in sorted(subfamilies.items())))
    lines.append('Roles: ' + ', '.join(f'{k}={v}' for k,v in sorted(roles.items())))
    lines.append('Body plans: ' + ', '.join(f'{k}={v}' for k,v in sorted(body.items())))
    out = Path(path).with_name('coverage_report.txt')
    out.write_text('
'.join(lines))
    print('
'.join(lines))

if __name__ == '__main__':
    main(sys.argv[1])
