"""Generate speech on CPU using sherpa-onnx 2.0.4 and Kokoro v1.1-zh in the project root."""
from pathlib import Path
import numpy as np,sys,wave,os
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tts_local'))
os.chdir(root)
import sherpa_onnx as so
a='kokoro-multi-lang-v1_1/'
cfg=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(
 model=a+'model.onnx',voices=a+'voices.bin',tokens=a+'tokens.txt',data_dir=a+'espeak-ng-data',
 lexicon=a+'lexicon-us-en.txt,'+a+'lexicon-zh.txt'),num_threads=4))
assert cfg.validate()
tts=so.OfflineTts(cfg)
folder=root/'speech';folder.mkdir(exist_ok=True)
phone={l[0]:''.join(l[1:]) for l in (line.split() for line in Path(a+'lexicon-zh.txt').read_text('utf8').splitlines()) if l}
def syllables(text):
 result=''
 text=text.replace('量取','良取').replace('调和','条和').replace('基地','基弟').replace('落地','落弟').replace('重新','虫新').replace('哪儿','哪尔').replace('分子市','分紫市').replace('沿着','沿着').replace('衣服','衣服')
 for i,e in enumerate(text):
  if e=='一' and i+1<len(text) and text[i+1] in phone:
   result+=phone[e][:-1]+('2' if phone[text[i+1]].endswith('4') else '4')
   continue
  if e in '。！？ ，、；': result+=e.translate(str.maketrans('。！？ ，、；','.!? ,,;'))
  else:result+=phone[e]
 return result
def gen(n,text,sid,rate=1):
 conf=so.GenerationConfig();conf.sid=sid;conf.speed=rate
 conf.phoneme_codepoints=[[ord(k) for k in syllables(text+'  。')]]
 obj=tts.generate(text=text,config=conf)
 s=np.array(obj.samples)
 assert len(s)>1000 and np.max(abs(s))>.005
 start,end=np.where(np.abs(s)>.012)[0][[0,-1]]
 s=s[max(0,start-2000):end+3600]
 s=s*(.8/np.max(abs(s)))
 with wave.open(str(folder/(n+'.wav')),'wb') as w:
  w.setparams((1,2,obj.sample_rate,len(s),'NONE','not compressed'));w.writeframes((s*32767).astype('<i2').tobytes())
 print(n,round(len(s)/obj.sample_rate,2),text,flush=True)
if 'audition' in sys.argv:
 for i in list(map(int,sys.argv[2:])) or [3,8,16,25,41,58,63,72,86,95]:
  gen('alt'+str(i),'这里是 四川 化工 职业技术学院。',i,.91)
else:
 from script import lines,voice
 for n,(t,end,phrase,spoken) in enumerate(lines):
  if len(sys.argv)>1 and str(n) not in sys.argv[1:]:continue
  gen(f'line{n:02}',(spoken or phrase).replace('四川化工职业技术学院','四川 化工 职业技术学院').replace('化工工程实训','化工 工程实训').replace('这里是四川','这里是 四川'),voice,.903 if n not in [6,18] else .97)

