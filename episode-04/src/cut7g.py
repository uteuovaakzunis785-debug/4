import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'g2':{'g1':(.04,2.14),'g2':(2.45,5.14),'g3':(5.53,8.47)}}
for w,L in C.items():
    sr,x=wavfile.read(f'rec7/{w}.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),round(abs(y).max(),2),'edges',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3),end=' | ');wavfile.write(f'vo6/{k}_rec.wav',sr,(y*32767).astype(np.int16))
