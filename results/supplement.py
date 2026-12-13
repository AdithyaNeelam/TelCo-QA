"""Post-protocol diagnostics; no model fitting."""
from pathlib import Path
import pandas as pd,numpy as np,sys,json,collections,time
from src.metrics import metric_03_naturalness as nat,indiclid_v5 as lid,metric_04_annotation_availability as ann
o=Path(__file__).resolve().parent
e=pd.read_excel('data/raw/TelCo-QA-Dataset(2).xlsx',keep_default_na=False)
d=pd.read_excel('data/raw/TelCo-QA-Dataset.xlsx',keep_default_na=False)
pairs=[];counts=collections.Counter();skip=0
for x,y in zip(e.text,e.language_codes):
 t=x.split();l=y.split()
 if len(t)!=len(l):skip+=1;continue
 counts.update(l)
 pairs.extend((w,z) for w,z in zip(t,l) if z in ['te','en'])
rows=[];mat=[]
def script(w):return {'Latin':'en','Telugu':'te'}.get(lid.token_script(w),'other')
def lex(w):return {'english':'en','telugu':'te'}.get(nat.identify_token(w.lower()),'other')
for k,fn in [('script',script),('lexicon',lex)]:
 start=time.perf_counter();cm=collections.Counter((y,fn(w)) for w,y in pairs);elapsed=time.perf_counter()-start
 for y in ['te','en']:
  mat.append(dict(method=k,reference=y,**{z:cm[y,z] for z in ['te','en','other']}))
  tp=cm[y,y];n=sum(v for (a,b),v in cm.items() if a==y);pred=sum(v for (a,b),v in cm.items() if b==y)
  rows.append(dict(method=k,label=y,support=n,precision=tp/pred if pred else None,recall=tp/n,f1=2*tp/(pred+n),coverage=1-sum(cm[z,'other'] for z in ['en','te'])/len(pairs),accuracy=(cm['te','te']+cm['en','en'])/len(pairs),seconds=elapsed))
pd.DataFrame(rows).to_csv(o/'token_baselines.csv',index=False)
pd.DataFrame(mat).to_csv(o/'token_contingency.csv',index=False)
a=pd.read_csv(next(Path(sys.argv[1]).glob('*/M03/records.csv')))
d['N']=a.naturalness_score
d.groupby('source').N.agg(['size','mean','std']).to_csv(o/'sources.csv')
g=d.groupby('text').N.agg(['sum','size']).values
rng=np.random.default_rng(42)
res=[]
for _ in range(2000):
 s,n=g[rng.integers(len(g),size=len(g))].sum(axis=0);res.append(s/n)
f=pd.DataFrame({'N':a.naturalness_score,'CMI':100*np.minimum(a.identified_telugu_tokens,a.identified_english_tokens)/(a.identified_telugu_tokens+a.identified_english_tokens)})
h=pd.read_csv(o/'noise.csv').pivot(index='row',columns='condition',values='N')
h.subtract(h.original,axis=0).describe().T.to_csv(o/'paired_deltas.csv')
(o/'supplement.json').write_text(json.dumps(dict(alignment_skips=skip,tags=counts,tokens=len(pairs),cluster_bootstrap_percentiles=np.percentile(res,[2.5,97.5]).tolist(),deduplicated_mean=d.drop_duplicates('text').N.mean(),CMI_defined=int(f.CMI.count())),indent=2))

