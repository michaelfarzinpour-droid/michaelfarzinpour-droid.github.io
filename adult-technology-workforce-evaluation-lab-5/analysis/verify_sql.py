from pathlib import Path
import sqlite3,pandas as pd
P=Path(__file__).resolve().parents[1]; con=sqlite3.connect(P/'data/synthetic_crm.sqlite'); sql=(P/'analysis/queries.sql').read_text(); stmts=[]; buf=''
for line in sql.splitlines():
 if line.strip().startswith('--'): continue
 buf+=line+'\n'
 if sqlite3.complete_statement(buf): stmts.append(buf);buf=''
rows=[]
for i,stmt in enumerate(stmts,1):
 result=con.execute(stmt).fetchall();rows.append([i,len(result),'PASS'])
pd.DataFrame(rows,columns=['query','result_rows','status']).to_csv(P/'data/sql_verification.csv',index=False); assert len(rows)==35; print('35 SQL statements executed')
