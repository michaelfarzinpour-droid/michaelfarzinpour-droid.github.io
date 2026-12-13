from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
s=json.loads((root/'results/summary.json').read_text())
html=(root/'src/dashboard_template.html').read_text().replace('__DATA__',json.dumps(s,allow_nan=False))
(root/'index.html').write_text(html)
