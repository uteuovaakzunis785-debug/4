import subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'d':dict(d1=(0,1.50),d2=(2.85,4.93),d3=(6.11,7.36),d4=(8.55,9.99),d5=(11.265,12.6),d6=(13.89,15.15),d7=(16.435,19.29),d8=(20.675,21.59),d9=(22.845,24.36)),
'g':dict(g2=(0,2.08),g3=(3.41,4.65),g4=(5.98,6.56),g5=(7.83,9.02),g6=(10.285,11.7)),'a':dict(a1=(0,1.69),a2=(1.945,2.6),a3=(2.92,5.29),a4=(5.69,6.24))}
for w,L in C.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'rec2/{w}.bin','-ac','1','-ar','44100',f'rec2/{w}44.wav'],check=True)
    sr,x=wavfile.read(f'rec2/{w}44.wav');x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x/32768)
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)].copy();r=np.array([np.sqrt((y[i:i+882]**2).mean()) for i in range(0,len(y)-882,441)]);y*=.16/np.sqrt((r[r>r.max()*.2]**2).mean())
        n=int(.012*sr);m=int(.05*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m);y=np.tanh(y) if abs(y).max()>.95 else y
        print(k,round(len(y)/sr,2),'pk',round(abs(y).max(),2),'edge',round(abs(y[n:2*n]).max(),3),round(abs(y[-2*m:-m]).max(),3));wavfile.write(f'vo3/{k}_rec.wav',sr,(y*32767).astype(np.int16))
