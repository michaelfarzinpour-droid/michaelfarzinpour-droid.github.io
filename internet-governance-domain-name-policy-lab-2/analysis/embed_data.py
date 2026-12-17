from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'data/lab.json').read_text())
data['documents']=[{'name':str(path.name),'body':path.read_text()} for path in [root/'deliverables'/name for name in ('implementation_charter.md','decision_memo.md','methodology.md','executive_brief.md','issue_escalation_sop.md','community_update.md','ai_verification_protocol.md')]+[root/'analysis'/'build_data.py',root/'analysis'/'validate.R']]
p=root/'index.html'
html=p.read_text()
html=re.sub(r'(?<=<script id="lab-data" type="application/json">).*?(?=</script>)',lambda _:json.dumps(data,ensure_ascii=False).replace('</','<\\/'),html,flags=re.S)
p.write_text(html)
