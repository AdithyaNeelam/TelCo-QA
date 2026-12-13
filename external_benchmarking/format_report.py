import re
from pathlib import Path
p=Path(__file__).parent
doc=r'''\documentclass[conference]{IEEEtran}
\usepackage{graphicx,booktabs,url}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\begin{document}
\title{External Benchmarks for Telugu--English Dataset Assessment}
\author{TelCo-QA project}
\maketitle
'''
def esc(s):
 return re.sub(r'\[([\w,]+)\]',r'\\cite{\1}',s.replace('%',r'\%').replace('–','--'))
idx=0
for x in (p/'report.md').read_text(encoding='utf8').strip().split('\n\n'):
 if x.startswith('# '):continue
 if x.startswith('## '):doc+=r'\section{'+x.split('. ',1)[1]+'}\n'
 elif x.startswith('|'):
  a=x.splitlines();caption=['Language matches on 451 tagged tokens.','Spelling links on 545 binary decisions.','Per-record index means on defined rows.','Grouped topic agreement and uniform overlap.'][idx];idx+=1
  doc+=r'\begin{table}[htbp]\centering\caption{'+caption+r'}\small\setlength{\tabcolsep}{4pt}\begin{tabular}{l'+'r'*(a[0].count('|')-2)+r'}\toprule'+'\n'
  for i,t in enumerate(a):
   doc+=(r'\midrule' if i==1 else ' & '.join(esc(z.strip()) for z in t.strip('|').split('|'))+r'\\')+'\n'
  doc+=r'\bottomrule\end{tabular}\end{table}'+'\n'
 else:doc+=esc(x)+'\n\n'
for key,caption in [('decisions','Language and spelling decisions on the shared subsets.'),('mixing','Descriptive indices and missingness controls.'),('topics','Topic agreement and the effect of holding out sources.'),('coverage','Coverage, token timing and topic errors. Color intensity in the confusion matrix uses a logarithmic scale.')]:
 doc+=r'\begin{figure*}[p]\centering\includegraphics[width=.83\textwidth]{figures/'+key+r'.pdf}\caption{'+caption+r'}\end{figure*}'+'\n'
doc+=r'''\bibliographystyle{plain}
\bibliography{references}
\end{document}'''
(p/'report.tex').write_text(doc,encoding='utf8')

