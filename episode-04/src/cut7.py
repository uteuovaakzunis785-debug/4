import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'a': {'a1': (0, 2.17), 'a2': (2.48, 6.88), 'a3': (8.87, 12.59), 'a4': (12.89, 17.46), 'a5': (17.71, 20.83)}, 'g': {'t1': (0.13, 2.96), 't2': (3.31, 6.46), 't3': (6.9, 9.55), 't4': (10.0, 12.34), 't5': (13.12, 17.38), 't6': (17.51, 22.47), 't7': (22.87, 27.99), 'c3': (6.95, 7.66)}, 'n': {'n1': (0.16, 4.27)}, 'd': {'d1': (0.16, 4.11)}, 'k': {'k1': (0.07, 1.56)}, 'm': {'m1': (0.02, 0.88), 'm2': (1.07, 2.09)}, 'c1': {'c0': (0.01, 0.96), 'c5': (0.01, 0.96)}, 'c2': {'c1': (0, 0.87)}, 'c3': {'c2': (0, 0.92), 'c4': (0, 0.92)}}
for w,L in C.items():
    sr,x=wavfile.read(f'rec7/{w}.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),round(abs(y).max(),2),'edges',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3),end=' | ');wavfile.write(f'vo6/{k}_rec.wav',sr,(y*32767).astype(np.int16))
