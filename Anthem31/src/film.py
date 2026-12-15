"""Conform an all-new render or share clean 4K takes from the preceding version."""
from grade import *
from PIL import Image
import sys,subprocess,io
binary=sys.argv[1]
proof='proof' in sys.argv
name='review/layout.mp4' if proof else 'HuazuoGuangmang_4K.mp4'
def ordered(r,step):
 n=r['start']+step+1
 path=root/'frames'/f'{n:04}.jpg'
 if path.is_file():return path
 if r['source']:return root.parent/'reel'/f"{r['source']+step:04}.jpg"
 return path
def example(r):
 p=ordered(r,r['n']//2)
 if p.is_file():return p
 if not r['original']:
  code=r['id']
  for f in [f'ri/{code}_1.jpg',f'rc/{code}b.jpg',f'rb/{code}-1.jpg']:
   if (root/'review'/f).is_file():return root/'review'/f
 num=r['start']+r['n']//2+1
 for c in cameras:
  if c['num']!=r['num']:continue
  i=c['start']+c['n']//2+1
  for j in ([i-2159,i] if r['original']>45 else [i]):
   for folder in ['trial','impact']:
    p=root/folder/('%04d.jpg'%j)
    if p.is_file():return p
 if r['src']:
  base=cut.ranges[r['src']-1][0]*24+1
  return root.parent/'reel'/('%04d.jpg'%(base+r['padding']+r['n']//2))
 if r['id']=='v46':return root.parent/'reel/4537.jpg'
 return root/'trial'/('%04d.jpg'%num)
def render():
 if not proof:
  assert all(ordered(r,j).is_file() for r in table for j in range(r['n']))
 cmd=[binary,'-hide_banner','-y','-loglevel','warning','-stats','-stats_period','10','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-i','pipe:0','-i','Anthem.wav','-f','ffmetadata','-i','chapters.txt','-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2','-vf',filters,'-c:v','libx264','-preset','ultrafast' if proof else 'fast','-crf','19' if proof else '16','-threads','6' if proof else '14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-force_key_frames',','.join('%0.6f'%(r['start']/24) for r in cameras),'-c:a','aac','-b:a','320k','-ar','48000','-metadata:s:a:0','language=zho','-metadata:s:a:0','handler_name=校歌《化作光芒》','-movflags','+faststart',name]
 proc=subprocess.Popen(cmd,cwd=root,stdin=subprocess.PIPE)
 try:
  for r in table:
   if proof:
    # Shot-order diagnostic only. The deliverable always reads every original frame.
    with Image.open(example(r)) as im:
     buf=io.BytesIO();im.resize((1280,720)).save(buf,format='JPEG',quality=94)
    for j in range(r['n']):proc.stdin.write(buf.getvalue())
   else:
    for j in range(r['n']):
     p=ordered(r,j);b=p.read_bytes();assert b.startswith(b'\xff\xd8') and b.endswith(b'\xff\xd9'),p
     with Image.open(io.BytesIO(b)) as im:assert im.size==(3840,2160),p
     proc.stdin.write(b)
 finally:
  proc.stdin.close()
  ret=proc.wait()
 assert ret==0,ret
 print('Encoded',name,total,len(table),flush=True)
if __name__=='__main__':render()
