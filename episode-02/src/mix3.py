import numpy as np,json,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample,lfilter
from scipy.linalg import solve_toeplitz
SR=44100;rng=np.random.default_rng(9)
PICK=json.load(open('pick3.json')) if os.path.exists('pick3.json') else {}
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def load(n,p=1):
    if os.path.exists(f'vo3/{n}_rec.wav'): return wavfile.read(f'vo3/{n}_rec.wav')[1]/32768
    a=wavfile.read(f'vo3/{n}_{PICK.get(n,0)}.wav')[1]/32768;return resample(a,int(len(a)*2/p))
def ir(d,c):
    n=int(SR*d);return lp(rng.standard_normal(n)*np.exp(-np.arange(n)/n*6.5),c)/22
def rev(x,wet,d=1.6,c=3500):
    y=np.concatenate([x,np.zeros(int(SR*d))]);return y+wet*fftconvolve(y,ir(d,c))[:len(y)]
def whisper(x):
    x=x.copy();N=1024;H=256;w=np.hanning(N);o=np.zeros(len(x)+N)
    for i in range(0,len(x)-N,H):
        f=x[i:i+N]*w;r=np.correlate(f,f,'full')[N-1:N+29]
        if r[0]<1e-3: continue
        r=r.copy();r[0]*=1.001;a=solve_toeplitz(r[:-1],r[1:]);e=np.sqrt(max(r[0]-a@r[1:],1e-9)/N)
        o[i:i+N]+=lfilter([1],np.r_[1,-a],rng.standard_normal(N)*e)*w
    return hp(o,250)/np.abs(o).max()*.8
A={'g1':wavfile.read('vo/g1_rec.wav')[1]/32768}
for k,p in dict(d1=.97,d2=.97,d3=.97,d4=.97,d5=.97,d6=.97,d7=.97,d8=.97,d9=.95,a1=1.06,a2=1.06,a3=1.06,a4=1.06,g2=1.0,g3=1.0,g4=.95,g5=1.0,g6=1.0).items(): A[k]=load(k,p)
who=dict(a='a',d='d',g='g')
TXT=dict(d1='Даланы түгел қарадық.',d2='Аяқ киімі|есіктің алдында тұр.',d3='Пальтосы ілулі.',d4='Жалаңаяқ шығып кеткен.',a1='Терезені неге жапқан?',d5='Мұнда бәрі жабады.',a2='Неге?',d6='Маған бір уәде бер.',d7='Түнде біреу|атыңды атап шақырса,|үндеме.',d8='Кім болса да.',a3='Әжем де бала кезімде|осылай қорқытатын.',d9='Ол сені қорқытқан жоқ.',g1='Айсұлу...',g2='Айсұлу, тоңып кеттім.',g3='Есікті ашшы.',a4='Әже?',g4='Бір.',g5='Тұрдың ба, күнім?',g6='Кел. Шай ішейік.')
D={k:len(v)/SR for k,v in A.items()}
T=0;shots=[];cues=[];mk={}
def shot(n,d): 
    global T;shots.append([n,round(T,3)]);t0=T;T+=d;return t0
def cue(k,t):
    x=A[k];e=[float(np.sqrt((x[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(len(x)/SR*30))];m=max(e)
    cues.append(dict(id=k,who=k[0],text=TXT[k],t=round(t,3),d=D[k],env=[round(v/m,3) for v in e]));return t+D[k]
# --- scene 2
shot('road',4.6);shot('drive',3.4);mk['pass']=shot('sign',3.6)+1.5;shot('village',4.4);shot('kennel',3.2);S3=T
# --- scene 3
mk['open']=shot('door',3.0)+.5;shot('tea',2.8)
t=shot('dA',.35+D['d1']+.35);cue('d1',t+.35)
t=shot('shoes',D['d2']+.35);cue('d2',t+.1)
t=shot('coat',D['d3']+.5);cue('d3',t+.1)
t=shot('dB',D['d4']+.75);cue('d4',t+.15)
t=shot('aA',1.0+D['a1']+.35);cue('a1',t+1.0)
t=shot('dC',.4+D['d5']+.6);cue('d5',t+.4)
t=shot('aB',.3+D['a2']+.5);cue('a2',t+.3)
mk['watch']=shot('dW',3.4)
t=shot('dD',.4+D['d6']+.4+D['d7']+.45+D['d8']+.5);e=cue('d6',t+.4);e=cue('d7',e+.4);cue('d8',e+.45)
t=shot('aC',.75+D['a3']+.35);mk['snort']=t+.2;cue('a3',t+.75)
t=shot('dE',.9+D['d9']+1.3);mk['d9']=t+.9;cue('d9',t+.9);S4=T
# --- scene 4
shot('bed',3.6);mk['rec']=shot('sill',3.4)+1.0;mk['stop']=shot('clock',4.6)+2.6
t=shot('wake',1.0+D['g1']+1.2);cue('g1',t+1.0);mk['wake']=t+1.0
mk['lift']=shot('lift',2.6)+.5
t=shot('well',1.2+D['g2']+.5+D['g3']+.6);e=cue('g2',t+1.2);cue('g3',e+.5)
t=shot('glass',.9+D['a4']+.6);cue('a4',t+.9)
mk['hush']=shot('hush',2.8)
t=shot('bir',1.5+D['g4']+.35);mk['bir']=t+1.5;cue('g4',t+1.5)
shot('recoil',1.5);mk['lid']=shot('lid',5.0)+.6;shot('black',1.0);S5=T
# --- scene 5
mk['up']=shot('morning',5.0)+2.0;shot('enter',4.2)
t=shot('back',.9+D['g5']+.7+D['g6']+.6);e=cue('g5',t+.9);cue('g6',e+.7)
shot('aF',2.4);mk['feet']=shot('feet',5.2);mk['title']=shot('title',4.7);DUR=round(T,2)
N=int(SR*DUR)+1;t=np.arange(N)/SR;M=np.zeros((N,2))
def put(x,a,g=1,pan=0):
    i=int(a*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
def add(x,g=1,w=0): M[:,0]+=x*g;M[:,1]+=np.roll(x,int(w*SR))*g
def seg(a,b,fi=.4,fo=.4): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
st=dict(shots)
for c in cues:
    x=A[c['id']];k=c['id']
    if k in('g1','g2','g3'): y=rev(lp(x,1900),.75,2.0,1800);g=.75   # through wall
    elif k=='a4': y=rev((x if os.path.exists('vo3/a4_rec.wav') else whisper(x)),.1,.5);g=.5
    elif k=='g4': y=rev(x+bp(rng.standard_normal(len(x)),1500,6000)*np.abs(lp(np.abs(x),12))*.8,.3,2.5,2200);g=.95
    elif k[0]=='g': y=rev(x,.2,.9);g=.85
    else: y=rev(x,.13,.7);g=.85
    put(y/np.abs(y).max(),c['t'],g)
wn=rng.standard_normal(N);gu=.5+.5*np.sin(2*np.pi*.19*t+1)*np.sin(2*np.pi*.083*t)
wind=(bp(wn,160,420)*(1-gu*.5)+bp(wn,420,900)*gu*1.2+bp(wn,900,1400)*gu**3)*(.55+.45*np.sin(2*np.pi*.31*t))
add(wind,.4*seg(0,S3+1.6,.8,1.5),.013);add(wind,.07*seg(S3+1.6,S4,1,1),.013);add(wind,.1*seg(S4,mk['hush'],1,.05),.013)
add(wind,.33*seg(st['well'],st['glass'],.1,.1),.01);add(wind,.3*seg(st['lid'],S5,.1,.4),.01)
add(lp(wn,220),.05*seg(S3,DUR-2,1,1)*np.where((t>mk['hush'])&(t<mk['bir']),.15,1),.012)
# engine
def eng(a,b,g,f=46):
    ph=2*np.pi*np.cumsum(f+3*np.sin(2*np.pi*.4*t))/SR;x=np.tanh(1.6*(np.sin(ph)+.6*np.sin(2*ph+.4)+.4*np.sin(3.02*ph)))+bp(wn,60,300)*.7;add(lp(x,420),g*1.0*seg(a,b,.5,.3) if not callable(g) else g(t)*seg(a,b,.2,.3))
eng(0,st['drive'],lambda q:.05+.12*np.clip(q/st['drive'],0,1));eng(st['drive'],st['sign'],.17,42)
eng(st['sign'],st['village'],lambda q:.24*np.exp(-((q-mk['pass'])/.75)**2)+.03);eng(st['village'],st['kennel']-.6,.1,40)
add(bp(wn,300,2500)*(.5+.5*(np.abs(np.sin(2*np.pi*7*t))>.6)),.05*seg(st['drive'],st['kennel']-.8,.3,.4))
def squeal(d,f,g=1):
    n=int(d*SR);k=np.arange(n)/SR;q=f*(1+.12*np.sin(2*np.pi*.9*k)+.03*np.cumsum(rng.standard_normal(n))/np.sqrt(n))
    saw=np.tanh(3*np.sin(2*np.pi*np.cumsum(q)/SR));am=(np.abs(np.sin(2*np.pi*np.cumsum(9+7*np.sin(2*np.pi*.6*k))/SR))**.4);return bp(saw*am,250,3800)*np.clip(k/.1,0,1)*np.clip((d-k)/.15,0,1)*g
put(rev(squeal(1.3,210),.25,.9),mk['open'],.16);put(squeal(1.4,520),st['kennel']+.7,.05);put(squeal(1.0,480),st['kennel']+2.0,.04)
def knock(f=95,d=.18):
    k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*28)+bp(rng.standard_normal(len(k)),200,1500)*np.exp(-k*60)*.6
def click(f=1800,d=.03):
    k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*180)+rng.standard_normal(len(k))*.3*np.exp(-k*300)
put(click(),mk['rec'],.4);put(knock(140,.1),mk['rec']-.35,.25)
# clock
a=S3+3.2
while a<mk['stop']:
    near=st['clock']<=a;put(rev(click(2300 if int(round(a))%2 else 1900,.04),.3,.4),a,(.4 if near else (.17 if a>S4 or abs(a-mk['watch']-1.5)<1.8 else .08)));a+=1.0 if a>S4-.1 else 1.0
def drip(p=1):
    k=np.arange(int(.12*SR))/SR;return rev(np.sin(2*np.pi*(900*p*k+3200*p*k**2))*np.exp(-k*45),1.0,1.2,5000)
for q in(.7,2.4,3.9): put(drip(1+.05*q),st['back']+q,.33)
for q in(.5,1.6,2.7,3.8,4.6): put(drip(1-.03*q),st['feet']+q,.5)
for q in(.6,2.6): put(drip(.8),st['well']+q,.25)
# lid iron
L=st['lid'];x=squeal(3.7,165)+.6*squeal(3.7,247);put(rev(x,.7,2,2600),mk['lid'],.34)
k=np.arange(int(3.7*SR))/SR;put(lp(rng.standard_normal(len(k)),300)*np.clip(k/.3,0,1)*np.clip((3.7-k)/.3,0,1),mk['lid'],.4)
n=np.arange(int(1.5*SR))/SR;put(rev(sum(np.sin(2*np.pi*f*n)*np.exp(-n*4) for f in(143,331,520,811))/3,.6,2),mk['lid']+3.8,.45)
# glass breath/tap
b=bp(rng.standard_normal(int(1.3*SR)),500,3500)*np.hanning(int(1.3*SR));put(b,mk['bir']-1.35,.25)
# snort, gasps
def puff(d,lo,hi): n=int(d*SR);return bp(rng.standard_normal(n),lo,hi)*np.hanning(n)
put(puff(.28,700,3500),mk['snort'],.35);put(puff(.45,900,5000),mk['wake']+1.1,.28);put(puff(.5,900,5000),mk['bir']+.42,.5);put(puff(.6,700,4000),mk['up'],.2);put(puff(.5,900,5000),st['aF']+.9,.3)
# birds-free morning + kettle
kt=np.clip((t-(S5+1.2))/2.5,0,1)*np.where(t<st['back']+.2,1,np.exp(-(t-st['back']-.2)*2.2));fq=1650+500*np.clip((t-S5-1.2)/3,0,1)+25*np.sin(2*np.pi*6*t);ph=2*np.pi*np.cumsum(fq)/SR
loud=np.interp(t,[S5,st['enter'],st['enter']+1.5,DUR],[.035,.05,.085,.085]);add((np.sin(ph)+.4*np.sin(2.01*ph)+bp(wn,1500,5000)*.8)*kt,loud,.008)
add(bp(wn,200,900)*(.6+.4*np.sin(2*np.pi*11*t)),.04*seg(st['back']-.5,mk['title'],1,.4))
# steps
for i in range(4): put(knock(80,.12),st['enter']+.4+i*.62,.16)
# drone score
P=[(0,.3),(S3-3.2,.55),(S3,.25),(mk['open']+1,.15),(st['tea'],.3),(st['aB'],.2),(st['dD'],.45),(st['aC'],.12),(mk['d9'],.1),(mk['d9']+1.6,.75),(S4+.4,.3),(mk['stop']-.02,.45),(mk['stop'],0),(mk['wake'],.1),(st['well'],.5),(mk['hush']-.05,.75),(mk['hush'],0),(mk['bir'],0),(mk['bir']+.05,.9),(st['lid'],.8),(S5-1.05,1),(S5-1,0),(st['enter'],0),(st['back']+1,.2),(st['aF'],.5),(mk['title']-.1,1),(mk['title'],.6),(DUR-.8,.2),(DUR,0)]
I=np.interp(t,[p[0] for p in P],[p[1] for p in P])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a_ for f,r,a_ in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)])
add(np.tanh(dr*1.3),.2*I,.011);hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)
def heart(): k=np.arange(int(.22*SR))/SR;b=np.sin(2*np.pi*(62*k-60*k**2))*np.exp(-k*17);return np.concatenate([b,b*.7])
for i in range(3): put(heart(),mk['hush']+.5+i*.95,.5)
def boom():
    k=np.arange(int(2.5*SR))/SR;return np.tanh(2*np.sin(2*np.pi*(38*k+18*(1-np.exp(-k*6))/6*3)))*np.exp(-k*1.7)+lp(rng.standard_normal(len(k)),900)*np.exp(-k*7)*.6
for a,g in((mk['d9']+D['d9']+.15,.5),(mk['stop'],.35),(mk['bir']+D['g4']-.05,.9),(mk['feet']+2.2,.6),(mk['title'],.95)): put(boom(),a,g)
M=np.tanh(M*1.15);M/=np.abs(M).max()/.93
# join with episode part 1
sr,m1=wavfile.read('mix.wav');m1=m1/32768;C=int(57.4*SR);m1=m1[:C+int(1.5*SR)].copy();m1[C:]*=np.linspace(1,0,len(m1)-C)[:,None]
F=np.zeros((C+N,2));F[:len(m1)]+=m1;F[C:C+N]+=M;F=np.clip(F,-.98,.98);wavfile.write('full.wav',SR,(F*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,mk=mk,cues=cues),open('web/tl3.json','w'),ensure_ascii=False)
print('part2',DUR,'total',DUR+57.4);print(shots);print({k:round(v,2) for k,v in mk.items()})
