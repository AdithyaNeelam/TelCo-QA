from common import *
from src.metrics import metric_02_transliteration_score as v
from indic_transliteration import sanscript as s
import jellyfish as j
from rapidfuzz.distance import Levenshtein
from itertools import combinations
d=read();freq=collections.Counter(t for x in d.text for t in v.tokenize(x) if v.is_roman_token(t));assert freq.total()==72652
ref=Path('data/reviews/metric_02/transliteration_candidates_reviewed.csv')
assert sha(ref)=='685bc4b2d8fbecb7bd45f2559d009fee16b2b79a32e7227188383a4efeed0e59'
pairs=pd.read_csv(ref).query("decision!='unsure'");assert len(pairs)==545
lex=collections.defaultdict(collections.Counter)
f=next(Path('../dak').rglob('te.translit.sampled.train.tsv'));print('Dakshina train',sha(f))
for line in f.read_text(encoding='utf8').splitlines():
 a,b,c=line.split('\t');lex[b][a]+=int(c)
def lookup(t):return [k for k,_ in sorted(lex[t].items(),key=lambda p:(-p[1],p[0]))[:5]]
rows=[]
for name,fn in [('Dakshina',lookup),('ITRANS',lambda t:[s.transliterate(t,s.ITRANS,s.TELUGU)]),('Metaphone',lambda t:[j.metaphone(t)]),('Soundex',lambda t:[j.soundex(t)]),('Edit80',lambda t:[t])]:
 assert any(fn(x) for x in ['nenu','amma','mana'])
 start=clock();pred={t:fn(t) for t in freq};key={t:q[0] for t,q in pred.items() if q and q[0]}
 if name=='Edit80':
  def root(t):
   while key[t]!=t:t=key[t]
   return t
  for a,b in combinations(sorted(freq),2):
   if Levenshtein.normalized_similarity(a,b)>=.8:key[root(b)]=root(a)
  key={t:root(t) for t in key}
 fam=collections.defaultdict(list)
 for t,k in key.items():fam[k].append(t)
 elapsed=clock()-start
 out('M02_'+name,[dict(token=t,n=freq[t],key=key.get(t),ranked='|'.join(pred[t])) for t in freq],True)
 groups=[];values=[]
 for k,members in fam.items():
  counts=np.array([freq[t] for t in members]);n=sum(counts)
  if len(counts)<2 or n<5:continue
  p=counts/n;c=round(100*(1+sum(p*np.log2(p))/np.log2(len(p))),2);groups.append((n,c))
  values.append(dict(key=k,variants='|'.join(members),n=n,V1=c))
 if values:out('M02_families_'+name,values,True)
 decision=[]
 for a,b,y in pairs[['token_a','token_b','decision']].values:
  valid=a in key and b in key;decision.append(dict(a=a,b=b,ref=y,covered=valid,match=valid and key[a]==key[b]))
 out('M02_pairs_'+name,decision,True)
 t=pd.DataFrame(decision);y=t.ref=='yes';z=t.match
 tp=sum(y&z);fp=sum(~y&z);fn=sum(y&~z);mass=sum(n for n,c in groups)
 rows.append(dict(system=name,types=len(key),occurrences=sum(freq[t] for t in key),covered_pairs=sum(t.covered),families=len(groups),eligible=mass,V1=sum(n*c for n,c in groups)/mass if mass else None,TP=tp,FP=fp,FN=fn,precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn),F1=2*tp/(2*tp+fp+fn),seconds=elapsed))
out('M02_results',rows)
