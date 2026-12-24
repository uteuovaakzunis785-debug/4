src=open('mix3.py').read()
exec(src[:src.index("A={'g1'")])          # helpers
def bake(n,p):
    f=f'vo4/{n}_rec.wav'
    if os.path.exists(f): return wavfile.read(f)[1]/32768
    a=wavfile.read(f'vo4/{n}.wav')[1]/32768;return resample(a,int(len(a)*2/p))
_w=whisper
def whisper(x): y=_w(x)[:len(x)];return np.r_[y,np.zeros(len(x)-len(y))]
PT=dict(a=1.06,g=1.0,d=.97,n=1.2,s=.9,m=1.0)
TXT=dict(a1='Қайда болдыңыз?|Бүкіл ауыл іздеді ғой!',g1='Су алуға шықтым.',a2='Үш күн бойы ма?',g2='Су терең екен.',a3='Олар неге қуанбайды?',d1='Бізде жоғалғандар|жиі қайтады, Айсұлу.',d2='Соған қуанатын|адам қалмады.',n1='Тәте, сіз дыбыс|маманысыз ба?',n2='Мамамның дауысын|қалпына келтіре аласыз ба?',n3='Жазбасы бұзылып қалған.',d3='Нұрлан, үйге бар!',n4='Бәрібір түнде|айтады ғой...',d4='Не айтады?|Сен жауап бердің бе?',d5='Нұрлан!|Жауап бердің бе?!',s1='Қамқа қайтты ма?',a4='Қайтты.',s2='Жоқ.|Қамқа қайтқан жоқ.',s3='Сен дыбыс|жазасың ғой, балам.',s4='Оның даусын жазып көр.|Сосын маған кел.',a5='Әже, бала күнімде|маған айтатын бесік|жырыңыз бар еді ғой.',a6='Айтып беріңізші.',g3='Айсұлу, қаш...',g4='Кіммен сөйлесіп|отырсың, күнім?',m1='Нұрлан...',m2='Ботам...',m3='Мен мұндамын.',n5='Мама, мен сізді|естіп тұрмын.',m4='Үш.')
A={k:bake(k,PT[k[0]]) for k in TXT}
# lullaby hum (reversed)
if os.path.exists('vo4/hum_rec.wav'): hum=wavfile.read('vo4/hum_rec.wav')[1]/32768
else:
    seqn=[(0,.9),(3,.45),(5,.9),(3,.45),(2,.9),(0,.9),(-2,.45),(0,1.3),(3,.9),(5,.45),(7,.9),(5,.45),(3,.9),(2,.45),(0,1.5)];f=[]
    for s,d in seqn: f.append(np.full(int(d*.78*SR),196*2**(s/12)))
    f=np.concatenate(f);f=lp(np.r_[np.full(2000,f[0]),f],7)[2000:];n=len(f);k=np.arange(n)/SR;f=f*(1+.012*np.sin(2*np.pi*5.1*k));ph=2*np.pi*np.cumsum(f)/SR
    src_=sum(np.sin(h*ph)/h**1.1 for h in range(1,14))+rng.standard_normal(n)*.05
    hum=bp(src_,180,420)*1.2+bp(src_,900,1250)*.18+bp(src_,2200,2700)*.05;env=np.ones(n);p=0
    for s,d in seqn: m=int(d*.78*SR);q=np.arange(m)/m;env[p:p+m]=np.minimum(1,q*9)*(1-.55*q);p+=m
    hum=hum*env;hum/=np.abs(hum).max()
hum=hum[::-1].copy();hum*=.8;A['hum']=hum
D={k:len(v)/SR for k,v in A.items()};T=0;shots=[];cues=[];mk={}
def shot(n,d):
    global T;shots.append([n,round(T,3)]);t0=T;T+=d;return t0
def cue(k,t):
    x=A[k];e=[float(np.sqrt((x[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(len(x)/SR*30))];m=max(e)
    if k=='hum': cues.append(dict(id=k,who='h',text='',t=round(t,3),d=D[k],env=[round(v/m,3) for v in e]))
    else: cues.append(dict(id=k,who=k[0],text=TXT[k],t=round(t,3),d=D[k],env=[round(v/m,3) for v in e]))
    return t+D[k]
def say(n,pre,ks,post,gap=.35):
    d=pre+sum(D[k] for k in ks)+gap*(len(ks)-1)+post;t=shot(n,d)+pre
    for k in ks: t=cue(k,t)+gap
mk['hug']=shot('hug',4.4)+1.3;shot('limp',2.4);say('kA1',.25,['a1'],.4);say('kG1',.8,['g1'],.6);say('kA2',.2,['a2'],.35);say('kG2',.9,['g2'],.9)
mk['pour']=shot('pour',5.6)+1.0;shot('kA3',2.0);shot('over',4.0);S2=T
shot('street',4.6);mk['drag']=shot('drag',3.4);say('vA',.25,['a3'],.35);say('vD',.6,['d1','d2'],.7)
say('vN1',1.0,['n1'],.3);say('photo',.15,['n2','n3'],.5);say('vD3',.1,['d3'],.45);say('vN4',.5,['n4'],.25);mk['grab']=T+.25;say('grab',.55,['d4'],.35);say('vD5',.15,['d5'],.4);shot('vN6',3.0);S3=T
shot('felt',3.0);say('pS1',.4,['s1'],.4);say('lips',.45,['a4'],.45);say('pS2',.9,['s2'],.7,.4);say('pS3',.2,['s3','s4'],1.0,.45);S4=T
mk['rec']=shot('hide',3.2)+1.2;say('rA',.7,['a5','a6'],.5);t=shot('rG',4.6);h0=t+1.6;cue('hum',h0);shot('rA2',2.0);shot('turn',D['hum']-3.0-2.0+1.2);S5=T;mk['humend']=h0+D['hum']
shot('desk',4.2);shot('scr1',3.8);mk['gain']=shot('gain',3.2)+.6;t=shot('scr2',2.9+D['g3']+.6);mk['drip']=t+.5;cue('g3',t+2.9);mk['rip']=shot('rip',2.4)+.25;say('behind',1.0,['g4'],.5);shot('hA',1.8);shot('hG',2.6);S6=T
shot('nbed',3.4);t=shot('nM',.6+D['m1']+.8+D['m2']+.7);e=cue('m1',t+.6);cue('m2',e+.8);shot('tear',4.2);say('crack',.7,['m3'],.8);shot('nresist',3.4);say('nlips',2.2,['n5'],.5);t=shot('pause',2.6+D['m4']+.3);mk['uw']=t+2.6;cue('m4',t+2.6);mk['bang']=shot('burst',1.7)+.05;shot('black',1.2);mk['title']=shot('title',4.8);DUR=round(T,2)
N=int(SR*DUR)+1;t=np.arange(N)/SR;M=np.zeros((N,2));st=dict(shots)
def put(x,a,g=1,pan=0):
    i=int(a*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
def add(x,g=1,w=0): M[:,0]+=x*g;M[:,1]+=np.roll(x,int(w*SR))*g
def seg(a,b,fi=.4,fo=.4): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
def puff(d,lo,hi): n=int(d*SR);return bp(rng.standard_normal(n),lo,hi)*np.hanning(n)
rec=lambda k:os.path.exists(f'vo4/{k}_rec.wav')
for c in cues:
    k=c['id'];x=A[k];ti=c['t']
    if k=='hum': y=rev(x,.35,1.6,2600);g=.5
    elif k=='g3': y=rev(lp(x,2200),1.6,3.2,2000);g=.55
    elif k[0]=='m':
        w=x if rec(k) else whisper(x)*.75+x*.25;y=rev(w,.35,1.8,2600);g=.8 if k!='m4' else 1.0
    elif k=='n5': y=rev(x if rec(k) else whisper(x)*.6+x*.4,.08,.5);g=.7
    elif S2<=ti<S3: y=rev(x,.05,.4);g=.88
    elif S3<=ti<S4: y=rev(x,.03,.2);g=.88
    else: y=rev(x,.14,.8);g=.86
    put(y/np.abs(y).max(),ti,g)
wn=rng.standard_normal(N);gu=.5+.5*np.sin(2*np.pi*.19*t+1)*np.sin(2*np.pi*.083*t)
wind=(bp(wn,160,420)*(1-gu*.5)+bp(wn,420,900)*gu*1.2)*(.55+.45*np.sin(2*np.pi*.31*t))
add(lp(wn,220),.045*seg(0,DUR-2,1,1));add(wind,.22*seg(S2,S3,.2,.2),.013);add(wind,.06*seg(S4,S5,1,1),.013);add(wind,.13*seg(S6,mk['uw'],.5,.1),.013);add(wind,.6*seg(mk['bang'],mk['title']+1,.02,1.2),.01)
def drip(p=1): k=np.arange(int(.12*SR))/SR;return rev(np.sin(2*np.pi*(900*p*k+3200*p*k**2))*np.exp(-k*45),1.0,1.2,5000)
def knock(f=95,d=.18): k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*28)+bp(rng.standard_normal(len(k)),200,1500)*np.exp(-k*60)*.6
def click(f=1800,d=.03): k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*180)+rng.standard_normal(len(k))*.3*np.exp(-k*300)
def squeal(d,f,g=1):
    n=int(d*SR);k=np.arange(n)/SR;q=f*(1+.12*np.sin(2*np.pi*.9*k)+.03*np.cumsum(rng.standard_normal(n))/np.sqrt(n));saw=np.tanh(3*np.sin(2*np.pi*np.cumsum(q)/SR));am=np.abs(np.sin(2*np.pi*np.cumsum(9+7*np.sin(2*np.pi*.6*k))/SR))**.4;return bp(saw*am,250,3800)*np.clip(k/.1,0,1)*np.clip((d-k)/.15,0,1)*g
def boom(): k=np.arange(int(2.5*SR))/SR;return np.tanh(2*np.sin(2*np.pi*(38*k+18*(1-np.exp(-k*6))/6*3)))*np.exp(-k*1.7)+lp(rng.standard_normal(len(k)),900)*np.exp(-k*7)*.6
def heart(): k=np.arange(int(.22*SR))/SR;b=np.sin(2*np.pi*(62*k-60*k**2))*np.exp(-k*17);return np.concatenate([b,b*.7])
for i in range(3): put(knock(85,.12),.15+i*.33,.25)
put(puff(.35,300,1500),mk['hug'],.25)
for a in(1.2,3.4): put(drip(1),st['limp']+a-1,.22)
for a in(.3,): put(drip(.9),st['kG2']+a,.25)
# pour
p=seg(mk['pour'],S2+.05,.15,.1);bub=np.zeros(N)
for i in range(420):
    a=mk['pour']+rng.random()*(S2-mk['pour']);k=np.arange(int(.05*SR))/SR;j=int(a*SR);u=(a-mk['pour'])/4.2;q=np.sin(2*np.pi*((500+700*min(u,1)+rng.random()*500)*k+4000*k*k))*np.exp(-k*70)*rng.random();q=q[:N-j];bub[j:j+len(q)]+=q
add(bp(wn,900,5000),.05*p,.006);add(bub,.22*p,.004);add(bp(wn,2500,8000),.035*seg(mk['pour']+4.2,S2+.05,.3,.1),.01)
for i in range(9): put(drip(1.1-.03*i),st['over']+.5+i*.38,.2)
# street
for i in range(8): put(bp(rng.standard_normal(int(.12*SR)),300,2200)*np.hanning(int(.12*SR)),st['street']+.25+i*.52,.16,(-1)**i*.2)
put(squeal(.8,330),mk['drag']+.4,.07);put(knock(80,.3),mk['drag']+2.75,.6);put(bp(rng.standard_normal(int(.2*SR)),200,1800)*np.hanning(int(.2*SR)),mk['grab'],.4)
# clock/room
def ticks(a,b,g):
    i=0
    while a+i<b: put(rev(click(2300 if i%2 else 1900,.04),.3,.4),a+i,g);i+=1
ticks(S4+.3,h0-.3,.1);ticks(S5+.2,mk['gain'],.2)
put(click(),mk['rec'],.4);put(bp(rng.standard_normal(int(.5*SR)),200,1200)*np.hanning(int(.5*SR)),mk['rec']+.35,.18)
add(np.tanh(3*np.sin(2*np.pi*100*t))*.5+np.sin(2*np.pi*200*t)*.3,.03*seg(S5,mk['rip'],.2,.03));put(squeal(.7,240),S5+1.7,.06);put(squeal(.6,215),st['scr1']+1.9,.07)
add(bp(wn,300,6000),np.interp(t,[mk['gain'],st['scr2'],st['scr2']+2.2,mk['rip']-.01,mk['rip']],[0,.05,.1,.07,0]),.01)
for i,a in enumerate((0,1.1,2.0)): put(drip(.8+.05*i),mk['drip']+a,.35+.12*i)
put(knock(210,.08),mk['rip'],.6);put(puff(.5,900,5000),mk['rip']+.3,.4)
for a in(.35,1.1,1.8): put(drip(.95),st['behind']+a,.4)
for a in(.3,1.05,1.7): put(drip(.9),st['hG']+a,.45)
put(puff(.4,900,4500),st['tear']+1.0,.22);put(puff(.35,900,4500),st['tear']+1.5,.18);put(puff(.6,700,3500),st['nresist']+1.4,.22)
for a in(.2,1.6): put(bp(rng.standard_normal(int(.9*SR)),200,1100)*np.hanning(int(.9*SR)),st['crack']+a,.16)
for i in range(3): put(heart(),st['pause']+.2+i*.8,.5)
# burst
for i in range(9): put(rev(knock(70+rng.random()*160,.25),.5,1.2),mk['bang']+rng.random()*.35,.7)
n=int(1.4*SR);put(bp(rng.standard_normal(n),300,5000)*np.exp(-np.arange(n)/SR*4.5),mk['bang'],.7);put(puff(.6,900,5000),mk['bang']+.35,.4)
P=[(0,.05),(mk['hug']+.4,.05),(st['limp']+1,.35),(st['kG2'],.35),(mk['pour'],.4),(S2-.1,.75),(S2,.25),(st['vD'],.4),(mk['grab'],.6),(S3-.1,.55),(S3,.12),(st['pS2'],.3),(S4-.1,.5),(S4,.2),(h0,.25),(st['turn'],.55),(S5-.1,.95),(S5,.1),(mk['gain'],.2),(mk['rip']-.05,.6),(mk['rip'],0),(st['behind'],.0),(st['behind']+.1,.75),(S6-.1,1),(S6,.15),(st['crack'],.45),(st['nresist'],.35),(st['pause'],.6),(st['pause']+.1,0),(mk['uw'],0),(mk['uw']+.05,.6),(mk['bang'],1),(st['black'],.7),(mk['title'],.6),(DUR-.8,.2),(DUR,0)]
I=np.interp(t,[q[0] for q in P],[q[1] for q in P])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a_ for f,r,a_ in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)]);add(np.tanh(dr*1.3),.2*I,.011)
hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)
for a,g in((st['over']+.2,.5),(st['turn']+D['hum']*.35,.4),(st['behind'],.9),(mk['bang'],.95),(mk['title'],.95)): put(boom(),a,g)
M=np.tanh(M*1.15);M/=np.abs(M).max()/.93;wavfile.write('ep2.wav',SR,(M*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,mk=mk,cues=cues),open('web/tl4.json','w'),ensure_ascii=False)
print('dur',DUR,'hum',round(D['hum'],1));print(shots)
