from common import *
import fasttext,tempfile
from sklearn.model_selection import StratifiedGroupKFold
from scipy.spatial.distance import jensenshannon
from scipy.stats import entropy
d=read();x=d.text;y=d.topic
labels=sorted(y.unique());q=np.ones(7)/7;rows=[]
def line(i):return '__label__'+str(labels.index(y.iloc[i]))+' '+' '.join(x.iloc[i].split())
assert not any('__label__' in t for t in x)
with tempfile.TemporaryDirectory(dir=P) as temp:
 path=Path(temp)/'train.txt'
 def train(idx):
  path.write_text('\n'.join(map(line,idx))+'\n',encoding='utf8')
  return fasttext.train_supervised(input=str(path),epoch=20,lr=.5,wordNgrams=2,bucket=50000,dim=50,thread=1,verbose=0)
 assert train(range(80)).predict('good movie')[0]
 start=clock()
 for fold,(i,j) in enumerate(StratifiedGroupKFold(5,shuffle=True,random_state=42).split(x,y,x)):
  assert set(x.iloc[i]).isdisjoint(x.iloc[j]);model=train(i)
  for t in j:
   l,c=model.predict(' '.join(x.iloc[t].split()),k=7);z=[labels[int(a.replace('__label__',''))] for a in l]
   rows.append(dict(row=t+1,fold=fold,reference=y.iloc[t],prediction=z[0],confidence=c[0],**dict(zip(z,c))))
 elapsed=clock()-start
f=pd.DataFrame(rows).sort_values('row');assert len(f)==len(y)
out('M05_fastText',f,True);out('M05_confusion_fastText',pd.crosstab(f.reference,f.prediction).reset_index())
p=f.prediction.value_counts().reindex(labels,fill_value=0).values/len(y)
out('M05_fastText_scores',[dict(system='fastText',n=len(y),coverage=1,seconds=elapsed,**perf(y,f.prediction,labels))])
out('M05_fastText_distribution',[dict(system='fastText',**dict(zip(labels,p)),entropy_nats=entropy(p),NDDS=100*entropy(p)/np.log(7),HHI=p@p,JSD_bits=jensenshannon(p,q,base=2)**2,TV=sum(abs(p-q))/2,overlap=100*np.minimum(p,q).sum())])
