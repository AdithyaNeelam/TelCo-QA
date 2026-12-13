from common import *
from src.metrics.metric_04_annotation_availability import is_missing_annotation
import duckdb,inspect
from great_expectations.expectations.metrics.column_map_metrics.column_values_non_null import ColumnValuesNonNull as GX
gx=inspect.unwrap(GX._pandas)
print(inspect.signature(gx))
con=duckdb.connect(':memory:');con.execute("SET threads=1")
def sql(s):
 f=pd.DataFrame({'val':s.map(lambda x:None if pd.isna(x) else str(x))})
 return con.execute('select val is null from f').fetchnumpy()['(val IS NULL)']
def standard(x):
 return None if x is None or (isinstance(x,str) and x.strip().lower() in {'','na','n/a','null','not annotated'}) else x
rules={'GX':lambda s:~gx(GX,s),'SQL':sql,'TelCo':lambda s:s.map(is_missing_annotation)}
controls=[None,'','  ','NA','n/a','NULL','not annotated',0,False,'-','unknown']
probe=[]
for name,fn in rules.items():
 z=fn(pd.Series(controls,dtype=object));assert z[0] and not z[7] and not z[8]
 probe.extend(dict(system=name,value=repr(x),missing=bool(a)) for x,a in zip(controls,z))
out('M04_controls',probe)
d=read()[['sentiment','topic']];rng=np.random.default_rng(42);order=rng.permutation(d.size)
truth=np.zeros(d.size,bool);rows=[];masks=[]
for rate in [0,.01,.1,.25,.5]:
 a=d.to_numpy(dtype=object).flatten();n=round(rate*d.size);truth[order[:n]]=True
 for i,k in enumerate(order[:n]):a[k]=controls[i%7]
 for policy in ['native','common']:
  x=pd.DataFrame(a.reshape(d.shape),columns=d.columns)
  for name,fn in rules.items():
   start=clock();b=x.apply(lambda s:fn(s.map(standard) if policy=='common' else s)).to_numpy(bool)
   secs=clock()-start;z=b.ravel();tp=sum(z&truth);fp=sum(z&~truth);fnn=sum(~z&truth)
   def div(u,v):return u/v if v else None
   masks.append(pd.DataFrame(dict(row=np.arange(1,len(d)+1),rate=rate,policy=policy,system=name,truth1=truth[::2],truth2=truth[1::2],missing1=b[:,0],missing2=b[:,1],complete_pct=100*(1-b.mean(axis=1)))))
   rows.append(dict(rate=rate,policy=policy,system=name,n=n,TP=tp,FP=fp,FN=fnn,precision=div(tp,tp+fp),recall=div(tp,n),F1=div(2*tp,2*tp+fp+fnn),sentiment=100*(1-b[:,0].mean()),topic=100*(1-b[:,1].mean()),available=100*(1-z.mean()),error_pp=100*abs(z.mean()-truth.mean()),seconds=secs))
assert all(t['FN']==0 and t['FP']==0 for t in rows if t['policy']=='common');out('M04_detection',rows);out('M04_cells',pd.concat(masks),True)

