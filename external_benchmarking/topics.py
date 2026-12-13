from common import *
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB,MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer,CountVectorizer
from sklearn.pipeline import make_pipeline
from scipy.spatial.distance import jensenshannon
from scipy.stats import entropy
d=read();x=d.text;y=d.topic
labels=sorted(y.unique());assert len(labels)==7
q=np.ones(7)/7
splits=list(StratifiedGroupKFold(5,shuffle=True,random_state=42).split(x,y,x))
def dist(pred):
 p=pred.value_counts().reindex(labels,fill_value=0).values/len(y)
 return dict(**dict(zip(labels,p)),entropy_nats=entropy(p),NDDS=100*entropy(p)/np.log(7),HHI=p@p,JSD_bits=jensenshannon(p,q,base=2)**2,TV=sum(abs(p-q))/2,overlap=100*np.minimum(p,q).sum())
rows=[];ds=[dict(system='existing',**dist(y))]
for k,vec,clf in [('wordNB',CountVectorizer(ngram_range=(1,2)),MultinomialNB()),('charCNB',TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=2),ComplementNB()),('charLR',TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=2),LogisticRegression(max_iter=400,random_state=42))]:
 model=make_pipeline(vec,clf);model.fit(x[:80],y[:80]);assert len(model.predict(x[80:82]))==2
 start=clock();a=[]
 for fold,(i,j) in enumerate(splits):
  assert set(x.iloc[i]).isdisjoint(x.iloc[j])
  model.fit(x.iloc[i],y.iloc[i]);probs=model.predict_proba(x.iloc[j]);assert sorted(model.classes_)==labels
  a.extend(dict(row=int(t+1),fold=fold,reference=y.iloc[t],prediction=labels[np.argmax(p)],confidence=max(p),**dict(zip(labels,p))) for t,p in zip(j,probs))
 elapsed=clock()-start;f=pd.DataFrame(a).sort_values('row');assert f.row.tolist()==list(range(1,len(x)+1))
 out('M05_'+k,f,True);out('M05_confusion_'+k,pd.crosstab(f.reference,f.prediction).reset_index())
 ds.append(dict(system=k,**dist(f.prediction)));rows.append(dict(system=k,n=len(y),coverage=1,seconds=elapsed,**perf(y,f.prediction,labels)))
out('M05_classification',rows);out('M05_distribution',ds)
