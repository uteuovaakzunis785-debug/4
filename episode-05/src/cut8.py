import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'n':{'n1':(0,3.32),'b1':(3.5,8.58)},'n2':{'n2':(0,2.1)},'a': {'a1': (0, 3.98), 'a2': (4.28, 9.25), 'a3': (10.5, 13.3), 'a4': (14.43, 21.82), 'a5': (23.1, 27.26), 'a6': (28.53, 30.4), 'a7': (31.74, 37.52)}, 'w': {'w1': (0.06, 3.12), 'w2': (3.37, 6.33)}, 'g': {'g1': (0.04, 3.0)}, 'x1': {'e1': (0.09, 2.8)}, 'x2': {'d1': (0.04, 2.78), 'd2': (2.96, 5.24)}, 'x3': {'s1': (0, 1.12), 's2': (1.33, 4.58)}, 'y': {'z1': (0, 5.2), 'z2': (6.52, 9.92)}, 'z': {'k1': (0, 2.42), 'k2': (2.56, 3.54)}}
for w,L in C.items():
    sr,x=wavfile.read(f'rec8/{w}.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),round(abs(y).max(),2),'edges',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3),end=' | ');wavfile.write(f'vo7/{k}_rec.wav',sr,(y*32767).astype(np.int16))
