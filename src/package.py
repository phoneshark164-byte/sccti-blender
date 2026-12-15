"""Verify the local shot book and create a clean, portable delivery ZIP."""
import json,hashlib,zipfile,re,sys
from pathlib import Path
from urllib.parse import unquote
from PIL import Image
import numpy as np
sys.dont_write_bytecode=True
from guide import read_rows,html,manifest
root=Path(__file__).resolve().parents[1]
paths=set()
def collect(pattern):
 for p in root.glob(pattern):
  if p.is_file():paths.add(p.relative_to(root).as_posix())
for p in ('*.blend','Tongxin.wav','Ambience.wav','Narration.wav','Mandarin.wav','复拍与依据.md','迭代记录.html','src/*.py','src/*.html','src/*.ps1','src/interior.json','assets/*','review/*.md','speech/line*.wav','review/*.json','facades/*.jpg','facades/*.json','逐层核对.html','stills/*.jpg','*.srt','*.ass','旁白.md'):
 collect(p)
doc=(root/'迭代记录.html').read_text('utf8')
for f in re.findall(r'(?:href|src)="([^"]+)"',doc)+re.findall('"([^"]+?\\.(?:jpg|png))"',doc.split('const pairs=')[-1].split(';')[0]):
 if f.startswith(('#','https','Tongxin_4K')):continue
 if f.endswith(('.jpg','.png')):collect(f)
 assert f in paths,f
page=(root/'逐层核对.html').read_text('utf8')
plates=read_rows()
assert page==html(plates),'逐层核对.html 与现有立面或来源不一致，请重新运行 guide.py'
expected=[s for campus in 'HJ' for s in manifest(campus)]
assert len(plates)==len(expected) and len({r['img'] for r in plates})==len(plates)
allowed={'facades/'+r['img'] for r in expected}|{'facades/H.json','facades/J.json'}
paths={f for f in paths if not f.startswith('facades/') or f in allowed}
assert allowed<=paths,sorted(allowed-paths)
for r in plates:
 assert len(r['levels'])==len(r['labels'])==len(r['heights']) and len(r['refs'])>=2
 assert len(r['search'])==len(r['heights'])+1
 for links in r['search']:
  assert len(links)==3 and all(url.startswith('https://') and '四川化工职业技术学院' in unquote(url) for _,url in links)
 assert 'facades/'+r['img'] in paths
 with Image.open(root/'facades'/r['img']) as im:
  assert im.size==(1280,544)
  im.load()
  assert np.asarray(im.convert('L')).std()>1,('立面图疑似空白',r['img'])
 for t,url in r['refs']:
  assert url.startswith('https://') or url in paths,(r['img'],url)
 z=r['base']
 for dh in r['heights']:
  z+=dh
  assert abs((z-r['center'])/r['scale'])<.2125,(r['img'],z)
print('VALIDATED',len(plates),'elevations',sum(len(r['heights']) for r in plates),'height bands',flush=True)
stills=[f for f in paths if f.startswith('stills/')]
assert len(stills)==70,len(stills)
assert {f'stills/{name}.jpg' for name in json.loads((root/'src/interior.json').read_text('utf8'))}<=set(stills)
for p in stills:
 with Image.open(root/p) as im:
  assert im.size==(3840,2160)
  im.draft("RGB",(480,270));im.load()
  assert 5<np.mean(im)<249,p
print('VALIDATED',len(stills),'hi-res stills and all journal links',flush=True)
if 'check' in sys.argv:quit()
for f in ('Tongxin_4K.mp4','chapters.txt','review/decode.log'):
 assert (root/f).stat().st_size>0
 paths.add(f)
assert (root/'chapters.txt').read_text('utf8').count('[CHAPTER]')==46
thumbs=[];delta=[];last=None
for i in range(1,4609):
 with Image.open(root/'reel'/f'{i:04d}.jpg') as im:
  assert im.size==(3840,2160)
  im.draft('RGB',(480,270))
  t=np.array(im.resize((160,90)),dtype=np.float32)
  assert 5<t.mean()<249 and t.std()>4,i
  if last is not None: delta.append(float(abs(last-t).mean()))
  last=t
print('SAMPLED',len(delta)+1,'frames. Lowest and highest mean absolute differences',min(delta),max(delta),flush=True)
res={'帧数':4608,'尺寸':[3840,2160],'相同缩略帧':[i+2 for i,v in enumerate(delta) if v==0],'差值最大的45处转场':sorted(int(i)+2 for i in np.argsort(delta)[-45:]),'静帧':sorted(stills)}
(root/'review/frames-check.json').write_text(json.dumps(res,indent=2,ensure_ascii=False),'utf8')
paths.add('review/frames-check.json')
print(res,flush=True)
out=root/'SCCTI_4K.zip'
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 hashes=[]
 for f in sorted(paths):
  p=root/f
  with p.open('rb') as stream:hashes.append(hashlib.file_digest(stream,'sha256').hexdigest()+'  '+f)
  z.write(p,'SCCTI/'+f,compress_type=zipfile.ZIP_STORED if p.suffix in ('.jpg','.blend','.mp4','.png') else zipfile.ZIP_DEFLATED)
 z.writestr('SCCTI/SHA256.txt','\n'.join(hashes)+'\n')
with zipfile.ZipFile(out) as z:
 bad=z.testzip()
 assert not bad,bad
print('Verified ZIP',len(paths),out.stat().st_size,flush=True)
