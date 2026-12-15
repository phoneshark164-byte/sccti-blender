"""Place voice takes, make a selectable timed transcript and duck the stereo score."""
from script import lines,voice
from cut import total
import numpy as np, wave,sys,subprocess,os,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
sr=48000;N=total*sr
def read(fn):
 with wave.open(fn,'rb') as w:
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32).reshape(-1,w.getnchannels())/32768,w.getframerate()
def save(fn,x):
 with wave.open(fn,'wb') as w:
  w.setparams((x.shape[1],2,sr,len(x),'NONE','not compressed'))
  w.writeframes((x.clip(-.999,.999)*32767).astype('<i2').tobytes())
def stamp(t):
 t=round(1000*t)
 return f'00:{t//60000:02}:{t//1000%60:02},{t%1000:03}'
v=np.zeros(N,np.float32);duck=np.ones(N,np.float32)
sub=[];paper=['# 同心湖畔 · 解说词\n','普通话合成男声。逐句试听选用 Kokoro v1.1-zh 第 '+str(voice)+' 号音色，保留配乐及环境声分轨。\n']
def push(t,e,s):
 sub.append(f'{len(sub)+1}\n{stamp(t)} --> {stamp(e)}\n{s}\n')
for i,(t,end,text,_) in enumerate(lines):
 y,f=read(f'speech/line{i:02}.wav')
 y=y[:,0];assert f==24000
 d=len(y)/f;assert t+d<=end+.03,(i,d,end-t)
 z=np.interp(np.arange(2*len(y))*.5,np.arange(len(y)),y)
 z*=.114/np.sqrt(np.mean(z*z));z=.818*np.tanh(z/.818)
 edge=np.linspace(0,1,350);z[:350]*=edge;z[-350:]*=edge[::-1]
 a=round(t*sr);b=a+len(z);v[a:b]=z
 i0=a-int(.58*sr);i1=b+int(.66*sr)
 duck[i0:i1]=np.minimum(duck[i0:i1],np.interp(np.arange(i0,i1),[i0,a,b,i1],[1,.44,.44,1]))
 paper.append(f'**{stamp(t)[3:8]}**　{text}\n')
 t0=t-.093;end=min(end,t+d+.42)
 k=[m.end() for m in re.finditer('[，。]',text) if 5<=m.end()<=len(text)-5]
 if len(text)>19 and k:
  mark=min(k,key=lambda j:abs(j-len(text)/2));mid=t+d*mark/len(text)
  push(t0,mid,text[:mark].rstrip('，'));push(mid,end,text[mark:])
 else:push(t0,end,text)
Path('Tongxin_zh.srt').write_text('\n'.join(sub),'utf8')
Path('旁白.md').write_text('\n'.join(paper),'utf8')
score,f=read('Tongxin.wav');assert len(score)==N and f==sr
m=score*(.067/np.sqrt(np.mean(score**2)))*duck[:,None]+v[:,None]
save('Narration.wav',v[:,None]);save('Mandarin.wav',m*.908/np.max(abs(m)))
print(len(sub),'cues',len(m)/sr,'sec')

