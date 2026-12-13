from pathlib import Path
import sys,json,numpy as np,pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
dest=root/'figures';dest.mkdir(exist_ok=True)
def read(x):return pd.read_csv(root/(x+'.csv'))
A=pd.read_csv(next(Path(sys.argv[1]).glob('*/M03/records.csv')))
c='#116a73';b='#355597';r='#b34e25';ink='#142c42'
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.titlecolor':ink,'axes.titlelocation':'left','axes.titlepad':12,'axes.edgecolor':'#9caebc','text.color':ink,'axes.labelcolor':ink,'svg.fonttype':'none','svg.hashsalt':'telco'})
def page(title):
 global fig,ax
 fig,ax=plt.subplots(2,2,figsize=(12,8.2),layout='constrained')
 fig.suptitle(title,fontsize=17,fontweight='bold',color=ink)
def finish(name):
 for ext in ['png','pdf','svg']:fig.savefig(dest/(name+'.'+ext),dpi=210,bbox_inches='tight')
 plt.close(fig)
def bars(a,x,y,title,lim=100):
 a.barh(x,y,color=c,height=.62);a.set(xlim=(0,lim*1.15),title=title);a.invert_yaxis()
 for i,v in enumerate(y):a.text(v+.016*lim,i,f'{v:.2f}',va='center',fontsize=9)
def heat(a,x,labels,title):
 a.imshow(x,cmap='RdBu',vmin=-1,vmax=1,aspect='auto')
 a.set(xticks=range(len(labels)),xticklabels=labels,yticks=range(len(labels)),yticklabels=labels,title=title)
 for i,j in np.ndindex(x.shape):a.text(j,i,f'{x[i,j]:.2f}',ha='center',va='center',color='white' if abs(x[i,j])>.6 else ink,fontsize=8)
s=json.loads((root/'diagnostics.json').read_text())['primary']
page('TelCo-QA   /   Primary workbook     •     7,223 records')
v=read('components').dropna(subset=['score']);names=['M02 reviewed','M03 heuristic','M04 availability','M05 uniform']
bars(ax[0,0],names,v.score,'A   Component scores  ·  M01 unavailable')
bars(ax[0,1],names,v.contribution,'B   Contributions  ·  10 points unresolved',30)
letters=s['letters'];bars(ax[1,0],list(letters),100*np.array(list(letters.values()))/sum(letters.values()),'C   Alphabetic characters by script (%)')
z=read('missingness');a=ax[1,1];mat=z[['availability','complete','partial','empty']].values.T
a.imshow(mat,cmap='Blues',vmin=0,vmax=100,aspect='auto');a.set(xticks=range(5),xticklabels=['0','10','25','50','100'],xlabel='Sentiment masked (% nominal)',yticks=range(4),yticklabels=['Cells present','Complete','Partial','Empty'],title='D   Controlled field removal (%)')
for i,j in np.ndindex(mat.shape):a.text(j,i,f'{mat[i,j]:.1f}',color='white' if mat[i,j]>55 else ink,ha='center',va='center')
finish('overview')
page('Spelling variation   /   Reviewed evidence only')
f=read('families').sort_values('total_occurrences',ascending=False)
for a,col,title in [(ax[0,0],'total_occurrences','A   Eligible occurrences by family'),(ax[0,1],'entropy_consistency_pct','B   V1 normalized entropy consistency (%)')]:
 a.bar(range(1,len(f)+1),f[col],color=c);a.set(title=title,xlabel='Family rank by frequency')
ax[0,1].set_ylim(0,100)
p=read('pair_benchmark').iloc[:3];a=ax[1,0]
for i,k in enumerate(['precision','recall','F1']):a.bar(np.arange(3)+.24*(i-1),p[k],.24,label=k,color=[c,b,r][i])
a.set(xticks=range(3),xticklabels=['Edit ≥ 0.80','Phonetic','Both'],ylim=(0,1.24),title='C   Selected candidate pairs  ·  n = 545');a.legend(ncol=3,frameon=False,fontsize=9)
a=ax[1,1];a.axis('off');a.text(.02,.91,'D   Different estimands',weight='bold',size=13);a.text(.02,.77,'Reviewed V1    |    19.60 points\n100 × [1 − H(count shares) / log₂(k)]\n23 families weighted by occurrence count\n\nAutomatic    |    Unavailable\n100 × Σ cⱼ(cⱼ − 1) / [n(n − 1)] per family\nRequires independent recovery of supported families.\nNo automatic value was substituted.',va='top',linespacing=1.6)
finish('spelling')
page('Naturalness   /   Heuristic behavior and sensitivity')
labels=['Coverage','Stability','Script','Repeat','Format']
a=ax[0,0];a.boxplot(A.iloc[:,1:6].values,tick_labels=labels,showfliers=False,whis=(5,95),medianprops={'color':r,'linewidth':2});a.set(title='A   Components  ·  5th–95th percentile whiskers',ylim=(0,105))
a=ax[0,1];a.hist(A.naturalness_score,bins=np.arange(60,103,2),color=c);a.set(title='B   High 6,898   /   Medium 325   /   Low 0',xlabel='Record score',ylabel='Records')
heat(ax[1,0],read('primaryspearman').iloc[:7,1:8].values,['L','S','C','R','F','N','CMI'],'C   Spearman correlations  ·  panel A order')
a=ax[1,1];delta=read('primaryablation').delta;a.barh(labels,delta,color=[c if x>0 else r for x in delta]);a.axvline(0,color=ink,lw=.8);a.set(title='D   Change after omitting one component',xlabel='Change in mean score (points)')
finish('naturalness')
page('Domain objectives   /   Consequences for the composite')
d=read('domains');a=ax[0,0];a.barh([x.split(' &')[0] for x in d.domain],d.percentage,color=c);a.axvline(100/7,color=r,ls='--',label='Uniform');a.legend(frameon=False);a.set(title='A   Observed topic shares (%)')
a=ax[0,1];v=read('domain_stress')
for k,l in zip(['uniform','alternate','target'],['Uniform','50% sports reference','25% sports minimum']):a.plot(v.transfer*100,v[k],marker='o',label=l)
a.legend(frameon=False,fontsize=8);a.set(xlabel='Mass transferred toward sports (%)',title='B   Objective scores under redistribution')
t=read('sensitivity');t=t[t.state=='partial']
for a,y,title in [(ax[1,0],t[~t.setting.str.contains(' x')],'C   Completion intervals by scenario'),(ax[1,1],t[t.setting.str.contains('x0.5|x1.5')],'D   One weight changed at a time')]:
 a.hlines(y.setting,y.low,y.high,color=c,lw=4);a.scatter(y.low,y.setting,color=b);a.scatter(y.high,y.setting,color=r);a.set(xlim=(45,80),title=title,xlabel='Feasible points with M01 unresolved');a.invert_yaxis()
finish('domains')
