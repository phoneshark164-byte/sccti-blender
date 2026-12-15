"""Original stereo cue for the 192 second edit. No location recordings or sampled music."""
from pathlib import Path
import numpy as np,wave
root=Path(__file__).resolve().parents[1]
sr=48000;N=sr*192
R=np.random.default_rng(4188)
def mixbuf():return np.zeros((N,2),np.float32)
air=mixbuf();score=mixbuf()
def grid(d):return np.arange(int(d*sr))/sr
def add(dest,t,v,pan,db):
 i=int(t*sr);s=min(len(v),N-i)
 if s<=0:return
 dest[i:i+s]+=v[:s,None]*np.sqrt([1-pan,1+pan])*10**(db/20)
def noise(d,lo,hi):
 n=int(sr*d);f=np.fft.rfftfreq(n,1/sr)
 c=R.normal(size=len(f))+1j*R.normal(size=len(f))
 c*=np.minimum(1,f/max(lo,1))**2/(1+(f/hi)**2)**1.6
 v=np.fft.irfft(c,n=n)
 return v/v.std()
def fade(t,j=.6):
 return np.minimum(1,np.minimum(t,t[-1]-t)/j).clip(0,1)**1.2
for pan in (-.88,.88):
 t=grid(192);g=np.interp(t,np.linspace(0,192,136),R.uniform(.24,1,136))
 for low,high,db in [(60,215,-39),(270,970,-47),(2500,4000,-53)]:
  add(air,0,noise(192,low,high)*g*fade(t,1.3),pan,db)
 for a,d,h,gain in [(0,12.5,330,-40),(15.7,15.8,2320,-47),(78.6,15.4,860,-43),(120.2,5.8,5700,-45),(137,4.2,2320,-47),(141,18.6,380,-48),(177,14.9,380,-48)]:
  t=grid(d);v=noise(d,h*.69,h);v*=fade(t,.96)*(.8+.17*np.sin(2*t+4*pan)+.098*np.sin(11*t));add(air,a,v,pan,gain)
for j in range(120):
 d=R.uniform(.045,.19);t=grid(d);f=R.uniform(380,1800)
 add(air,R.uniform(16,30.9),np.sin(2*np.pi*f*t*(1+t*.42/d))*np.exp(-t*4/d)*fade(t,.004),R.uniform(-1,1),-50)
for a in [1.8,2.33,6.21,8.5,8.84,14.72,16.56,18.91,19.23,28.34,30.31,45.32,61.06,62.03,72.34,73.32,95.31,102.02,102.37,106.93,107.19,115.13,121.35,121.86,128,128.41,143.32,144.25,149.3,155,155.6,170,178.2,182,182.56,186.1,186.49]:
 d=R.uniform(.13,.33);t=grid(d);pitch=R.uniform(1675,3000)
 f=pitch*(1+.14*np.sin(t/d*4.48)+.037*np.sin(t*103)+.14*t/d)
 w=np.cumsum(f)*2*np.pi/sr
 v=(np.sin(w)+.16*np.sin(2*w))*np.sin(np.pi*t/d)**2
 p=R.uniform(-.85,.85);db=R.uniform(-48,-40)
 add(air,a,v,p,db);add(air,a+.18,v,-p,db-14)
for f in (49.9,100.4,148.7,309):
 t=grid(14);add(air,79.8,fade(t,.91)*np.sin(t*f*2*np.pi+.26*np.cos(t*7)),R.uniform(-.5,.5),-47)
# Sparse 80 bpm piano theme. A shared E leads the cut between campuses.
chords=[(38,45,54,64),(33,45,52,61),(35,42,50,57),(31,43,54,59),(38,45,52,61),(33,40,49,59),(35,42,50,57),(31,38,47,54),(40,47,55,62),(33,45,52,59),(35,42,54,62),(31,43,50,57),(38,45,54,61),(33,40,49,59),(31,38,47,54),(35,42,50,57),(40,47,55,62),(33,45,52,59),(38,45,52,61),(38,45,54,62)]
def tone(a,midi,d,gain,pad=False):
 t=grid(d);f=440*2**((midi-69)/12);phase=2*np.pi*f*t
 if pad:
  v=(np.sin(phase*.9987+.8)+np.sin(phase*1.0016)+.21*np.sin(phase*2.001))*.39*np.sin(t*np.pi/d)**1.65
 else:
  v=np.zeros(len(t))
  for k,amp in enumerate([1,.35,.168,.071,.028,.014],1):
   v+=amp*np.sin(phase*k*(1+.000105*k*k)+R.random()*.32)*np.exp(-t*(.79+.29*k+.002*f))
  v*=fade(t,.009)
  v+=R.normal(0,.002,len(t))*np.exp(-t*55)
 p=(midi-56)/65+R.uniform(-.17,.17)
 add(score,a,v,p,gain)
 for delay,atten in [(.038,18),(.091,22),(.184,25),(.375,21),(.75,25)]:
  add(score,a+delay,v,-p,gain-atten)
# Bridge, lecture rooms, training halls, student life, sports and the second campus
arr=[0,1,2,3,4,5,6,7, 8,9,10,11,12,13,14,15, 8,9,4,6,3,0,14,9, 2,3,0,1,10,11,16,9, 4,1,6,7,2,11,0,5, 8,9,0,11,12,1,2,3, 4,17,12,14,8,9,10,11, 2,3,0,5,16,17,18,19]
for i,idx in enumerate(arr):
 ch=chords[idx]
 if 8<=i<59:
  tone(3*i,ch[2]+12,5.99,-39,True)
 if 22<=i<32 or 40<=i<49 or 55<=i<62:
  for k in range(8):
   tone(i*3+k*.375,ch[(k+1)%3]+12,1.84,-39.1-2*(k%2))
 if i in [5,12,26,31,42,49,56,61]:
  t=grid(2.76)
  add(score,3*i+.07,noise(2.76,900,5400)*np.sin(np.pi*t/2.76)**3,.08,-43)

 for j,m in enumerate(ch):
  tone(3*i+.04,m,5.66,-31.5 if j<2 else -35,True)
  if j==0 or (i%3!=1 and j>1):tone(3*i+.046+(0,.43,.75,1.5)[j],m,4.75,-27.5 if j==0 else -30.5)
melody=[[69,66],[64],[62,66,69],[71],[69,66],[64],[62,61],[59],[64,67,71],[69],[66,62],[59,62],[64,66,69],[73,71],[69],[66,62],[64,67,71],[69,64],[66,64],[62]]
for i,idx in enumerate(arr):
 n=melody[idx]
 if 13<i<25 or 49<i<55:n=[n[-1]-12]
 elif 31<i<40:n=list(reversed(n))
 elif 40<=i<49:n=n+[chords[idx][-1]]

 for j,m in enumerate(n):tone(3*i+(.38 if i!=63 else 0)+j*.75,m,4.28,-26.2+.9*R.random()-j*.7)
for pan in [-1,1]:
 t=grid(2.5);imp=R.normal(0,1,len(t))*np.exp(-t*2.56)*np.minimum(t/.085,1);imp/=np.linalg.norm(imp)
 v=np.fft.irfft(np.fft.rfft(score.mean(axis=1),n=9437184)*np.fft.rfft(imp,n=9437184),n=9437184)[:N]
 add(score,0,v,pan,-15.6)
def save(name,x):
 with wave.open(str(root/name),'wb') as w:
  w.setparams((2,2,sr,N,'NONE','not compressed'))
  w.writeframes((np.clip(x,-.98,.98)*32767).astype('<i2').tobytes())
t=grid(192)
v=(air+score)*np.minimum(1,np.minimum(t/.46,(192-t)/2.65))[:,None];v*=.82/np.max(abs(v))
save('Tongxin.wav',v);save('Ambience.wav',air*.58/np.max(abs(air)))

