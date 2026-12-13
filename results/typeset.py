import re
from pathlib import Path
o=Path(__file__).resolve().parent
def tex(s):
 s=s.replace('−','$-$').replace('–','--').replace('’',"'").replace('“',chr(96)*2).replace('”',"''").replace('·',r'$\cdot$')
 s=re.sub(r'([%&_#])',r'\\\1',s)
 s=re.sub(r'\[R(\d+)--R(\d+)\]',lambda x:r'\cite{'+','.join('R%02d'%i for i in range(int(x[1]),int(x[2])+1))+'}',s)
 return re.sub(r'\[(R\d+)(?:, (R\d+))?\]',lambda m:r'\cite{'+','.join(filter(None,m.groups()))+'}',s)
for name,base in [('full_results_analysis','results_discussion'),('conference_results','conference')]:
 full=base!='conference'
 pre=r'''\documentclass[11pt]{article}
\usepackage[a4paper,margin=23mm]{geometry}
''' if full else r'''\documentclass[conference]{IEEEtran}
'''
 s=pre+r'''\usepackage{graphicx,booktabs,url}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{3em}
\title{TelCo-QA: Evidence and Limitations in Telugu--English Dataset Assessment}
\author{TelCo-QA project}
\date{13 December 2026}
\begin{document}
\maketitle
'''
 if full:s+=r'\setcounter{section}{5}'+'\n'
 for x in (o/(name+'.md')).read_text(encoding='utf-8-sig').split('\n\n'):
  if x.startswith(('# ','**','References ')):continue
  if x.startswith('##'):
   s+='\\'+('subsection' if x.startswith('###') else 'section')+'{'+tex(re.sub(r'^#+ [0-9.]+ ','',x))+'}\n'
  elif x.startswith('!'):
   caption,pic=re.match(r'!\[(.*?)\]\((.*?)\.png\)',x).groups()
   s+=r'\begin{figure}[htbp]\centering\includegraphics[width=\linewidth]{'+pic+r'.pdf}\caption{'+tex(caption)+r'.}\label{fig:'+pic.split('/')[-1]+r'}\end{figure}'+'\n'
  elif x.startswith('|'):
   lines=x.strip().splitlines();headers=lines[0].strip('|').split('|')
   if len(headers)==8:
    s+=r'\input{comparison.tex}'+'\n'
   else:
    s+=r'\begin{table}[htbp]\centering\small\caption{'+('Token diagnostics on secondary workbook tags. Abstentions count as misses.' if len(headers)==5 else 'Binary decisions on reviewed candidate pairs.')+r'}\begin{tabular}{l'+(len(headers)-1)*'r'+r'}\toprule'+'\n'
    for i,line in enumerate(lines):
     if i==1:s+=r'\midrule'+'\n';continue
     s+=' & '.join(tex(t.strip().replace('Overall match including abstentions as misses','Overall match')) for t in line.strip('|').split('|'))+r'\\'+'\n'
    s+=r'\bottomrule\end{tabular}\end{table}'+'\n'
  else:s+=tex(x)+'\n\n'
 if not full:s+=r'\input{comparison.tex}'+'\n'
 else:s+=r'See Figures~\ref{fig:overview}, \ref{fig:spelling}, \ref{fig:naturalness} and~\ref{fig:domains} for the diagnostic breakdown.'+'\n'
 s+=r'''\small\bibliographystyle{plain}
\bibliography{references}
\end{document}'''
 (o/(base+'.tex')).write_text(s,encoding='utf8')



