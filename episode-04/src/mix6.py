src=open('mix3.py').read()
exec(src[:src.index("A={'g1'")])          # helpers
import sys
_w=whisper
def whisper(x): y=_w(x)[:len(x)];return np.r_[y,np.zeros(len(x)-len(y))]
PT=dict(a=1.06,g=1.0,d=.97,n=1.2,t=1.12,k=1.36,m=1.0,c=1.0,r=1.0)
rec=lambda k:os.path.exists(f'vo6/{k}_rec.wav')
def bake(n,p):
    if rec(n): return wavfile.read(f'vo6/{n}_rec.wav')[1]/32768
    a=wavfile.read(f'vo6/{n}.wav')[1]/32768;return resample(a,int(len(a)*2/p))
TXT=dict(a1='Дәурен, бұл|Нұрлан емес.',d1='Мен әйелімді жерледім.|Маған осы да жетеді.',a2='Ал нағыз Нұрлан ше?|Ол төменде, қараңғыда|сені шақырып отыр.',n1='Папа,|бұл тәте неге|өтірік айтады?|Өзі де сондай ғой.',t1='Бүгін төртінші күн.|Қыз үйде отыр.',t2='Тамақ сұрайды, күледі,|мені әже дейді.',t3='Айсұлу, күнім,|бірдеңе айтшы.',t4='Міне.|Тағы да жазылмады.',r1='Маған бір уәде бер.',r2='Ол сені қорқытқан жоқ.',r3='Алтауы берді.',a3='Жоқ. Микрофон|алыс тұрған.|Микрофон алыс...',a4='Менің атым Айсұлу.|Мен отыз екі жастамын.|Мен адаммын.',k1='Мен мұндамын.',m1='Айсұлу...',m2='Айсұлу...',a5='Ол біліп жүрген.|Жиырма екі жыл.',g1='Кассетаны аяғына|дейін тыңда.',t5='Менің екі қызым бар енді.|Бірі төменде,|бірі қасымда.',t6='Төмендегісін|күн сайын іздеймін.|Ал қасымдағысының|жазығы не?',t7='Ол да жылайды.|Ол да мені жақсы көреді.|Мен оны ешкімге|бермеймін.',g2='Ол құдыққа шақырғаннан|түскен жоқ, Айсұлу.',g3='Кішкентай қызды|алып шығамын деп|өзі түсті.',c0='Айсұлу...',c1='Айсұлу...',c2='Айсұлу...',c3='Айсұлу...',c4='Айсұлу...',c5='Айсұлу...')
A={k:bake(k,PT[k[0]]) for k in TXT}
D={k:len(v)/SR for k,v in A.items()};T=0;shots=[];cues=[];mk={}
def shot(n,d):
    global T;shots.append([n,round(T,3)]);t0=T;T+=d;return t0
def cue(k,t):
    x=A[k];e=[float(np.sqrt((x[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(len(x)/SR*30))];m=max(e)
    cues.append(dict(id=k,who=k[0],text=TXT[k],t=round(t,3),d=D[k],env=[round(v/m,3) for v in e]));return t+D[k]
def say(n,pre,ks,post,gap=.4):
    d=pre+sum(D[k] for k in ks)+gap*(len(ks)-1)+post;t=shot(n,d)+pre
    for k in ks: t=cue(k,t)+gap
shot('eat',4.6);mk['drop']=shot('under',3.2)+1.2;shot('pat',3.2);say('aS1',.3,['a1'],.4);say('dS1',.6,['d1'],.6);say('aS2',.3,['a2'],.4);mk['stop']=shot('stop',2.8)+.5;say('nS1',.5,['n1'],.5);shot('aS3',2.4);S2=T
mk['rum']=shot('seek',3.6);mk['find']=shot('find',3.2)+.3;shot('lab',3.6);mk['ins']=shot('ins',3.4)+1.3;mk['play']=mk['ins']+1.1
say('tp1',.5,['t1'],.4);say('aL1',.1,['t2'],.4);say('tp2',.1,['t3'],.5);shot('sil',2.4);shot('aL2',2.4);say('tp4',.2,['t4'],.6);shot('frz',2.8);S3=T
mk['grab']=shot('grb',1.7)+.7;say('sc1',.5,['r1'],1.9);say('aR1',.0,['r2'],.9);mk['q3']=shot('sc2',1.5);say('sc3',.0,['r3'],.6);say('aJ1',.5,['a3'],.5);say('aJ2',.7,['a4'],.7);mk['pl2']=shot('sc4',3.0)+.4;mk['gain']=shot('sc5',4.2)+.3;mk['tear']=mk['gain']+2.6;say('kid',.3,['k1'],1.0);shot('aJ3',2.8);S4=T
say('win',1.2,['m1'],1.9);say('go',.8,['m2'],1.0);shot('look',3.0);mk['wave']=shot('refl',4.2)+1.2;mk['splash']=shot('fall',2.0)+1.15;shot('calm',4.2);mk['hands']=shot('hands',4.4)+1.2;shot('yrun',2.2);shot('wet',3.4);shot('ygU',3.6);mk['coat']=shot('wrap',5.0)+.9;S5=T
shot('flr',3.8);say('aJ4',.4,['a5'],.6);say('gJ1',.5,['g1'],.5);mk['btn']=shot('btn',1.8)+.9;say('tpA',.4,['t5'],.4);say('tpB',.2,['t6'],.5);say('tpC',.2,['t7'],.5);mk['tend']=shot('tend',2.6)+1.0;say('gJ2',.5,['g2'],.3);say('aJ5',.2,['g3'],1.6);S6=T
say('yard',.7,['c4'],.7);say('two',.2,['c1'],.6);say('aEnd',.1,['c5'],1.8);shot('black',1.1);mk['title']=shot('title',4.8);DUR=round(T,2)
N=int(SR*DUR)+1;t=np.arange(N)/SR;M=np.zeros((N,2));st=dict(shots)
def put(x,a,g=1,pan=0):
    i=int(a*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
def add(x,g=1,w=0): M[:,0]+=x*g;M[:,1]+=np.roll(x,int(w*SR))*g
def seg(a,b,fi=.4,fo=.4): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
def puff(d,lo,hi): n=int(d*SR);return bp(rng.standard_normal(n),lo,hi)*np.hanning(n)
def drip(p=1): k=np.arange(int(.12*SR))/SR;return rev(np.sin(2*np.pi*(900*p*k+3200*p*k**2))*np.exp(-k*45),1.0,1.2,5000)
def knock(f=95,d=.18): k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*28)+bp(rng.standard_normal(len(k)),200,1500)*np.exp(-k*60)*.6
def click(f=1800,d=.03): k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*180)+rng.standard_normal(len(k))*.3*np.exp(-k*300)
def squeal(d,f,g=1):
    n=int(d*SR);k=np.arange(n)/SR;q=f*(1+.12*np.sin(2*np.pi*.9*k)+.03*np.cumsum(rng.standard_normal(n))/np.sqrt(n));saw=np.tanh(3*np.sin(2*np.pi*np.cumsum(q)/SR));am=np.abs(np.sin(2*np.pi*np.cumsum(9+7*np.sin(2*np.pi*.6*k))/SR))**.4;return bp(saw*am,250,3800)*np.clip(k/.1,0,1)*np.clip((d-k)/.15,0,1)*g
def boom(): k=np.arange(int(2.5*SR))/SR;return np.tanh(2*np.sin(2*np.pi*(38*k+18*(1-np.exp(-k*6))/6*3)))*np.exp(-k*1.7)+lp(rng.standard_normal(len(k)),900)*np.exp(-k*7)*.6
def heart(): k=np.arange(int(.22*SR))/SR;b=np.sin(2*np.pi*(62*k-60*k**2))*np.exp(-k*17);return np.concatenate([b,b*.7])


def tape(x):
    k=np.arange(len(x));w=k+SR*(.0016*np.sin(2*np.pi*.7*k/SR)+.00012*np.sin(2*np.pi*7.3*k/SR));y=np.interp(w,k,x)
    y=bp(y/np.abs(y).max(),230,3900);y=np.tanh(2.2*y/np.abs(y).max());return rev(y,.04,.25)
def spk(x): y=bp(x,320,5200);return rev(np.tanh(2*y/np.abs(y).max()),.03,.2)
CL={k:A[k] for k in A if k[0]=='c' or k in('m1','m2')}
for c in cues:
    k=c['id'];x=A[k];ti=c['t'];pan=0;w=k[0]
    if w=='t': y=tape(x);g=.56
    elif w=='r': y=spk(x);g=.78
    elif w=='k': y=rev(lp(x,3600),.7,2.6,2600);g=.72
    elif w=='m': y=rev(x if rec(k) else x*.7+whisper(x)*.4,1.0,3.2,2000);g=.5;pan=.25 if k=='m2' else -.2
    elif w=='c': y=rev(x,.6,2.5,2600);g=.62
    elif ti<S2: y=rev(x,.10,.6);g=.86
    else: y=rev(x,.10,.6);g=.88
    put(y/np.abs(y).max(),ti,g,pan)
C_=lambda k:next(c['t'] for c in cues if c['id']==k)
wn=rng.standard_normal(N);gu=.5+.5*np.sin(2*np.pi*.19*t+1)*np.sin(2*np.pi*.083*t)
wind=(bp(wn,160,420)*(1-gu*.5)+bp(wn,420,900)*gu*1.2)*(.55+.45*np.sin(2*np.pi*.31*t))
add(lp(wn,220),.045*seg(0,DUR-2,1,1));add(wind,.05*seg(0,S4,.5,.2),.013);add(wind,.2*seg(S4,S5,.6,.6),.013);add(wind,.05*seg(S5,DUR-5,.6,1),.013);add(wind,.18*seg(st['yard'],st['two'],.2,.2),.01)
step=lambda:bp(rng.standard_normal(int(.13*SR)),250,2600)*np.hanning(int(.13*SR))
rust=lambda d:bp(rng.standard_normal(int(d*SR)),1500,6500)*np.hanning(int(d*SR))
def clack(g=1): return np.r_[knock(210,.06),click(1500,.05)]*g
# 1: chewing, crumbs, room clock
i=0
while i*.42<S2-.6:
    a=i*.42+.2;i+=1
    if st['nS1']<a<S2 or st['aS1']<a<st['aS1']+2 : continue
    put(bp(rng.standard_normal(int(.16*SR)),500,2600)*np.hanning(int(.16*SR)),a,.13 if a<st['pat'] else .05)
for i in range(4): put(knock(170-10*i,.09),mk['drop']+[0,.09,1.0,1.08][i],[.35,.15,.25,.1][i])
for i in range(6): put(rust(.5),st['pat']+.2+i*.55,.03)
i=0
while i<S2: put(rev(click(2100 if i%2 else 1750,.03),.3,.4),.3+i,.05);i+=1
# 2-3: chest, cassette, player
for i in range(7): put(rust(.35),st['seek']+.2+i*.48,.10,(-1)**i*.3);put(knock(120+rng.random()*80,.1),st['seek']+.35+i*.48,.12)
for i in range(3): put(rust(.5),st['find']+.3+i*.55,.1)
put(knock(150,.12),st['find']+1.7,.2)
put(clack(),mk['ins']-.7,.4);put(clack(),mk['ins'],.55);put(clack(1),mk['play'],.8)
hiss=bp(rng.standard_normal(N),1800,8500);mot=np.sin(2*np.pi*52*t+.4*np.sin(2*np.pi*3*t))
def tapeon(a,b): add(hiss,.028*seg(a,b,.05,.03));add(mot,.012*seg(a,b,.1,.05));add(bp(hiss,2500,6000)*np.sin(2*np.pi*1.9*t)**8,.03*seg(a,b,.1,.05))
tapeon(mk['play'],st['frz']+.9);put(clack(),st['frz']+.9,.6)
hum=np.tanh(3*np.sin(2*np.pi*100*t))+.4*np.sin(2*np.pi*200*t);add(hum,.05*seg(st['sil'],C_('t4')-.1,.3,.1)+.012*seg(S2,S4,1,.3)+.012*seg(S5,S6,1,.5))
put(rust(.4),mk['grab'],.3);put(knock(160,.12),mk['grab']+.05,.4)
beep=lambda f:np.sin(2*np.pi*f*np.arange(int(.09*SR))/SR)*np.hanning(int(.09*SR))
for a in(st['sc1']+.15,st['sc3']-.35,mk['pl2']): put(beep(1250),a,.18)
add(hiss,.016*(seg(st['sc1']+.2,st['aR1']+2.9,.05,.05)+seg(st['sc2'],st['aJ1'],.05,.05)+seg(mk['pl2'],mk['gain'],.05,.05)))
up=np.clip((t-mk['gain'])/2.2,0,1);add(hiss,.07*up**1.5*seg(mk['gain'],st['aJ3'],.02,.1));add(hum,.03*up*seg(mk['gain'],st['aJ3'],.1,.1))
put(rev(drip(.8),.7,2.5,3000),mk['tear'],.7)
for i in range(3): put(drip(1),st['aJ3']+.5+i*.8,.22)
# 4: vision
for i in range(9): put(step(),st['go']+.15+i*.42,.22,(-1)**i*.2)
put(rust(.7),st['win']+1.4,.18);put(knock(130,.14),st['win']+2.6,.3)
for a in(.4,1.6): put(drip(.7),st['look']+a,.3)
sp_=lambda d,lo,hi:bp(rng.standard_normal(int(d*SR)),lo,hi)*np.exp(-np.arange(int(d*SR))/SR*5)
put(rev(sp_(1.4,150,1800)+.5*sp_(1.4,1500,6000),1.3,3.2,2600),mk['splash'],.8)
for i in range(6): put(bp(rng.standard_normal(int(.3*SR)),200,900)*np.hanning(int(.3*SR)),st['calm']+.2+i*.33,.25*np.exp(-i*.5))
for i in range(2): put(drip(.6),st['calm']+2.2+i*1.0,.3)
for i in range(2): put(rev(np.r_[knock(140,.1),sp_(.3,600,4000)*.4],.5,1.2),mk['hands']+i*.8,.55,(-1)**i*.2)
for i in range(8): put(step(),st['yrun']+.05+i*.25,.35)
for i in range(16): put(drip(1-.02*i),st['wet']+.2+i*.62+.15*rng.random(),.16,rng.random()-.5)
for i in range(3): put(rust(.6),mk['coat']+i*.5,.22)
for i in range(4): put(heart(),st['ygU']+.4+i*.85,.35)
# 5
i=0
while S5+.4+i<S6-.3: put(rev(click(2300 if i%2 else 1900,.04),.3,.4),S5+.4+i,.05);i+=1
for i in range(6): put(drip(1),S5+.7+i*1.7,.16,.4)
put(clack(),mk['btn'],.8);tapeon(mk['btn'],mk['tend']);put(clack(),mk['tend'],.8);put(squeal(.25,300),mk['tend']-.2,.05)
# the crowd: many voices saying the name, swelling from S6-1.5 to black
V_=[CL[k]/np.abs(CL[k]).max() for k in CL];w0=st['aJ5']+D['g3']+.6;w1=st['black']
for i in range(230):
    u=rng.random()**.62;a=w0+u*(w1-w0-.35);x=V_[rng.integers(len(V_))];p=rng.choice([.72,.8,.88,.95,1,1.06,1.14,1.25,1.36]);x=resample(x,int(len(x)/p))
    if rng.random()<.35: x=whisper(x)
    if a+len(x)/SR>w1: x=x[:int((w1-a)*SR)]*np.linspace(1,0,max(1,int((w1-a)*SR)))
    put(rev(lp(x,1400+2600*u),.5,1.6,2600)[:max(1,int((w1-a)*SR))],a,.035+.13*u,rng.random()*1.6-.8)
P=[(0,.12),(st['under'],.35),(st['pat'],.15),(st['dS1'],.2),(st['stop'],.35),(st['nS1'],.3),(S2-.1,.9),(S2,.08),(st['lab'],.2),(mk['ins'],.12),(st['tp1'],.1),(st['tp2'],.2),(st['sil'],.1),(st['aL2'],.25),(st['frz'],.65),(S3,.35),(st['aJ1'],.3),(st['aJ2'],.4),(st['sc4'],.25),(mk['gain'],.2),(st['kid']-.05,.7),(st['kid'],.1),(st['aJ3'],.6),(S4-.1,1),(S4,.25),(st['go'],.35),(st['look'],.45),(st['refl'],.4),(mk['wave'],.6),(mk['splash']-.05,1),(mk['splash'],.25),(st['calm']+2,.1),(mk['hands'],.6),(st['yrun'],.5),(st['wet'],.4),(st['ygU'],.35),(st['wrap'],.2),(S5-.1,.3),(S5,.06),(st['tpA'],.08),(st['tpC'],.18),(mk['tend'],.1),(st['gJ2'],.3),(st['aJ5'],.4),(st['yard'],.75),(st['black']-.05,1),(st['black'],.15),(mk['title'],.6),(DUR-.8,.2),(DUR,0)]
I=np.interp(t,[q[0] for q in P],[q[1] for q in P])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a_ for f,r,a_ in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)]);add(np.tanh(dr*1.3),.2*I,.011)
hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)
# soft minor pad under the coat and the last tape
pad=sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*(.11+.03*j)*t))/(1+j*.35) for j,f in enumerate((110,164.8,220,261.6,329.6)));add(lp(pad,1200),.035*seg(st['ygU']+1.5,S5+.5,2,1.2)+.03*seg(st['tpA'],mk['tend'],2,.4),.013)
for a,g in((mk['stop'],.25),(st['frz'],.5),(st['aJ3'],.6),(mk['splash'],.35),(mk['hands'],.4),(st['yard'],.5),(mk['title'],.95)): put(boom(),a,g)
M=np.tanh(M*1.15);M/=np.abs(M).max()/.93;wavfile.write('ep4.wav',SR,(M*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,mk=mk,cues=cues),open('web/tl6.json','w'),ensure_ascii=False)
print('dur',DUR)
