"""Full decode, chapter and audio verification. Build the offline chapter thumbnails."""
import sys,subprocess,re,json,wave
from conform import *
import numpy as np
from PIL import Image
ff=sys.argv[1];preview='proof' in sys.argv
mp4='review/layout.mp4' if preview else 'HuazuoGuangmang_4K.mp4'
prefix='layout' if preview else 'final'
def run(*args,**kwargs):
 return subprocess.run([ff,'-nostdin','-y','-hide_banner','-xerror','-i',mp4,*args],check=True,cwd=root,**kwargs)
with open(root/f'review/{prefix}-decode.log','wb') as out:
 run('-map','0:v:0','-map','0:a:0','-f','null','NUL',stderr=out)
content=(root/f'review/{prefix}-decode.log').read_text('utf8',errors='ignore')
source=content.split('Stream mapping:')[0]
assert len(re.findall('Audio: aac',source))==1 and 'Subtitle:' not in source
assert ('1280x720' if preview else '3840x2160') in source and '24 fps' in source
assert re.findall('frame= *([0-9]+)',content)[-1]==str(total)
ranges=re.findall(r'Chapter #0:\d+: start ([\d.]+), end ([\d.]+)',source)
assert len(ranges)==len(table)
for r,(a,b) in zip(table,ranges):
 assert abs(float(a)-r['start']/24)<.001 and abs(float(b)-(r['start']+r['n'])/24)<.001
with wave.open(str(root/'Anthem.wav')) as a:
 x=np.frombuffer(a.readframes(a.getnframes()),'<i2').astype(np.float32)
y=np.frombuffer(run('-loglevel','error','-map','0:a:0','-ac','2','-ar','48000','-f','s16le','-',stdout=subprocess.PIPE).stdout,'<i2').astype(np.float32)
assert abs(len(y)-len(x))<4800
n=min(len(x),len(y));x=x[:n].reshape(-1,2);y=y[:n].reshape(-1,2)
def corr(x,y):
 return float(np.sum(x*y)/np.sqrt(np.sum(x*x)*np.sum(y*y)))
coefs=[corr(u,v) for u,v in zip(np.array_split(x,18),np.array_split(y,18))]
assert min(coefs)>.97,coefs
out='layoutproof' if preview else 'check'
(root/out).mkdir(exist_ok=True)
pick='+'.join('eq(n\\,%s)'%(r['start']+r['n']//2) for r in table)
# Bound the parser depth for long films with more than one hundred chapters.
terms=pick.split('+')
pick='+'.join('('+'+'.join(terms[i:i+16])+')' for i in range(0,len(terms),16))
run('-loglevel','error','-vf',f'select={pick},scale=960:540','-fps_mode','passthrough','-q:v','2',out+'/%02d.jpg')
for r in table:
 with Image.open(root/out/('%02d.jpg'%r['num'])) as im:
  assert im.size==(960,540) and np.asarray(im).std()>6,r
if not preview:
 for r in cameras:
  if r['num'] in pairs36:
   f=(r['start']+r['n']//2)/24
   subprocess.run([ff,'-loglevel','error','-nostdin','-y','-ss',str(f),'-i',mp4,'-frames:v','1','-vf','scale=1280:720','-q:v','2',f"check/{r['num']:02d}{r['id'][-1]}.jpg"],cwd=root,check=True)
 # Save large frames for close review of the two reworked rooms
 (root/'stills31').mkdir(exist_ok=True)
 for i in (8,9,10,27,28,51,75):
  r=table[i-1];f=(r['start']+r['n']//2)/24
  subprocess.run([ff,'-loglevel','error','-nostdin','-y','-ss',str(f),'-i',mp4,'-frames:v','1','-q:v','1',f'stills31/{i:02}.jpg'],cwd=root,check=True)
from captions import rap
rapid=[corr(x[round(a*48000):round(b*48000)],y[round(a*48000):round(b*48000)]) for a,b in [(133.6,154.8),(154.8,176.1),(176.1,197.3)]]
assert min(rapid)>.97
srt=(root/'校歌字幕.srt').read_text('utf-8-sig')
ass=(root/'titles.ass').read_text('utf8')
assert srt.count('-->')==46 and len(rap)==23
assert ass.count(',Verse,,')==46 and ass.count(',Lyric,,')==23
assert all(v not in srt+ass for v in ('专科学校','泸州工业','化学工业学校','1953.1','History,',',Place,,'))
assert all(p in ass and q in ass and p+'\n'+q in srt for _,_,p,q in rap)
result={'rapAudioSourceComparison':rapid,'lyrics':46,'rap':23,'shots':len(cameras),'frames':total,'rate':24,'duration':total/24,'chapters':len(ranges),'fps':'24p','format':('1280x720' if preview else '3840x2160'),'audio':'AAC 48kHz stereo / 1','audioSourceComparison':coefs,'sourceSamples':len(x),'checked':mp4}
(root/f'review/{prefix}-check.json').write_text(json.dumps(result,indent=1),'utf8')
print('PASS',mp4,total,'frames',len(ranges),'chapters, minimum source audio correlation',min(coefs),flush=True)
