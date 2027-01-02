import subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
C={'d':dict(d1=(0,.75),d2=(1.05,2.2),d3=(2.54,4.95),d4=(5.29,7.75),d5=(8.09,9.874)),
'g':dict(g1=(0,1.0),g2=(1.49,2.5),g3=(2.81,4.519),tag=(2.81,3.68)),'a':dict(a1=(0,.8),a2=(.95,1.95),a3=(2.06,4.284))}
for w,L in C.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'rec/{w}.bin','-ac','1','-ar','44100',f'rec/{w}44.wav'],check=True)
    sr,x=wavfile.read(f'rec/{w}44.wav');x=x/32768;x=sosfiltfilt(butter(2,75,'high',fs=sr,output='sos'),x)
    r=np.array([np.sqrt((x[i:i+882]**2).mean()) for i in range(0,len(x)-882,882)])
    lv=np.sqrt((r[r>r.max()*.15]**2).mean());g=.16/lv
    print(w,'speech dB',round(20*np.log10(lv),1),'floor dB',round(20*np.log10(np.percentile(r,4)+1e-9),1),'gain',round(g,2))
    for k,(a,b) in L.items():
        y=x[int(a*sr):int(b*sr)]*g;n=int(.012*sr);m=int((.05 if k!='tag' else .03)*sr);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.linspace(1,0,m)
        y=np.tanh(y*1.05) if np.abs(y).max()>.95 else y
        print(' ',k,round(len(y)/sr,2),'peak',round(np.abs(y).max(),2),'edges',round(np.abs(y[n:3*n]).max(),3),round(np.abs(y[-3*m:-m]).max(),3))
        wavfile.write(f'vo/{k}_rec.wav',sr,(y*32767).astype(np.int16))
