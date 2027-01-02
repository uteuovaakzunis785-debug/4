# the actor's own lullaby: first as sung, then the same notes backwards while she turns her head
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
SR=44100;L=11.76;x=wavfile.read('rec5/h.wav')[1]/32768.;x=sosfiltfilt(butter(2,75,'high',fs=SR,output='sos'),x)
a,b=int(.52*SR),int(7.86*SR);f=x[a:b].copy()
r=np.sqrt(np.convolve(f**2,np.ones(17640)/17640,'same'));f*=np.clip(np.percentile(r,75)/np.maximum(r,1e-3),1,1.9)   # lift the quiet start and end a little
n=int(.03*SR);f[:n]*=np.linspace(0,1,n);X=int(.12*SR);R=f[::-1];y=np.zeros(int(L*SR));y[:len(f)]=f;s=len(f)-X;w=np.linspace(0,1,X)
y[s:s+X]=y[s:s+X]*np.sqrt(1-w)+R[:X]*np.sqrt(w);m=len(y)-s-X;y[s+X:]=R[X:X+m];k=int(.5*SR);y[-k:]*=np.linspace(1,0,k)
y=np.tanh(y/np.percentile(abs(y),99.8)*.85);y/=abs(y).max();wavfile.write('vo4/lull.wav',SR,(y*28000).astype(np.int16));print('turnaround at',round(s/SR,2),'len',len(y)/SR)
