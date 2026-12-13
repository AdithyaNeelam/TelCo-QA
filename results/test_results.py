import json,csv,math,re
from pathlib import Path
p=Path(__file__).resolve().parent
def rows(name):
 with (p/(name+'.csv')).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def test_bounds():
 for f in ['primary','secondary']:
  m=json.loads((p/(f+'.json')).read_text())['master_score']
  assert m['state']=='partial' and m['mqs'] is None
  a=sum(x['contribution'] for x in m['components'].values() if x['score'] is not None)
  assert math.isclose(a,m['completion_range'][0]) and math.isclose(a+100*m['unresolved_weight'],m['completion_range'][1])
def test_domain():
 x=[int(v['record_count']) for v in rows('domains')]
 assert sum(x)==7223
 assert math.isclose(100*(1-sum(abs(n/7223-1/len(x)) for n in x)/2),float(rows('sensitivity')[0]['M05']),abs_tol=1e-5)
def test_entropy():
 g=rows('families');n=sum(int(t['total_occurrences']) for t in g)
 assert len(g)==23 and n==9191
 assert round(sum(int(t['total_occurrences'])*float(t['entropy_consistency_pct']) for t in g)/n,2)==19.60
def test_pairs():
 for a in rows('pair_benchmark')[:3]:
  t,f,n=[int(a[k]) for k in ['tp','fp','fn']]
  assert t+n==51 and math.isclose(2*t/(2*t+f+n),float(a['F1']),abs_tol=1e-7)
def test_masks():
 for a in rows('missingness'):
  assert math.isclose(100-50*int(a['removed'])/7223,float(a['availability']),abs_tol=1e-5)
def test_language():
 for a in rows('token_contingency'):
  assert sum(int(a[k]) for k in ['te','en','other'])=={'te':160286,'en':130620}[a['reference']]
def test_refs():
 refs=set(re.findall(r'@\w+\{(R\d+),',(p/'references.bib').read_text(encoding='utf8')))
 assert len(refs)==15
 for f in ['conference.tex','results_discussion.tex']:
  s=(p/f).read_text(encoding='utf8')
  assert refs==set(re.findall(r'R\d\d',s))
  for pic in re.findall(r'\{(figures/.*?\.pdf)\}',s):assert (p/pic).exists()

