# lullaby: syllables sung with a WORLD vocoder; the melody is played in reverse note order
import warnings;warnings.filterwarnings('ignore')
import numpy as np,pyworld as pw
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
sr=22050;hop=5.;rng=np.random.default_rng(4);S={}
for k in('yn','al','di','bo','pem','ak'):
    x=wavfile.read(f'vo4/syl_{k}.wav')[1]/32768.;x=np.pad(x,400);f,t=pw.harvest(x,sr,f0_floor=80,f0_ceil=500);sp=pw.cheaptrick(x,f,t,sr);ap=pw.d4c(x,f,t,sr);S[k]=(f,sp,ap)
    v=np.where(f>0)[0];e=sp.sum(1);S[k]+=((v[0],v[-1],v[0]+int(np.argmax(np.convolve(e[v[0]:v[-1]+1],np.ones(7)/7,'same')))),)
B=.56 # seconds per beat
fwd=[(0,1.5),(3,.5),(5,1),(7,1.5),(5,.5),(3,1),(5,1),(3,1),(2,1),(0,2)]          # tune as a child would know it
fwd2=[(7,1.5),(8,.5),(7,1),(5,1.5),(3,.5),(2,1),(3,1),(0,3)]
line1=fwd2[::-1];line2=fwd[::-1]                                              # same tune, last note first
txt=['yn']*len(line1)+['al','di','al','di','ak','bo','pem','al','di','yn']
notes=[(n,b,s) for (n,b),s in zip(line1+line2,txt)]
F=[];SP=[];AP=[];G=[]
for n,b,s in notes:
    f,sp,ap,(v0,v1,pk)=S[s];N=round(b*B*200);a=np.arange(max(0,v0-8),pk);z=np.arange(pk,min(len(f)-1,v1+3));tail=min(len(z),int(N*.3))
    if s=='yn': pk=v1-9;a=np.arange(v0+4,pk);z=np.arange(pk,v1);tail=4   # rest on the closed-mouth sound
    a=a[:int(N*.35)];z=z[np.linspace(0,len(z)-1,tail).astype(int)];m=N-len(a)-len(z);w=pk+2.5*np.sin(np.arange(m)*.045+rng.random()*6)
    pos=np.r_[a,np.clip(w,0,len(f)-1),z];i=np.floor(pos).astype(int);j=np.minimum(i+1,len(f)-1);u=(pos-i)[:,None]
    SP.append(np.exp((1-u)*np.log(sp[i]+1e-16)+u*np.log(sp[j]+1e-16)));AP.append((1-u)*ap[i]+u*ap[j]);F.append(np.full(N,185*2**(n/12)))
    g=np.minimum(1,np.arange(N)/14)**.6*np.minimum(1,(N-np.arange(N))/16)**.6;r=np.sqrt(sp[pk].sum());G.append((.45+.55*g)*(.75 if s=='yn' else 1)/r)
F=np.concatenate(F);SP=np.concatenate(SP);AP=np.concatenate(AP);G=np.concatenate(G);T=len(F);t=np.arange(T)*hop/1000
k=np.hanning(23);k/=k.sum();sm=lambda x:np.convolve(np.pad(x,11,'edge'),k,'valid')
lf=sm(np.log2(F));age=np.concatenate([np.arange(round(b*B*200))/200 for _,b,_ in notes]);vib=np.clip((age-.3)/.4,0,1)*.018*np.sin(2*np.pi*5.2*t+.6*np.sin(2*np.pi*.4*t))
drift=np.convolve(rng.standard_normal(T+60),np.hanning(61)/30,'valid')*.004;F=2**(lf+vib+drift)
k9=np.hanning(11);k9/=k9.sum();SP=np.exp(np.apply_along_axis(lambda c:np.convolve(np.pad(c,5,'edge'),k9,'valid'),0,np.log(SP)))
AP=np.clip(AP*.9+.06,1e-4,1);G=sm(G)
y=pw.synthesize(np.ascontiguousarray(F),np.ascontiguousarray(SP*(G[:,None]**2)),np.ascontiguousarray(AP),sr,hop);br=rng.standard_normal(len(y));y=y/np.abs(y).max()
y=resample_poly(y,2,1);y=sosfiltfilt(butter(2,[110,5200],'band',fs=44100,output='sos'),y);y=np.tanh(y/np.percentile(np.abs(y),99.7)*.9)
y/=np.abs(y).max();n=2000;y[:n]*=np.linspace(0,1,n);y[-9000:]*=np.linspace(1,0,9000);wavfile.write('vo4/lull.wav',44100,(y*28000).astype(np.int16));print('dur',len(y)/44100)
ff,_=pw.harvest(resample_poly(y,1,2),sr);c=0
for n_,b,s in notes:
    N=round(b*B*200);q=ff[c+N//3:c+N*2//3];q=q[q>0];print(s,n_,round(12*np.log2(np.median(q)/185),2) if len(q) else None,end=' | ');c+=N
