from common import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold','axes.titlecolor':'#17334a','axes.titlelocation':'left','axes.titlepad':12,'axes.edgecolor':'#a1b3ba','text.color':'#17334a','svg.fonttype':'none','svg.hashsalt':'qa'})
def get(name):return pd.read_csv(R/(name+'.csv'))
a=get('M01_tokens');b=get('M02_results');c=get('M03_summary');d=get('M04_detection')
e=pd.concat([get('M05_classification'),get('M05_fastText_scores')],ignore_index=True)
f=pd.concat([get('M05_distribution'),get('M05_fastText_distribution')],ignore_index=True)
out('M05_all',e);out('M05_all_distribution',f)
def page(title):
 global fig,axs
 fig,axs=plt.subplots(2,2,figsize=(12,8),layout='constrained')
 fig.suptitle(title,fontsize=16,color='#17334a',weight='bold')
def save(name):
 for ext in ['png','pdf','svg']:fig.savefig(F/(name+'.'+ext),dpi=185,bbox_inches='tight')
 plt.close(fig)
teal='#007774';blue='#4461a4';orange='#b64a21'
def bars(ax,x,y,title,limit=1):
 ax.barh(x,y,height=.62,color=teal);ax.set(xlim=(0,limit*1.16),title=title);ax.invert_yaxis()
 for i,v in enumerate(y):ax.text(v+limit*.012,i,f'{v:.3f}',va='center',fontsize=9)
page('Language and spelling   /   Matched reference units')
bars(axs[0,0],a.system,a.macro_F1,'A   Token macro-F1  ·  451 tags')
bars(axs[0,1],a.system,a.coverage,'B   Token coverage  ·  Other counts as a response')
bars(axs[1,0],b.system,b.F1,'C   Spelling-pair F1  ·  545 decisions')
ax=axs[1,1];ax.barh(b.system,b.FP,label='False merges',color=orange);ax.barh(b.system,b.FN,left=b.FP,label='Missed links',color=blue);ax.set_title('D   Pair errors  ·  unresolved pairs treated as no link');ax.legend(frameon=False);ax.invert_yaxis()
save('decisions')
page('Mixing and completeness   /   Distinct evaluation questions')
for ax,m,title in [(axs[0,0],'CMI','A   Minority share  ·  CMI'),(axs[0,1],'I','B   Adjacent switch fraction  ·  I-index')]:
 for y,col,label in [('lexicon',teal,'Primary / lexicon'),('workbook',orange,'Secondary / workbook')]:
  t=pd.read_csv(P/('M03_'+y+'.csv'))[m].dropna();ax.hist(t,bins=np.linspace(0,50 if m=='CMI' else 1,16),weights=np.ones(len(t))*100/len(t),histtype='step',color=col,label=label,lw=2)
 ax.legend(frameon=False);ax.set(title=title,ylabel='Defined rows (%)')
for ax,pol,title in [(axs[1,0],'native','C   Native policy'),(axs[1,1],'common','D   Common placeholder policy')]:
 for (name,z),col,ls in zip(d[d.policy==pol].groupby('system'),[teal,blue,orange],['-','--',':']):
  ax.plot(z.rate*100,z.error_pp,color=col,ls=ls,label=name,lw=2.6)
 ax.set(title=title+'  ·  overlapping curves',xlabel='Nominal injected cells (%)',ylabel='Absolute error (points)',ylim=(-2,46));ax.legend(frameon=False)
save('mixing')
page('Topic prediction   /   Five folds grouped by exact text')
bars(axs[0,0],e.system,e.macro_F1,'A   Agreement with topic field  ·  macro-F1')
bars(axs[0,1],e.system,e.seconds,'B   Training and prediction time (s)',max(e.seconds))
names=['Sports','Education','General','Movies','Multiple','Politics','Tech']
ax=axs[1,0];z=f.iloc[:,1:8].to_numpy()*100;ax.imshow(z,cmap='Blues',aspect='auto');ax.set(yticks=range(len(f)),yticklabels=f.system,title='C   Topic shares (%)');ax.set_xticks(range(7),names,rotation=28,ha='right')
for i,j in np.ndindex(z.shape):ax.text(j,i,f'{z[i,j]:.1f}',ha='center',va='center',color='white' if z[i,j]>35 else '#17334a',fontsize=8)
h=get('M05_holdout')
bars(axs[1,1],['Grouped folds','Hold out HF','Hold out GitHub','Hold out Twitter'],[e.accuracy.iloc[2],*h.accuracy],'D   Character logistic regression  ·  accuracy')
save('topics')
page('Evidence coverage   /   Capabilities and resource use')
ax=axs[0,0];names=['LID models','Spelling keys','Mix indices','Null tests','Classifiers','TV comparison'];arr=np.zeros((6,6));np.fill_diagonal(arr,1)
ax.imshow(arr,cmap='Blues',aspect='auto');ax.set(yticks=range(6),yticklabels=names,title='A   Native task by method family');ax.set_xticks(range(6),['LID','Keys','Mix','Nulls','Topic','Fit'])
bars(axs[0,1],b.system,b.occurrences/72652,'B   Occurrence coverage  ·  normalization')
ax=axs[1,0];ax.barh(a.system,a.seconds,color=blue);ax.set_xscale('log');ax.set_title('C   Time for 451 token predictions (s, log scale)')
ax=axs[1,1];z=get('M05_confusion_charLR').iloc[:,1:].values;ax.imshow(np.log1p(z),cmap='Blues',aspect='auto');ax.set(yticks=range(7),yticklabels=names if False else ['Sports','Education','General','Movies','Multiple','Politics','Tech'],title='D   Character LR  ·  rows are reference topics');ax.set_xticks(range(7),['Sports','Edu','Gen','Film','Multi','Pol','Tech'])
for i,j in np.ndindex(z.shape):ax.text(j,i,str(z[i,j]),ha='center',va='center',color='white' if z[i,j]>80 else '#17334a',fontsize=8)
save('coverage')
