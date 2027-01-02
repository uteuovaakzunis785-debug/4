import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'a': {'a1': (0.19, 1.16), 'a2': (1.83, 3.94), 'a3': (4.33, 6.04), 'a4': (6.38, 7.14), 'a5': (7.46, 8.83), 'a6': (9.01, 10.52)}, 'g': {'g1': (0.02, 1.83), 'g2': (2.96, 4.77), 'g3': (5.2, 7.4), 'g4': (7.91, 9.97), 'g5': (10.36, 12.73), 'g6': (13.11, 14.71), 'g7': (15.12, 18.9)}, 'n': {'e1': (0.1, 1.16), 'e2': (1.5, 2.35), 'e3': (2.73, 3.57)}, 'd': {'d1': (0.03, 1.96), 'd2': (2.33, 3.94), 'd3': (4.26, 5.17), 'd4': (5.44, 8.24)}, 's': {'s1': (0, 2.77), 's2': (3.27, 5.51), 's4': (6.24, 10.88), 's5': (11.37, 14.86), 's6': (15.3, 17.85), 's7': (18.25, 19.4), 's8': (19.84, 25.47), 's9': (25.95, 33.2), 's10': (33.6, 37.29), 's11': (37.69, 40.2), 's12': (40.62, 46.09), 's13': (46.46, 51.74), 's14': (52.14, 56.27)}}
for w,L in C.items():
    sr,x=wavfile.read(f'rec6/{w}.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),round(abs(y).max(),2),'edges',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3),end=' | ');wavfile.write(f'vo5/{k}_rec.wav',sr,(y*32767).astype(np.int16))
