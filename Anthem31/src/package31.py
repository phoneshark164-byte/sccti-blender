"""Validate expected deliverables before packing. Keep previous-version tests and narration out."""
from conform import *
from guide import read_rows,html
import sys,zipfile,re,hashlib,ast
from PIL import Image
early='proof' in sys.argv
paths=set()
def add(s):
 p=root/s
 assert p.is_file() and p.stat().st_size>0,s
 paths.add(s)
for spec in ['assets/*','facades/*.json','facades/*.jpg','review/*.md','stills/*.jpg','pass26/*.jpg','src/*.json','src/*.html','src/making.md','src/post31.ps1','review/opt-*.jpg']:
 for p in root.glob(spec):add(p.relative_to(root).as_posix())
for s in ['Huguo.blend','Jiuguhu.blend','镜头索引.html','复拍说明.md','逐层核对.html','review/Huguo.json','review/Jiuguhu.json','review/shotlist.json','chapters.txt','Anthem.wav','titles.ass','校歌字幕.srt']:add(s)
for f in ('南门下层对照.html','compare42.py','angle42.py','lowroad42.py','section42.py','section42.json','ring42d.json','low42a.json','low42b.json','low42c.json','low42d.json'):
 add('review/'+f)
add('review/align42.py')
for f in ['marked.png','refplane.jpg','vertical42d.jpg','refair.jpg','drone242d.jpg']+[name+v+'.jpg' for v in ['41','42d'] for name in ['front','gate','reverse','east','west','plan','fromlake']]+[name+'42d.jpg' for name in ['drive','under','inside','edge','pocket']]:
 add('review/south42/'+f)
assert json.loads((root/'review/ring42d.json').read_bytes())['clear']
assert json.loads((root/'review/low42d.json').read_bytes())['clear']
assert all(b['inside_gate_m']>3.9 and not b['obstacles'] for b in json.loads((root/'review/section42.json').read_bytes())['bridges'].values())
for f in ('South42_4K.mp4','South42_4K-decode.log'):add('review/'+f)
assert re.findall(r'frame= *([0-9]+)',(root/'review/South42_4K-decode.log').read_text('utf8',errors='ignore'))[-1]=='123'
for f in ('Gym_4K_41.mp4','Gym_4K_41-decode.log'):add('review/'+f)
for f in ('现场对照41.html','compare41.py','sports41.py','match41.py','ring41a.json','ring41e.json','section41e.json','pin41.py','outer41.py','viewertest.cjs'):
 add('review/'+f)
for f in ('aerial40.jpg','aerial41d.jpg','south41d.jpg','islands41d.jpg','reference.png','view.json'):
 add('review/bridge41/'+f)
for f in ('runners41d.jpg','gym41d.jpg','gymdoor41d.jpg','tennis41d.jpg','arc41c.jpg'):
 add('review/roads/'+f)
for s in cameras:
 for k in (0,s['n']//2,s['n']-1):add('review/camera41/%04d.jpg'%(1+s['start']+k))
assert json.loads((root/'review/ring41e.json').read_bytes())['clear']
assert all(b['inside_gate_m']>3.9 and not b['obstacles'] for b in json.loads((root/'review/section41e.json').read_bytes())['bridges'].values())
assert (root/'review/现场对照41.html').read_text('utf8').count('<div class="row"')==125
for spec in ('review/roads/*39.jpg','review/roads/*40c.jpg'):
 for p in root.glob(spec):add(p.relative_to(root).as_posix())
for f in ('道路与围网对照.html','angles40.py','ring_check40.py','ring40a.json','ring40b.json','ring40c.json','compare40.py','section40.json','section40.py','compare40.jpg'):add('review/'+f)
assert json.loads((root/'review/ring40c.json').read_bytes())['clear']
assert all(b['inside_gate_m']>3.9 and not b['obstacles'] for b in json.loads((root/'review/section40.json').read_bytes())['bridges'].values())
for i in ('38','39'):
 for side in ('bridge','wings','south'):add('review/datum-'+side+i+'.jpg')
for f in ['同心桥对照.html','section39.json','section39.py','comparison39.py']:add('review/'+f)
for s in ['review/Tongxin_motion.mp4','review/lake_motion.json','review/glyph_after.json','review/glyph_before.json','review/glyph_check.py','review/lake-views.json']:add(s)
for f in ['review/sphere/poses.json','review/Boya_Tongxin_4K_v39.mp4']:add(f)
if not early:
 add('模型全景.html')
 sphere=(root/'模型全景.html').read_text('utf8')
 assert '__IMAGES__' not in sphere and '__LINKS__' not in sphere and '__POSES__' not in sphere and len(json.loads((root/'review/sphere/poses.json').read_bytes()))==19
 for key,*_ in json.loads((root/'review/sphere/poses.json').read_bytes()):
  assert '"'+key+'": "/9j/' in sphere
assert all(x['blocked']==x['clip']==x['miss']==0 for x in json.loads((root/'review/glyph_after.json').read_bytes())['summary'])
mods='build architecture industry streets siteplan lowroad42 wine garden refine kit layout terraces plaza40 gym41 track_fence panorama spheres lens impact optic academic residences verified_wings inside_hall inside_hg inside_jg west rooms landmarks tongxin tongxin_water lake_test audit plates guide list31 track31 conform longmix grade captions cut book film production sound check31 package31'.split()
for name in mods:
 add('src/'+name+'.py')
 tree=ast.parse((root/'src'/(name+'.py')).read_text('utf8'))
 for node in ast.walk(tree):
  links=[node.module] if isinstance(node,ast.ImportFrom) else ([alias.name for alias in node.names] if isinstance(node,ast.Import) else [])
  for link in links:
   if link and (root/'src'/(link+'.py')).exists():assert link in mods,(name,link)
for v in paths.copy():
 if v.endswith('.md'):
  p=root/v
  for s in re.findall(r'\]\(([^)]*)\)',p.read_text('utf8')):
   if s.startswith(('https://','http://','#')):continue
   target=(p.parent/s.split('#')[0]).resolve().relative_to(root).as_posix()
   assert target in paths or (target=='模型全景.html' and early) or target=='HuazuoGuangmang_4K.mp4' or v=='src/making.md',(v,target)
rows=read_rows()
assert len(rows)==65 and sum(map(lambda row:len(row['levels']),rows))==253
assert html(rows)==(root/'逐层核对.html').read_text('utf8')
for r in rows:
 assert 'facades/'+r['img'] in paths
 for _,s in r['refs']:
  if not s.startswith('https://'):assert s in paths,s
for f,n,fc in [('Huguo',physicalsplit,hg),('Jiuguhu',len(cameras)-physicalsplit,total-hg)]:
 rec=json.loads((root/'review'/(f+'.json')).read_bytes());assert len(rec['镜头'])==n and rec['总帧数']==fc
assert len(table)==121 and all(not any(s in r['title'] for s in ['寝室','床位','七人间','四人间','阳台','内廊','寝具']) for r in table)
assert len({r['id'] for r in table})==121
assert (root/'chapters.txt').read_text('utf8').count('[CHAPTER]')==len(table)
assert '__SHOTS__' not in (root/'镜头索引.html').read_text('utf8')
assert (root/'复拍说明.md').read_text('utf8').count('](镜头索引.html#')==121
assert len((root/'review/shotlist.json').read_bytes())>5000
print('PASS',len(paths),'assets and source files, 121 chapters with 125 shots, 65 elevations, 2 Blender scenes',flush=True)
if early:
 if 'editable' in sys.argv:
  if (root/'模型全景.html').is_file():add('模型全景.html')
  out=root/'SCCTI_Blender_42.zip'
  with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
   hashes=[]
   for f in sorted(paths):
    p=root/f
    with p.open('rb') as io:hashes.append(hashlib.file_digest(io,'sha256').hexdigest()+'  '+f)
    z.write(p,'Anthem31/'+f,compress_type=zipfile.ZIP_STORED if p.suffix.lower() in ('.jpg','.blend','.mp4','.png') else zipfile.ZIP_DEFLATED)
   z.writestr('Anthem31/SHA256.txt','\n'.join(hashes)+'\n')
   z.writestr('Anthem31/工程版说明.txt','工程版含两个独立 Blender 文件、源代码、校歌音轨及歌词、逐层与逐镜核对资料。4K 正片及成片缩略图另包交付。请先打开 review/南门下层对照.html。')
  with zipfile.ZipFile(out) as z:assert z.testzip() is None
  print('Verified edit archive',out.stat().st_size)
 sys.exit(0)
for i in pairs36:
 for suffix in ['L','W']:add(f'check/{i:02d}{suffix}.jpg')
for i in range(1,len(table)+1):add(f'check/{i:02d}.jpg')
for i in (8,9,10,27,28,51,75):
 add(f'stills31/{i:02d}.jpg')
 with Image.open(root/'stills31'/f'{i:02d}.jpg') as im:assert im.size==(3840,2160)
for s in ['HuazuoGuangmang_4K.mp4','review/final-check.json','review/final-decode.log']:add(s)
result=json.loads((root/'review/final-check.json').read_bytes())
assert result['frames']==7353 and result['rap']==23 and result['lyrics']==46 and min(result['rapAudioSourceComparison'])>.97 and result['format']=='3840x2160' and min(result['audioSourceComparison'])>.97
out=root/'SCCTI_Anthem_4K.zip'
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 hashes=[]
 for f in sorted(paths):
  p=root/f
  with p.open('rb') as io:hashes.append(hashlib.file_digest(io,'sha256').hexdigest()+'  '+f)
  z.write(p,'Anthem31/'+f,compress_type=zipfile.ZIP_STORED if p.suffix in ('.jpg','.blend','.mp4','.png') else zipfile.ZIP_DEFLATED)
 z.writestr('Anthem31/SHA256.txt','\n'.join(hashes)+'\n')
with zipfile.ZipFile(out) as z:
 bad=z.testzip()
 assert not bad,bad
print('Verified ZIP',len(paths),out.stat().st_size,flush=True)
