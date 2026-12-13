from common import *
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
d=read();summary=[];output=[]
print(pd.crosstab(d.source,d.topic).to_string())
for s,t in d.groupby('source'):
 train=d[(d.source!=s)&(~d.text.isin(t.text))]
 if train.topic.nunique()<2:print('insufficient training classes',s);continue
 m=make_pipeline(TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=2),LogisticRegression(max_iter=400,random_state=42))
 start=clock();m.fit(train.text,train.topic);p=m.predict_proba(t.text);pred=m.classes_[p.argmax(axis=1)]
 summary.append(dict(source=s,n=len(t),train=len(train),seen_label=t.topic.isin(m.classes_).mean(),seconds=clock()-start,accuracy=accuracy_score(t.topic,pred)))
 output.extend(dict(row=i+1,prediction=z,confidence=max(c)) for i,z,c in zip(t.index,pred,p))
out('M05_holdout',summary);out('M05_holdout_predictions',output,True)
