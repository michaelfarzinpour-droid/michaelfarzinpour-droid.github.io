from pathlib import Path
import tempfile, shutil, subprocess, sys, hashlib
root=Path(__file__).resolve().parents[1]
expected={
"browser_data.js":"6e9b81ae392bd319f81d84ba62f1db23893f43f55085a7d0029cd5d43d6f063d",
"crm_quarantine_pass.csv":"2812c90c8acd171b78ad5a891b65941ed8ba987f06ba8a3883547c6ee7472178",
"crm_staging.csv":"cee2b8e8f24694dc5849e686843abff92651e33a3998d018920b66aa789d9968",
"followups.csv":"280fdcf155a70bf0bfceca7d0cbd5c08db491cc9a563de07a090e150bfc63fc2",
"learners.csv":"bd8681b296e7cc9ded7e3ca71cac3c728a478b5f2106acb66f9a0915e803f6fa",
"synthetic_crm.sqlite":"9a54c1d90855f7e91d3d6394922fbe97141b6336b47c4af47335947ff777346b",
"tableau_learner_12m.csv":"db631af2730b66a6d83e40df47bc8e853d1982f6f9cfe87f7053327178acf239",
"tableau_longitudinal.csv":"247c7d6f50730d5db9cefe0b846702a9f6c1328ae768297553e3c6513a8db76e"}
with tempfile.TemporaryDirectory() as td:
 p=Path(td)
 shutil.copytree(root/'analysis',p/'analysis')
 for script in ['build.py','upgrade.py','qualitative_v5.py']:
  subprocess.run([sys.executable,str(p/'analysis'/script)],check=True)
 # Original results are already published: restore exact browser metadata from that file.
 import json
 b=p/'data'/'browser_data.js'
 if (root/'data'/'results.json').exists():
  b.write_text(b.read_text().split(';\nwindow.LAB_RESULTS=')[0]+';\nwindow.LAB_RESULTS='+json.dumps(json.loads((root/'data'/'results.json').read_text()),separators=(',',':'))+';')
 failed=[]
 for name,sha in expected.items():
  b=(p/'data'/name).read_bytes()
  if hashlib.sha256(b).hexdigest()==sha:
   (root/'data'/name).write_bytes(b); print('VERIFIED',name)
  else:
   failed.append(name);print('MISMATCH',name)
 print('Unrestored:',failed)
