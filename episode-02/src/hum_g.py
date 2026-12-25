# lullaby hum built from the closed-mouth sounds in the grandmother's own recording; tune runs last note to first
import warnings;warnings.filterwarnings('ignore')
import numpy as np,pyworld as pw
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
sr=22050;SR=44100;L=11.76;rng=np.random.default_rng(6)
x=wavfile.read('rec4/g.wav')[1]/32768.;x=resample_poly(x,1,2);f,t=pw.harvest(x,sr,f0_floor=70,f0_ceil=500);sp=pw.cheaptrick(x,f,t,sr)
def fr(a,b): i=np.arange(int(a*200),int(b*200));s=np.log(sp[i]+1e-14);return s-np.log(sp[i].sum(1)+1e-14)[:,None]
mm=[fr(5.86,5.95),fr(6.97,7.03),fr(7.19,7.25)];M=[m.mean(0) for m in mm];ref=M[0]
bins=np.arange(len(ref))*sr/2/(len(ref)-1);k=np.hanning(9);k/=k.sum()
sm=lambda v,n:np.convolve(np.pad(v,n//2,'edge'),np.hanning(n+2)[1:-1]/np.hanning(n+2).sum(),'valid')
fw=[[(0,1.5),(3,.5),(5,1),(7,1.5),(5,.5),(3,1)],[(5,1),(3,1),(2,1),(3,1.5),(2,.5),(0,2)]]
ph=[[(n,b) for n,b in q[::-1]] for q in fw[::-1]];gap=.42;B=(L-.5-gap)/sum(b for q in ph for _,b in q)
F=[];A=[];W=[]
for pi,q in enumerate(ph):
    N=sum(round(b*B*200) for _,b in q);a=[]
    for i,(n,b) in enumerate(q):
        m=round(b*B*200);u=np.arange(m)/200;g=198*2**(n/12);last=i==len(q)-1
        c=(-.09 if i==0 else -.03)*np.exp(-u/.07)-(.05*np.clip((u-u[-1]+.45)/.45,0,1)**2 if last else 0)
        F.append(np.log2(g)+c);d=.62+.38*np.exp(-((u-.16)/.28)**2);d*=1-.35*np.exp(-u/.035)*(i>0);a.append(d);W.append(np.exp(-u/.12)*.25)
    a=np.concatenate(a);e=np.arange(len(a))/200;a*=np.minimum(1,e/.16)**1.3*np.minimum(1,(e[-1]-e)/.4)**1.2;A.append(a)
    z=round((gap if pi==0 else .3)*200);F.append(np.full(z,F[-1][-1]));A.append(np.zeros(z));W.append(np.zeros(z))
F=sm(np.concatenate(F),15);A=np.concatenate(A);W=np.concatenate(W);T=len(F);tt=np.arange(T)/200
F=2**(F+.0075*np.sin(2*np.pi*4.9*tt+1.2*np.sin(2*np.pi*.33*tt))+sm(rng.standard_normal(T),61)*.022+rng.standard_normal(T)*.0012);A=sm(A,9)*(1+sm(rng.standard_normal(T),41)*.25)
w=np.stack([sm(rng.random(T),161) for _ in M]);w=np.exp(8*(w-.5));w/=w.sum(0);S=sum(w[i][:,None]*M[i] for i in range(3))+ (sm(rng.standard_normal(T),31)*.5)[:,None]*(bins>500)
vw=fr(7.09,7.12).mean(0);S=(1-W[:,None])*S+W[:,None]*vw                     # mouth barely opens at each note start
S=S+1.9*np.clip((bins-260)/250,0,1)
S=np.exp(S)*(A[:,None]**2+1e-10);ap=np.clip(.03+.5*np.clip((bins-1200)/4000,0,1),0,1)[None].repeat(T,0)
c=np.ascontiguousarray;y=pw.synthesize(c(F),c(S),c(ap),sr,5.);y=resample_poly(y,2,1)[:int(L*SR)];y=np.pad(y,(0,int(L*SR)-len(y)))
br=sosfiltfilt(butter(2,[700,3800],'band',fs=SR,output='sos'),rng.standard_normal(len(y)));p=int(sum(round(b*B*200) for _,b in ph[0])/200*SR);n=int(gap*SR);y=sosfiltfilt(butter(2,[110,6500],'band',fs=SR,output='sos'),y);y/=abs(y).max()
y[p:p+n]+=br[:n]*np.hanning(n)*.05;y/=abs(y).max();wavfile.write('vo4/lull.wav',SR,(y*28000).astype(np.int16))
ff,_=pw.harvest(resample_poly(y,1,2),sr);q=0
for P in ph:
    for n_,b in P: N=round(b*B*200);g=ff[q+N//3:q+3*N//4];g=g[g>0];print(n_,round(12*np.log2(np.median(g)/198),1) if len(g) else '-',end=' | ');q+=N
    q+=round(gap*200)
def cen(z): Z=abs(np.fft.rfft(z))**2;h=np.fft.rfftfreq(len(z),1/SR);return round((Z*h).sum()/Z.sum())
print('\ncentroid hum',cen(y[SR:3*SR]),'own m',cen(wavfile.read('rec4/g.wav')[1][int(5.86*SR):int(5.95*SR)]/32768.))
