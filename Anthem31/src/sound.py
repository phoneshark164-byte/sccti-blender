import numpy as np, wave
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with wave.open(str(root/'Anthem.wav')) as a:
 sr=a.getframerate()
 length=a.getnframes()/sr
 signal=np.frombuffer(a.readframes(a.getnframes()),dtype='<i2').reshape(-1,2).mean(axis=1).reshape(-1,3).mean(axis=1)/32768
t=np.arange(0,len(signal)-1024,80)
frames=np.lib.stride_tricks.sliding_window_view(signal,1024)[::80][:len(t)]
rms=np.sqrt((frames*frames).mean(axis=1))
fl=[]
for start in range(0,len(frames),2000):
 spectrum=np.abs(np.fft.rfft(frames[start:start+2000]*np.hanning(1024),axis=1))
 fl.append(np.log(1+3*spectrum))
S=np.vstack(fl)
D=np.maximum(0,S[2:]-S[:-2])
flux=np.c_[D[:,:10].mean(axis=1),D[:,10:84].mean(axis=1),D[:,84:335].mean(axis=1)]
flux=np.maximum(0,flux-np.array([np.convolve(v,np.ones(55)/55,'same') for v in flux.T]).T)
flux/=np.maximum(.01,np.percentile(flux,98,axis=0))
onsets=flux@np.array([.26,.24,.5])
def peaks(a,minimum=45,maximum=180):
 ac=np.fft.irfft(abs(np.fft.rfft(a,2*len(a)))**2)
 aa=ac[minimum:maximum];arg=np.where((aa[1:-1]>aa[:-2])&(aa[1:-1]>aa[2:]))[0]+minimum+1
 return [(i,round(12000/i,2),round(float(ac[i]/ac[0]),3)) for i in sorted(arg,key=lambda j:-ac[j])[:4]]
if __name__=='__main__':
 print(length, t[np.flatnonzero(rms>.005)[[0,-1]]]/16000, peaks(onsets,45,310))
 for i in range(0,int(length),15):
  a=onsets[i*200:(i+15)*200];print(i,peaks(a,50,260)[:3],np.round(20*np.log10(np.maximum(.00001,np.array([rms[k:k+200].mean() for k in range(i*200,min(len(rms),(i+15)*200),200)])))).astype(int))
 np.savez(root/'review/flux.npz',flux=flux,onsets=onsets,rms=rms,length=length)
