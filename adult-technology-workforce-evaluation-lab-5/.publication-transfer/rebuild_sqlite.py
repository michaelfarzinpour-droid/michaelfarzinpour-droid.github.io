import pandas as pd, sqlite3, hashlib, pathlib, tempfile, shutil
D=pathlib.Path(__file__).resolve().parents[1]/'data'
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)/'synthetic_crm.sqlite'
 con=sqlite3.connect(p)
 print('SQLite',sqlite3.sqlite_version)
 for name,file in [('sites','sites'),('learners','learners'),('followups','followups'),('qualitative','scripted_qualitative'),('quasi_rollout','quasi_rollout'),('crm_staging','crm_staging'),('crm_exceptions','crm_exceptions'),('employment_transitions','employment_transitions'),('response_model','response_model'),('qualitative_v5','qualitative_v5')]:
  df=pd.read_csv(D/(file+'.csv'),float_precision='round_trip')
  df.to_sql(name,con,index=False,if_exists='replace')
  if name=='qualitative':
   con.execute('CREATE UNIQUE INDEX IF NOT EXISTS learner_key ON learners(learner_id)')
   con.execute('CREATE UNIQUE INDEX IF NOT EXISTS followup_key ON followups(learner_id,followup_month)')
   con.commit()
 assert con.execute('PRAGMA integrity_check').fetchone()==('ok',)
 con.close()
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 print(p.stat().st_size,digest)
 assert digest=='9a54c1d90855f7e91d3d6394922fbe97141b6336b47c4af47335947ff777346b'
 shutil.copyfile(p,D/p.name)
