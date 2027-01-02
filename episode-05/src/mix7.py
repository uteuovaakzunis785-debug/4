src=open('mix3.py').read()
exec(src[:src.index("A={'g1'")])          # helpers
import sys
_w=whisper
def whisper(x): y=_w(x)[:len(x)];return np.r_[y,np.zeros(len(x)-len(y))]
PT=dict(a=1.06,g=1.0,d=.97,n=1.2,s=.9,k=1.36,w=.92,e=.96,b=1.2,z=1.06)
rec=lambda k:os.path.exists(f'vo7/{k}_rec.wav')
def bake(n,p):
    if rec(n): return wavfile.read(f'vo7/{n}_rec.wav')[1]/32768
    a=wavfile.read(f'vo7/{n}.wav')[1]/32768;return resample(a,int(len(a)*2/p))
TXT=dict(n1='Папа, жібер.|Ол бәрімізді|санап жатыр.',s1='Қорықпайсың ба?',a1='Қорқамын.|Демек, бір жерім|адам болғаны ғой.',s2='Мен сені есті-іп|тұрамын, балам.|Со-оңына дейін.',d1='Айсұлу! Сен түссең,|кім шығады?',a2='Кімді қайтарса,|соны күтіп ал.|Тек дауысын жазып көр.|Уәде бер.',k1='Сен менің орныма|өмір сүрдің бе?',a3='Иә. Кешір.|Мен білген жоқпын.',k2='Қалай екен?',a4='Жақсы екен.|Қар бар.|Музыка бар.|Әжемнің бауырсағы бар.|Саған бәрін|қайтарамын.',w1='Сен менікісің.|Мен сені жасадым.',a5='Иә. Мен өз еркіммен|қайттым.|Енді заңыңды орында.',w2='Бір қайтқанға бір жан.|Таңда.',e1='Маған бәрібір|суық еді, күнім.',b1='Папам жылады.|Мен үшін емес екен.|Бірақ бәрібір|жылы болды.',a6='Үшеуміз.|Үш жан.',g1='Менің орныма|басқасын ал десем ше?',a7='Сіз маған жиырма екі|жыл бердіңіз.|Ешкім маған одан|көп берген жоқ.|Барыңыз, әже.',d2='Нұрлан, бірдеңе айтшы.',n2='Папа, тоңып тұрмын.',p1='Папа, тоңып тұрмын.',z1='Дәурен, ол енді менің|дауысыммен шақырады.|Не естісең де,|жауап берме.',z2='Дәурен...|Тоңып кеттім.|Есікті ашшы.')
A={k:bake(k,PT[k[0]]) for k in TXT if k!='p1'};A['p1']=A['n2']
D={k:len(v)/SR for k,v in A.items()};T=0;shots=[];cues=[];mk={}
def shot(n,d):
    global T;shots.append([n,round(T,3)]);t0=T;T+=d;return t0
def cue(k,t):
    x=A[k];e=[float(np.sqrt((x[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(len(x)/SR*30))];m=max(e)
    cues.append(dict(id=k,who=k[0],text=TXT[k],t=round(t,3),d=D[k],env=[round(v/m,3) for v in e]));return t+D[k]
def say(n,pre,ks,post,gap=.4):
    d=pre+sum(D[k] for k in ks)+gap*(len(ks)-1)+post;t=shot(n,d)+pre
    for k in ks: t=cue(k,t)+gap
def cut(n,t): shots.append([n,round(t,3)])
Q_=lambda k:next(c for c in cues if c['id']==k)
shot('st1',5.0);shot('st2',3.4);mk['tug']=shot('pull',3.4)+.6;say('nS1',.5,['n1'],.8);shot('dR1',2.4);S2=T
mk['belt']=shot('rope',3.6)+1.6;mk['knot']=shot('tie',2.8)+1.2;say('sS1',.4,['s1'],.5);say('aS1',.7,['a1'],.7);mk['cot']=shot('cot',4.2)+1.3;say('sS2',.4,['s2'],.6);mk['run']=T;say('dS1',.9,['d1'],.5);say('aS2',.4,['a2'],.6);shot('dR2',2.4);mk['step']=shot('step',4.0)+.8;S3=T
shot('dec1',3.4);shot('dec2',3.2);mk['soft']=shot('dec3',3.8)+1.6;mk['foot']=shot('foot',2.8)+1.2;shot('lake',5.6);shot('mth',3.4);shot('aL1',2.2);shot('find',4.2);say('kS1',.5,['k1'],.6);say('aS3',.6,['a3'],.6);say('kS2',.3,['k2'],.6);say('aS4',1.3,['a4'],.7);cut('kL',Q_('a4')['t']+D['a4']*.27);cut('aS4b',Q_('a4')['t']+D['a4']*.66);S4=T
mk['rise']=shot('rise',4.6)+.7;say('wS1',.4,['w1'],.7);say('aS5',.4,['a5'],.6);say('wS2',.3,['w2'],.8);shot('thr',3.0);shot('ago',2.6);mk['trem']=shot('trm',2.6)+.5;shot('com',4.8);say('eS1',.4,['e1'],.6);say('bS1',.3,['b1'],.8);mk['shut']=shot('shut',2.8)+.8;say('aS6',.5,['a6'],.8);say('gS1',.9,['g1'],.7);say('aS7',.5,['a7'],.9);cut('gC',Q_('a7')['t']+D['a7']*.36);cut('aS7b',Q_('a7')['t']+D['a7']*.72);shot('bye',4.6);S5=T
shot('haul',3.6);shot('up1',2.8);shot('up2',2.8);shot('up3',2.8);mk['empt']=shot('empt',4.2)+1.0;say('dS2',.7,['d2'],.4);say('nS2',.4,['n2'],.6);mk['pl']=shot('lis',.9+D['p1']+.9)+.45;cue('p1',mk['pl']+.45);mk['knee']=shot('knee',4.4)+.9;mk['bark']=shot('sun',5.4)+2.0;S6=T
shot('win',4.6);mk['lick']=shot('sno',4.4)+2.1;mk['pour']=shot('tea',4.4)+1.2;mk['bite']=shot('giv',4.6)+2.8;mk['cup3']=shot('cup',4.4)+1.5;S7=T
shot('slp',3.6);shot('rcd',3.0);shot('scr',3.6);mk['play']=T+.6;say('dz1',2.6,['z1'],.5);cut('dz2',Q_('z1')['t']+D['z1']*.42);mk['tend']=shot('inh',2.8)+1.7;say('wz',1.2,['z2'],.9);shot('lip',3.8);S8=T;shot('black',2.4);mk['title']=shot('title',5.2);DUR=round(T,2)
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
def many(x,ks=(1,.97,1.03,.84),lag=(0,.021,.034,.012)):   # the well: her own voice, layered
    n=int(len(x)/min(ks))+int(.05*SR)+1;o=np.zeros(n)
    for k,l,g in zip(ks,lag,(1,.26,.22,.36)):
        y=resample(x,int(len(x)/k))[:n-int(l*SR)];i=int(l*SR);o[i:i+len(y)]+=y*g
    w=whisper(x);o[:len(w)]+=.13*w;return o
Vz=[]
for c in cues:
    k=c['id'];x=A[k];ti=c['t'];w=k[0];pan=0
    if w=='w': y=rev(many(x),.26,2.6,2600);g=.9
    elif w=='z' and k=='z1': y=spk(x);g=.72
    elif w=='z': y=rev(lp(x,1900),.12,.8,1500);g=.62;pan=-.15
    elif w=='p': y=spk(x);g=.74
    elif S3<=ti<S5: y=rev(x,.2,2.2,2800);g=.88
    elif S7<=ti: y=rev(x,.1,.6);g=.86
    else: y=rev(x,.05,.5);g=.86
    put(y/np.abs(y).max(),ti,g,pan)
Mv=M.copy()
C_=lambda k:next(c['t'] for c in cues if c['id']==k)
wn=rng.standard_normal(N);gu=.5+.5*np.sin(2*np.pi*.19*t+1)*np.sin(2*np.pi*.083*t)
wind=(bp(wn,160,420)*(1-gu*.5)+bp(wn,420,900)*gu*1.2)*(.55+.45*np.sin(2*np.pi*.31*t))
add(lp(wn,220),.04*seg(0,DUR-2,1,1));add(wind,.17*seg(0,S3,.6,.8),.013);add(wind,.10*seg(S5,S6,1,.6),.013);add(wind,.09*(seg(S6,st['tea'],.8,.05)+seg(st['cup'],S7,.05,.6)),.013);add(wind,.02*seg(st['tea'],st['cup'],.05,.05),.013);add(wind,.05*seg(S7,S8,.6,.05),.013)
step=lambda d=.13:bp(rng.standard_normal(int(d*SR)),250,2600)*np.hanning(int(d*SR))
rust=lambda d:bp(rng.standard_normal(int(d*SR)),1500,6500)*np.hanning(int(d*SR))
def creak(d=.6,f=160): return squeal(d,f,1)
sp_=lambda d,lo,hi:bp(rng.standard_normal(int(d*SR)),lo,hi)*np.exp(-np.arange(int(d*SR))/SR*5)
beep=lambda f:np.sin(2*np.pi*f*np.arange(int(.09*SR))/SR)*np.hanning(int(.09*SR))
def pluck(f,d=2.2,b=.5):
    n=int(d*SR);p=int(SR/f);z=lp(rng.standard_normal(p),5000);y=np.zeros(n+p);y[:p]=z
    a=np.zeros(p+2);a[0]=1;a[p]=-b*.996;a[p+1]=-(1-b)*.996;y=lfilter([1],a,np.r_[z,np.zeros(n)]);y=y[:n];return y/np.abs(y).max()*np.linspace(1,0,n)**.6
nf=lambda s:440*2**((s-69)/12)
def tune(t0,seq,g,dt=.42):
    for i,s in enumerate(seq):
        if s: put(rev(pluck(nf(s),2.4)+.5*pluck(nf(s-12),2.4),.35,2.2,3500),t0+i*dt,g,.15*(-1)**i)
# 1: many bare feet, in step
i=0
while i*.62<S2:
    a=i*.62;i+=1
    for j in range(5): put(step(.16),a+rng.random()*.09,.075,rng.random()*1.4-.7)
for a in(.5,1.6,2.9): put(rev(creak(.8,120+30*rng.random()),.5,1.8),a,.05,rng.random()-.5)
for i in range(3): put(rust(.4),mk['tug']+i*.75,.2);put(knock(70,.2),mk['tug']+.1+i*.75,.3)
# 2: rope
for i in range(3): put(rust(.5),st['rope']+.3+i*.7,.2)
put(knock(120,.1),mk['belt'],.25);put(creak(.45,210),mk['belt']+.1,.08)
for i in range(2): put(rust(.45),st['tie']+.2+i*.6,.2)
put(creak(.6,170),mk['knot'],.12);put(knock(100,.12),mk['knot'],.3)
put(rust(.25),mk['cot'],.10);put(rust(.25),mk['cot']+1.1,.10)
# hearing opens: muffled -> clear wind
add(bp(wn,900,4200),.05*np.clip((t-mk['cot'])/1.8,0,1)*seg(mk['cot'],S3,.1,1.2),.02)
for i in range(4): put(step(),mk['run']+.02+i*.22,.32)
put(rust(.7),mk['step'],.2);put(creak(1.2,130),mk['step']+.9,.14)
# 3: descent, whispers out of every crack, softer and closer
AL=[A[k]/np.abs(A[k]).max() for k in('a1','s1','n1','a3','g1','e1','d1','k1','b1')];WH=[whisper(x) for x in AL]
for i in range(46):
    u=rng.random()**.8;a=st['dec1']+.6+u*(st['lake']+4.5-st['dec1']);x=WH[rng.integers(len(WH))];o=rng.integers(0,max(1,len(x)-int(.8*SR)));x=x[o:o+int((.5+.9*rng.random())*SR)];put(rev(lp(x*np.hanning(len(x)),2500+2500*rng.random()),.6,2.0,2600),a,.05+.05*u,rng.random()*1.7-.85)
for i in range(6): put(creak(.5,140+20*(i%3)),st['dec1']+.3+i*1.05,.06)
for i in range(9): put(drip(.7+.5*rng.random()),st['dec2']+i*.62,.22,rng.random()-.5)
for i in range(5): put(lp(heart(),140),st['dec3']+.2+i*.75,.8)
put(rev(sp_(.6,150,900),.5,1.5,1500),mk['soft'],.3)
put(rev(np.r_[drip(.6)[:int(.3*SR)],sp_(.5,300,2500)*.5],.9,3,2800),mk['foot'],.6)
# the lake: endless soft choir of vowels
ch=np.zeros(N)
for f,r in((98,.13),(116.5,.11),(146.8,.09),(174.6,.17),(196,.07),(233,.05)):
    ph=2*np.pi*f*t+2.2*np.sin(2*np.pi*r*t)+.35*np.sin(2*np.pi*4.7*t+f);ch+=np.tanh(2.5*np.sin(ph))*(.6+.4*np.sin(2*np.pi*r*.7*t+f))
ch=bp(ch,280,900)*.8+bp(ch,1000,1500)*.35
I_l=seg(st['lake']-.5,mk['shut'],1.8,.06);add(ch,.055*I_l*(1-.45*seg(st['kS1'],st['rise'],1,1)),.019)
wa=lp(rng.standard_normal(N),500);add(wa*(.6+.4*np.sin(2*np.pi*.23*t)),.05*seg(st['lake'],S5,1,1),.01)
tune(C_('a4')+D['a4']*.2,[74,0,76,77,0,76,74,0,69,0,72,74],.10)
# 4: it rises
put(rev(boom(),.4,2),mk['rise'],.8)
for i in range(14): put(rev(sp_(.5,120,900),.5,1.6,1600),mk['rise']+i*.24,.22,rng.random()-.5)
def gurg(a,b,g):
    for i in range(int((b-a)*5)): put(rev(drip(.35+.4*rng.random())[:int(.4*SR)],.3,1),a+rng.random()*(b-a),g,rng.random()*1.6-.8)
gurg(st['rise']+1,st['thr'],.13)
for i in range(60):
    x=WH[rng.integers(len(WH))];o=rng.integers(0,max(1,len(x)-SR//2));x=x[o:o+SR//2];a=mk['rise']+rng.random()*(st['trm']-mk['rise']);put(lp(x*np.hanning(len(x)),3000),a,.05,rng.random()*1.8-.9)
for i in range(6): put(heart(),st['thr']+.1+i*.9,.45)
for i in range(3): put(rev(creak(.5,200),.6,2),mk['trem']+i*.6,.12)
for i in range(6): put(rev(creak(.4,150),.6,2),st['com']+.2+i*.75,.06)
put(rev(np.r_[knock(60,.3),np.zeros(100)]+0,1.0,3,1500),mk['shut'],.9)
# 5: dawn
for i in range(4): put(creak(.6,150+10*i),st['haul']+.2+i*.8,.13);put(rust(.4),st['haul']+.3+i*.8,.14)
for a in(st['up1'],st['up2'],st['up3']): put(rev(sp_(.7,250,3500),.2,.8),a+.35,.25);put(knock(110,.12),a+.9,.3)
for i in range(9): put(drip(1),st['up1']+.5+i*.9,.12,rng.random()-.5)
put(rust(.6),mk['empt'],.2);put(knock(150,.08),mk['empt']+.45,.35);put(drip(.8),mk['empt']+1.5,.35);put(drip(.7),mk['empt']+2.4,.25)
put(beep(1250),C_('d2')-.25,.16);put(beep(900),C_('n2')+D['n2']+.3,.16);put(beep(1250),mk['pl'],.18)
put(knock(75,.2),mk['knee'],.6);put(rust(.5),mk['knee']+.3,.2)
def bark(f=430):
    n=int(.2*SR);k=np.arange(n)/SR;q=f*(1+.5*np.sin(np.pi*np.clip(k/.17,0,1)));s=np.tanh(3*np.sin(2*np.pi*np.cumsum(q)/SR))+.6*rng.standard_normal(n);y=(bp(s,450,1100)+.7*bp(s,1400,2400))*np.clip(k/.012,0,1)*np.exp(-k*9);return y/np.abs(y).max()
for a,f,g in((0,430,1),(.32,450,.9),(1.25,420,.95),(1.55,440,.8),(2.6,410,.6)): put(rev(lp(bark(f),2300),.8,1.8,2200),mk['bark']+a,.34*g,.45)
def bird(a,g):
    for j in range(3+int(rng.random()*3)):
        n=int(.09*SR);k=np.arange(n)/SR;f=3000+900*rng.random();put(rev(np.sin(2*np.pi*(f*k+5000*k*k*(1 if rng.random()<.5 else -1)))*np.hanning(n),.4,1),a+j*.13,g,rng.random()*1.6-.8)
for i in range(7): bird(st['dS2']+i*2.1+rng.random(),.035)
# 6: snow
for i in range(5): put(bp(rng.standard_normal(int(.25*SR)),1200,5000)*np.hanning(int(.25*SR)),st['sno']+.3+i*.4*(i<3),.05)
tune(S6+.4,[62,69,74,0,72,69,67,0,65,67,69,0,62,0,69,0,74,76,77,0,76,74,72,0,69,72,74,0,69,67,65,0,62,0,57,0,62],.17,.46)
def pour(d): n=int(d*SR);x=bp(rng.standard_normal(n),500,3200)*(.6+.4*np.sin(2*np.pi*np.cumsum(9+5*rng.standard_normal(n)*0)/SR));return x*np.clip(np.arange(n)/SR/.15,0,1)*np.clip((n-np.arange(n))/SR/.2,0,1)
put(pour(2.0),mk['pour'],.10);put(click(2600,.05),mk['cup3'],.25);put(knock(300,.06),mk['cup3'],.25)
for i in range(3): put(bp(rng.standard_normal(int(.16*SR)),500,2600)*np.hanning(int(.16*SR)),mk['bite']+i*.42,.10)
put(click(2300,.05),st['giv']+.25,.15)
for i in range(7): put(rev(bp(rng.standard_normal(int(.05*SR)),700,3000)*np.hanning(int(.05*SR)),.2,.5),st['tea']+.2+i*1.25+.3*rng.random(),.05)
# 7: night, clock, the recorder
i=0
while S7+.4+i<st['inh']+1.0: put(rev(click(2300 if i%2 else 1900,.04),.3,.4),S7+.4+i,.06);i+=1
for i in range(3): put(lp(rust(1.3),1800),st['slp']+.3+i*2.3,.05,-.3)
put(knock(200,.06),st['rcd']+1.3,.2);put(rust(.3),st['rcd']+1.4,.1)
hiss=bp(rng.standard_normal(N),1800,8500);put(beep(1250),mk['play'],.2);add(hiss,.017*seg(mk['play']+.1,mk['tend'],.05,.04))
put(rev(spk(np.r_[drip(.8)[:int(.7*SR)]]),.5,1.6),mk['play']+1.0,.6);put(rev(drip(.75),.5,1.6),mk['play']+1.7,.3)
put(beep(900),mk['tend'],.2)
br=bp(rng.standard_normal(int(1.0*SR)),500,2600)*np.sin(np.pi*np.linspace(0,1,int(1.0*SR)))**1.5;put(br,mk['tend']-1.0,.10)
for a in(.35,.75): put(rev(knock(420,.05),.2,.6),st['wz']+a,.35,-.15)
put(br,st['lip']+2.0,.12)
for i in range(9): put(heart(),st['wz']+.2+i*1.02,.3+.03*i)
put(rev(drip(.8),.9,3.2,3200),st['black']+.9,.9)
P=[(0,.35),(st['pull'],.4),(st['nS1'],.35),(S2-.1,.6),(S2,.25),(st['cot'],.15),(mk['run'],.4),(st['aS2'],.3),(mk['step'],.45),(S3,.4),(st['dec3'],.55),(mk['foot'],.3),(st['lake'],.5),(st['mth'],.6),(st['find'],.3),(st['kS1'],.12),(st['aS4'],.06),(S4-.3,.12),(mk['rise'],1),(st['wS1'],.7),(st['aS5'],.5),(st['wS2'],.75),(st['ago'],.8),(mk['trem'],.45),(st['com'],.3),(st['bS1'],.2),(mk['shut']-.05,.5),(mk['shut'],.04),(st['gS1'],.05),(st['bye'],.12),(S5,.1),(mk['empt'],.18),(st['dS2'],.15),(mk['pl'],.2),(mk['pl']+1,.02),(S7-.2,.02),(S7,.12),(st['scr'],.4),(mk['play'],.3),(st['inh'],.5),(st['wz'],.45),(st['lip'],.75),(S8-.05,1),(S8,0),(mk['title']-.02,0),(mk['title']+.1,.5),(DUR-.8,.2),(DUR,0)]
I=np.interp(t,[q[0] for q in P],[q[1] for q in P])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a_ for f,r,a_ in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)]);add(np.tanh(dr*1.3),.2*I,.011)
hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)
pad=lambda F,c:lp(sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*(.11+.03*j)*t))/(1+j*.35) for j,f in enumerate(F)),c)
add(pad((146.8,220,293.7,349.2,440),1500),.034*seg(st['kS1'],S4-.2,2,1)+.036*seg(mk['shut']+.8,S5+1,2.5,1.5),.013)
add(pad((130.8,196,261.6,329.6,392,523),1900),.036*seg(mk['pl']+1.2,S6+1,2.5,1.5)+.022*seg(S6,S7,1.5,1.2),.013)
for a,g in((.05,.4),(st['nS1'],.25),(st['lake'],.45),(st['mth'],.3),(st['wS2'],.4),(st['wz'],.35),(st['scr']+.9,.4),(mk['title'],.8)): put(boom(),a,g)
dk=np.zeros(N)
for c in cues: dk=np.maximum(dk,seg(c['t']-.15,c['t']+c['d']+.25,.3,.45))
dk=1-.45*dk;M=Mv+(M-Mv)*(dk if M.ndim==1 else (dk[:,None] if M.shape[0]==N else dk[None]))
M=np.tanh(M*1.15);M/=np.abs(M).max()/.93;wavfile.write('ep5.wav',SR,(M*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,mk=mk,cues=cues),open('web/tl7.json','w'),ensure_ascii=False)
print('dur',DUR,{k:round(v,1) for k,v in dict(S2=S2,S3=S3,S4=S4,S5=S5,S6=S6,S7=S7).items()})
