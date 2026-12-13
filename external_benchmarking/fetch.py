"""Run from a clean repository checkout with an empty sibling asset directory."""
from pathlib import Path
import urllib.request as u,hashlib,json,zipfile,shutil
h=json.loads((Path(__file__).parent/'logs/environment.json').read_text())
for name in ['lid.176.ftz','ftn.bin','ftr.bin']:
 f=Path('..')/name
 if not f.exists():
  if name.endswith('ftz'):u.urlretrieve('https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.ftz',f)
  else:
   z=f.with_suffix('.zip')
   u.urlretrieve('https://github.com/AI4Bharat/IndicLID/releases/download/v1.0/indiclid-'+f.stem+'.zip',z)
   with zipfile.ZipFile(z) as arc,arc.open(max(arc.infolist(),key=lambda x:x.file_size)) as s,f.open('xb') as t:shutil.copyfileobj(s,t)
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h[name]
