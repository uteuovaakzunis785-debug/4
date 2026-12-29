import numpy as np,json,os,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,lfilter,resample_poly
from ln9 import LN
if 'lines' in sys.argv: json.dump([[n,s or t.replace('|',' ')] for n,_,t,s in LN],open('lines.json','w'),ensure_ascii=False);sys.exit()
SR=44100;rng=np.random.default_rng(5)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,fs=SR,output='sos'),x)
T=0;cues=[];shots=[];A=[]
for n,mn,tx,_ in LN:
    f=f'vo/{n}_rec.wav';f=f if os.path.exists(f) else f'vo/{n}.wav';s,x=wavfile.read(f);x=x/32768
    if s!=SR: g=np.gcd(s,SR);x=resample_poly(x,SR//g,s//g)
    A.append(x);d=len(x)/SR;shots.append([n,round(T,3)]);t0=T+(.35 if n in('hook','march','fire','charge','zhal','ask') else .18);P=tx.split('|');w=np.array([len(p)+(3 if p[-1] in ',.!?' else 1) for p in P],float);w=np.r_[0,np.cumsum(w)/w.sum()]
    cues.append(dict(id=n,t=round(t0,3),d=round(d,3),p=[[p,round(t0+d*w[k],3),round(t0+d*w[k+1]+(.3 if k==len(P)-1 else 0),3)] for k,p in enumerate(P)]));T+=max(mn,d+t0-T+(.35 if n!='ask' else 1.6))
DUR=round(T,2);N=int(SR*DUR)+1;t=np.arange(N)/SR;M=np.zeros((N,2));V=np.zeros(N);st=dict(shots);en={shots[i][0]:(shots[i+1][1] if i+1<len(shots) else DUR) for i in range(len(shots))}
def put(x,a,g=1,pan=0):
    i=int(max(0,a)*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
nm=lambda y:y/np.abs(y).max()
def rev(x,mix=.3,d=1.6):
    n=int(d*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*5/d);ir=lp(ir,3500);L=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L);return np.r_[x,np.zeros(n)]+mix*nm(y)*np.abs(x).max()
nf=lambda s:440*2**((s-69)/12)
def pluck(f,d=1.2,b=.5,br=4600):
    n=int(d*SR);p=int(SR/f);a=np.zeros(p+2);a[0]=1;a[p]=-b*.995;a[p+1]=-(1-b)*.995;return nm(lfilter([1],a,np.r_[lp(rng.standard_normal(p),br),np.zeros(n)])[:n])*np.linspace(1,0,n)**.5
def drum(f=70,d=.4): k=np.arange(int(d*SR))/SR;return nm(np.sin(2*np.pi*(f*k+18*(1-np.exp(-k*22))/22*3))*np.exp(-k*11)+.25*lp(rng.standard_normal(len(k)),1400)*np.exp(-k*45))
def horn(s,d): k=np.arange(int(d*SR))/SR;f=nf(s)*(1+.004*np.sin(2*np.pi*5*k));p=2*np.pi*np.cumsum(f)/SR;return nm(lp(np.tanh(2.2*np.sin(p)+.8*np.sin(2*p)),1700))*np.clip(k/.12,0,1)*np.clip((d-k)/.25,0,1)
B=60/138;C={s:pluck(nf(s)) for s in range(38,86)}
mel=[62,62,65,67,69,67,65,62, 60,62,65,67,65,62,60,57, 69,69,72,74,72,69,67,69, 65,67,65,62,60,62,62,62]
FIGHT=(st['enter'],en['back']);x=0.;k=0
while x<DUR-2:
    hot=FIGHT[0]<=x<FIGHT[1];calm=x>=st['win'];m=mel[k%32];d=50 if (k//8)%4!=2 else 45;g=1.25 if hot else .85
    for o,q in((0,1),(.5,.55),(.75,.7)): put(C[m],x+o*B,.085*g*q/1,.12);put(C[d],x+o*B,.075*g,-.12)
    if x>st['march']-.05 and not calm:
        put(drum(62),x,(.34 if hot else .2)*(1 if k%2==0 else .55));
        if hot: put(drum(95,.22),x+.5*B,.16);put(drum(95,.22),x+.75*B,.13)
    x+=B;k+=1
for s in(50,62,69,74): put(pluck(nf(s),2),x,.12)
# low drone
dr=sum(np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*r*t))*a for f,r,a in((73.4,.07,.5),(110,.09,.3),(146.8,.05,.15)));M+= (np.tanh(dr)*.05*np.clip(t/1,0,1)*np.clip((DUR-t)/2,0,1))[:,None]
def hoof(): n=int(.07*SR);k=np.arange(n)/SR;return nm(np.sin(2*np.pi*(150*k-500*k*k))*np.exp(-k*60)+.5*bp(rng.standard_normal(n),250,1500)*np.exp(-k*70))
def gallop(a,b,g,n,sp=.42):
    for j in range(n):
        x=a+rng.random()*sp;pn=rng.random()*1.6-.8
        while x<b:
            for o in(0,.1,.2): put(hoof(),x+o*sp/.42,g*(.6+.4*rng.random()),pn)
            x+=sp*(.96+.08*rng.random())
gallop(st['hook'],en['hook'],.022,8,.62);gallop(st['march'],en['erd'],.03,10,.6);gallop(st['jan'],st['jan']+1.2,.09,1);gallop(st['enter'],en['fire'],.035,11);gallop(st['charge'],en['jam'],.045,13,.38);gallop(st['zhal'],en['zhal'],.035,12);gallop(st['back'],en['back'],.035,11)
def shot_(): n=int(.9*SR);k=np.arange(n)/SR;return rev(nm(lp(rng.standard_normal(n),3800)*np.exp(-k*22)+.9*np.sin(2*np.pi*(70*k))*np.exp(-k*14)),.5,2.2)
for a in(.32,.38,.5,.58,.75,.92,1.9,1.98,2.1,2.3,2.42,3.3,3.42,3.6): put(shot_(),st['fire']+a,.34,rng.random()-.5)
def crowd(d): # wordless roar of many voices
    n=int(d*SR);k=np.arange(n)/SR;y=np.zeros(n)
    for j in range(26):
        f=(115+rng.random()*140)*(1+.10*np.sin(2*np.pi*(.5+rng.random())*k+rng.random()*6)+.03*np.cumsum(rng.standard_normal(n))/np.sqrt(n));s=np.tanh(4*np.sin(2*np.pi*np.cumsum(f)/SR));y+=s*np.clip((k-rng.random()*.4)/.2,0,1)
    return nm(bp(y,550,1200)+.6*bp(y,1200,2600))*np.clip((d-k)/.6,0,1)
put(rev(crowd(2.6),.5),st['charge']+.1,.15);put(rev(crowd(2.6),.5),st['zhal']+2.2,.11);put(rev(crowd(2.2),.5),st['win']+.3,.12)
put(rev(horn(50,1.5),.5,2),st['march']+.05,.16);put(rev(horn(57,.35),.5,2),st['charge']-.1,.17);put(rev(horn(62,1.3),.5,2),st['charge']+.25,.17);put(rev(horn(57,.4),.6,2.4),st['zhal']+.0,.2);put(rev(horn(62,.4),.6,2.4),st['zhal']+.4,.2);put(rev(horn(69,1.4),.6,2.4),st['zhal']+.8,.2)
for i in range(7): put(rev(drum(120+20*(i%3),.18),.15,.5),st['wall']+.5+i*.62,.22,rng.random()-.5)
def clang(): k=np.arange(int(.5*SR))/SR;return nm(sum(np.sin(2*np.pi*f*k)*np.exp(-k*q) for f,q in((2100,9),(3370,12),(4790,16),(1230,14))))
for i in range(9): put(rev(clang(),.3,1),st['jam']+.2+i*.45+rng.random()*.2,.05,rng.random()*1.4-.7)
put(rev(clang(),.4,1.4),st['win']+.5,.09)
for c in('six','gorge','hide','zhal','win'): put(nm(bp(rng.standard_normal(int(.6*SR)),250,1800))*np.hanning(int(.6*SR)),st[c]-.3,.08)
def boot(d,a,b): k=np.arange(int(d*SR))/SR;f=a*(b/a)**(k/d);return nm(np.sin(2*np.pi*np.cumsum(f)/SR+2.2*np.sin(2*np.pi*31*k))*np.hanning(len(k))**.6+.12*bp(rng.standard_normal(len(k)),2500,7000)*np.linspace(0,1,len(k)))
def zap(d=.2): k=np.arange(int(d*SR))/SR;g=(rng.random(int(d*60)+2)>.45)[(k*60).astype(int)];return nm((np.sign(np.sin(2*np.pi*90*k))+bp(rng.standard_normal(len(k)),1500,6500)*2)*g)*np.linspace(1,0,len(k))
put(rev(boot(1.2,70,520),.4),0,.15)
for c in('erd','jan','six','zhal','win','ask'): put(rev(boot(.55,180,900),.4),st[c],.075)
for n,a in shots[1:]: put(lp(zap(),5000),a,.045,rng.random()-.5)
put(rev(boot(1.6,700,60),.4),en['back']-1.6,.11)
D=np.zeros(N)
for c,x in zip(cues,A):
    i=int(c['t']*SR);x=x[:N-i];V[i:i+len(x)]+=x*np.sqrt(.02/np.mean(x[np.abs(x)>.02]**2));D=np.maximum(D,np.clip((t-c['t']+.12)/.15,0,1)*np.clip((c['t']+c['d']+.2-t)/.3,0,1))
o=np.tanh(M*(1-.5*D)[:,None]*1.0)+V[:,None]*1.3;o*=np.clip((DUR-t)/.7,0,1)[:,None];o=np.tanh(o*1.1);o*=.93/np.abs(o).max();wavfile.write('o.wav',SR,(o*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,cues=cues),open('tl9.json','w'),ensure_ascii=False);print('\ndur',DUR,shots)
