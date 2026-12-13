import pandas as pd,numpy as np,pytest
from pathlib import Path
o=Path(__file__).parent
def load(name,d='tables'):return pd.read_csv(o/d/(name+'.csv'))
def test_lid():
 for row in load('M01_tokens').itertuples():
  a=load('M01_confusion_'+row.system).set_index('tag').reindex(columns=['en','te','Other','Unknown'],fill_value=0)
  assert a.values.sum()==451 and np.isclose((a.loc['te','te']+a.loc['en','en'])/451,row.accuracy)
 assert (load('M01_sentences').iloc[:,4:].sum(axis=1)==7223).all()
def test_pairs():
 for a in load('M02_results').itertuples():
  assert a.TP+a.FN==51 and np.isclose(a.F1,2*a.TP/(2*a.TP+a.FP+a.FN))
def test_mix():
 z=load('M03_summary');assert len(z)==6 and (z.coverage<=1).all()
def test_nulls():
 d=load('M04_detection');assert len(d)==30 and (d.TP+d.FN==d.n).all()
 assert (d[d.policy=='common'].error_pp<1e-8).all()
 assert d[d.rate==0].available.eq(100).all()
def test_topics():
 d=load('M05_all_distribution')
 assert np.allclose(d.iloc[:,1:8].sum(axis=1),1) and np.allclose(d.overlap,100*(1-d.TV))
 for t in load('M05_all').itertuples():
  a=load('M05_confusion_'+t.system).iloc[:,1:].values
  assert a.sum()==7223 and np.isclose(a.trace()/7223,t.accuracy)
@pytest.mark.skipif(not (o/'private').exists(),reason='Local predictions required')
def test_local():
 for t in load('M05_all').system:
  f=load('M05_'+t,'private');assert list(f.row)==list(range(1,7224))
  assert np.allclose(f.iloc[:,5:].sum(axis=1),1,atol=.001)
 assert len(load('M04_cells','private'))==216690
 assert len(load('blind_sheet','private'))==120
 for a in load('M02_results').system:assert len(load('M02_pairs_'+a,'private'))==545

