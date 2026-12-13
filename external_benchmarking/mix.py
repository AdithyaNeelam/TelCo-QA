from common import *
from src.metrics import metric_03_naturalness as v
d=read();b=read('secondary')
m=json.loads(Path('results/primary.json').read_text(encoding='utf8'))
a=pd.read_csv(Path(sys.argv[1])/'M03/records.csv')
assert list(a.record_id)==list(range(1,len(d)+1)) and round(a.naturalness_score.mean(),2)==90.79
def measures(tags):
 t=[x for x in tags if x in ('en','te')];n=len(t);c=t.count('te')
 return [n,100*min(c,n-c)/n if n else None,2*c*(n-c)/(c**2+(n-c)**2) if n else None,sum(x!=y for x,y in zip(t,t[1:]))/(n-1) if n>1 else None]
assert measures(['en','te'])==[2,50,1,1]
summary=[]
for name,y in [('lexicon',d),('workbook',b)]:
 start=clock()
 if name=='lexicon':tags=[[{'english':'en','telugu':'te'}.get(v.identify_token(w)) for w in v.tokenize(x)] for x in y.text]
 else:tags=[x.split() for x in y.language_codes]
 runtime=clock()-start;start=clock()
 z=pd.DataFrame([measures(t) for t in tags],columns=['retained','CMI','M','I']);secs=clock()-start;z.insert(0,'row',z.index+1)
 if name=='lexicon':z['N']=a.naturalness_score
 for col in ['CMI','M','I']:
  summary.append(dict(source=name,measure=col,n=z[col].count(),coverage=z[col].count()/len(y),mean=z[col].mean(),median=z[col].median(),rho_N=z[col].corr(z.N,method='spearman') if 'N' in z else None,shared_tag_seconds=runtime,shared_index_seconds=secs))
 out('M03_'+name,z,True)
out('M03_summary',summary)
sample=d.drop_duplicates('text').sample(n=120,random_state=42)
sheet=pd.DataFrame(dict(code=['Q%03d'%n for n in range(1,121)],text=sample.text.tolist(),naturalness='',topic='',comments=''))
out('blind_sheet',sheet,True);out('sealed_key',dict(code=sheet.code,row=sample.index+1),True)

