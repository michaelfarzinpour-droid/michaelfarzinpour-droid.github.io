from pathlib import Path
import numpy as np
import pandas as pd
from statsmodels.datasets import anes96
ROOT=Path(__file__).resolve().parents[1]
d=anes96.load_pandas().data[['TVnews','age','educ','income','popul']].copy(); d.insert(0,'id',range(1,len(d)+1));d.to_csv(ROOT/'data/anes96_media.csv',index=False)
r=np.random.default_rng(587); n=2400; arm=np.array(['control']*(n//2)+['plain_language']*(n//2));r.shuffle(arm);p=np.where(arm=='control',.24,.30);a=pd.DataFrame({'id':range(1,n+1),'arm':arm,'converted':r.binomial(1,p)});a.to_csv(ROOT/'data/synthetic_message_test.csv',index=False)
