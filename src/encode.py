"""Offline assembly. Takes the path to FFmpeg with libass and x264."""
from PIL import Image
import sys,subprocess
from pathlib import Path
from cut import *
import titles
root=Path(__file__).resolve().parents[1]
totalframes=24*total;assert totalframes==4608 and len(seq)==46
assert not any(any(word in title for word in ('七人','四人','寝室','床位','阳台','内廊')) for title,*_ in seq)
chap=';FFMETADATA1\ntitle=同心湖畔 · 四川化工职业技术学院双校区三维漫游\n'
for t,name,d,src in ranges:
 chap+=f'[CHAPTER]\nTIMEBASE=1/1000\nSTART={t*1000}\nEND={(t+d)*1000}\ntitle={name}\n'
(root/'chapters.txt').write_text(chap,'utf8')
test='test' in sys.argv
folder='reel'
frames=48 if test else totalframes
start=3601 if test else 1
for i in range(start,frames+start):
 path=root/folder/f'{i:04d}.jpg'
 with Image.open(path) as im:
  assert im.size==(3840,2160),path
  im.verify()
 with open(path,'rb') as inp:
  inp.seek(-2,2)
  assert inp.read()==b'\xff\xd9',path
name='review/sample.mp4' if test else 'Tongxin_4K.mp4'
video="scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,eq=contrast=1.034:saturation=1.062:gamma=1.024,eq=gamma=1.018:enable='between(n,1128,1223)',eq=gamma=1.29:enable='between(n,2712,2879)',unsharp=5:5:0.24:3:3:0,ass=titles.ass,fade=t=in:st=0:d=0.6,fade=t=out:st=190.7:d=1.3"
cmd=[sys.argv[1],'-hide_banner','-nostdin','-y','-loglevel','warning','-stats','-stats_period','12','-framerate','24','-start_number',str(start),'-i',folder+'/%04d.jpg','-i','Mandarin.wav','-i','Tongxin.wav','-i','Ambience.wav','-i','Tongxin_zh.srt','-f','ffmetadata','-i','chapters.txt','-map','0:v','-map','1:a','-map','2:a','-map','3:a','-map','4:s','-map_metadata','5','-map_chapters','5','-vf',video,'-t',str(frames/24),'-c:v','libx264','-preset','fast','-crf','16','-threads','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-force_key_frames',','.join(str(t) for t,n,d,p in ranges if t<frames/24),'-c:a','aac','-b:a','256k','-c:s','mov_text','-disposition:s:0','0','-metadata:s:s:0','language=zho','-metadata:s:s:0','handler_name=简体中文']
for i,title in enumerate(['普通话解说 · 配乐与环境声','配乐与环境声','纯环境声']):
 cmd += ['-disposition:a:'+str(i),'0' if i else 'default','-metadata:s:a:'+str(i),'language='+('zho' if not i else 'und'),'-metadata:s:a:'+str(i),'handler_name='+title]
subprocess.run(cmd+['-movflags','+faststart',name],cwd=root,check=True)
print('Encoded',frames,root/name,flush=True)

