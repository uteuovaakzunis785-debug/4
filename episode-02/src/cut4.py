import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C=dict(a=dict(a1=(.06,2.56),a2=(2.98,4.0),a3=(4.42,5.82),a4=(6.17,7.0),a5=(8.41,12.03),a6=(12.03,13.05)),
g=dict(g1=(.03,1.44),g2=(1.46,2.78),g3=(2.99,5.35),g4=(5.67,7.5)),
d=dict(d1=(.02,2.66),d2=(2.87,4.72),d3=(4.95,6.44),d4=(6.81,8.84),d5=(9.12,11.12)),
n=dict(n1=(.03,2.4),n2=(2.79,5.95),n3=(6.35,7.9),n4=(8.25,9.88),n5=(10.19,12.6)),
s=dict(s1=(.05,1.08),s2=(1.62,3.62),s3=(4.1,6.05),s4=(6.47,9.03)),
m=dict(m1=(.09,1.06),m2=(1.38,2.18),m3=(2.5,3.72),m4=(4.02,4.7)))
for w,L in C.items():
    sr,x=wavfile.read(f'rec4/{w}.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),round(abs(y).max(),2),'edges',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3),end=' | ');wavfile.write(f'vo4/{k}_rec.wav',sr,(y*32767).astype(np.int16))
