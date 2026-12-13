from common import *
from langid.langid import LanguageIdentifier,model
import fasttext
from src.metrics import indiclid_v5 as v
A=read();B=read('secondary')
assert sha('../ftn.bin')=='ffadd99123b7a148e4c7de4f77fad8766f818793d37e16b15b847fea01a30805'
assert sha('../ftr.bin')=='b691f6c44ad1ba04e18d1d8c649ecd3f7f091075600c9d78f3ce5d6c930fa7bf'
ft,ftn,ftr=[fasttext.load_model('../'+f) for f in ['lid.176.ftz','ftn.bin','ftr.bin']]
li=LanguageIdentifier.from_modelstring(model,norm_probs=False)
def predict(name,x):
 t=' '.join(x.split())
 if not t:return 'Unknown','',None
 if name=='langid':
  p=li.nb_classprobs(li.instance2fv(t));k=int(np.argmax(p));raw=str(li.nb_classes[k]);c=float(1/np.exp(p-p[k]).sum());assert np.isfinite(c)
 elif name=='V5':
  seg,_=v.make_language_segments(x,1,ftn,ftr)
  if len(seg)!=1:return 'Unknown','no_single_segment',None
  a=seg[0];return {'English':'en','Telugu':'te','Unknown':'Unknown'}.get(a['predicted_language'],'Other'),a['raw_model_label'] or a['prediction_method'],a['model_confidence']
 else:
  m=ft if name=='fastText' else ftr if v.token_script(t)=='Latin' else ftn
  z,c=m.predict(t);raw=z[0].replace('__label__','');c=float(c[0])
 code=raw.split('_')[0];return {'en':'en','te':'te','eng':'en','tel':'te'}.get(code,'Other'),raw,float(c)
systems=['fastText','langid','IndicFT','V5']
for s in systems:print('smoke',s,[predict(s,x) for x in ['hello','తెలుగు']])
rows=[];summ=[]
for s in systems[:2]:
 start=clock();a=[(i+1,*predict(s,x)) for i,x in enumerate(A.text)];secs=clock()-start
 out('M01_'+s,pd.DataFrame(a,columns=['row','prediction','raw','confidence']),True)
 c=collections.Counter(t[1] for t in a)
 summ.append(dict(system=s,n=len(a),coverage=1-c['Unknown']/len(a),seconds=secs,**{k:c[k] for k in ['en','te','Other','Unknown']}))
out('M01_sentences',summ)
a=[]
for i,x in enumerate(A.text[:32]):
 seg,_=v.make_language_segments(x,i+1,ftn,ftr)
 for g in seg:
  for s in systems:
   y,z,c=predict(s,g['segment_text'])
   a.append([s,i+1,g['segment_index'],g['start_char'],g['end_char'],g['segment_alphabetic_char_count'],y,z,c])
a=pd.DataFrame(a,columns='system row segment start end letters mapped raw confidence'.split())
out('M01_segments',a,True)
g=a.groupby(['system','mapped']).letters.sum().unstack(fill_value=0).reindex(columns=['te','en','Other','Unknown'],fill_value=0)
g['fit_known']=100*(g.te+g.en)/(g.te+g.en+g.Other);out('M01_letter_fit',g.reset_index())
tok=[]
for i,(t,l) in enumerate(zip(B.text[:32],B.language_codes[:32])):
 assert len(t.split())==len(l.split())
 tok.extend((i+1,j+1,x,y) for j,(x,y) in enumerate(zip(t.split(),l.split())) if y in ('te','en'))
for s in systems:
 start=clock();z=[(i,j,y,*predict(s,x)) for i,j,x,y in tok];secs=clock()-start
 f=pd.DataFrame(z,columns='row position tag prediction raw confidence'.split())
 out('M01_tokens_'+s,f,True)
 out('M01_confusion_'+s,pd.crosstab(f.tag,f.prediction).reset_index())
 rows.append(dict(system=s,n=len(f),seconds=secs,coverage=(f.prediction!='Unknown').mean(),**perf(f.tag,f.prediction,['en','te'])))
out('M01_tokens',rows)

