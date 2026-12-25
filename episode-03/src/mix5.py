src=open('mix3.py').read()
exec(src[:src.index("A={'g1'")])          # helpers
import sys
_w=whisper
def whisper(x): y=_w(x)[:len(x)];return np.r_[y,np.zeros(len(x)-len(y))]
PT=dict(a=1.06,g=1.0,d=.97,n=1.2,s=.9,e=1.2)
rec=lambda k:os.path.exists(f'vo5/{k}_rec.wav')
def bake(n,p):
    if rec(n): return wavfile.read(f'vo5/{n}_rec.wav')[1]/32768
    a=wavfile.read(f'vo5/{n}.wav')[1]/32768;return resample(a,int(len(a)*2/p))
TXT=dict(d1='Нұрлан!|Нұрлан!',e1='Нұрлан...',e2='Нұрлан...',e3='Нұрлан...',a1='Шақырма.',a2='Ол сенің дауысыңды|үйреніп жатыр.',s1='Түссең, екеуің де|сонда қаласың.',s2='Екеуіңнен де|айырылып қаламыз.',s3='Маған ондай|көрші керек емес.',s4='Құрғақшылық жылы еді.|Отыз құлаш қаздық,|су жоқ.',s5='Қырқыншы құлашта|күрек бос кеңістікке|түсіп кетті.',s6='Ішінен біреу|«Кім бұл?» деді.',a3='Сіздер жауап|бердіңіздер ме?',s7='Алтауы берді.',s8='Мен бала күнімнен|кекеш едім.|Сөзім аузымнан шыққанша,|таң атып кетті.',s9='Таңертең алтауы да|үйіне қайтты.|Үйленді, бала сүйді.|Ешқайсысы|қартайған жоқ.',s10='Бір түнде бәрі|орнынан тұрып,|құдыққа қайтып түсті.',s11='Содан бері ол|жаңасын шақырады.',d2='Баламды қалай|қайтарамын?',s12='Одан шыққан біреу|өз еркімен қайтып|түсуі керек.|Сонда ол|біреуді босатады.',s13='Бірақ олар ешқашан|өз еркімен түспейді.|Өздерінің кім екенін|білмейді ғой.',a4='Білмейді?',s14='Білмейді, балам.|Олар өздерін|адаммын деп ойлайды.',a5='Сіз кімсіз?',g1='Мен сенің әжеңмін.',a6='Жазбада|дауысыңыз жоқ.',g2='Маған неге суық,|Айсұлу?',g3='Пештің жанында|отырсам да суық.',g4='Мен бірдеңені|ұмытып тұрмын ба?',g5='Сандықтың түбінде|кассеталар бар.',g6='Ол саған айтпа|деп еді.',g7='Менің ішімдегі ол.|Айтпа деп|жылап тұр.',n1='Папа, қарным ашты.',d3='Өшір оны.',d4='Өтінемін, өшір.')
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
shot('beams',4.4);say('run',.7,['d1'],.5);say('far',1.0,['e1'],.9);say('dC',.7,['e2'],1.0);mk['clap']=shot('hand',1.9)+.35;say('wA',.3,['a1','a2'],.5);say('pov',1.3,['e3'],1.0);S2=T
shot('wellO',3.4);shot('sock',2.6);mk['staff']=shot('rush',2.6)+1.25;say('sB1',.3,['s1'],.35);say('dR',.1,['s2'],max(.3,2.805-D['s2']) if not rec('s2') else .5);say('sB2',.35,['s3'],.7);mk['plop']=shot('deep',3.2)+1.6;S3=T
mk['chest']=shot('chest',4.0)+.5;say('ph1',.4,['s4'],.4);mk['dig']=T+1.2;say('dig',.3,['s5'],1.1);say('sC1',.5,['s6'],.8);say('aC1',.2,['a3'],.4);say('sC2',.7,['s7'],.5);say('sC3',.1,['s8'],.5);say('ph2',.3,['s9'],.5);say('six',.5,['s10'],1.4);say('sC4',.2,['s11'],.6)
say('dC1',.3,['d2'],.4);say('sC5',.6,['s12'],.5);say('trio',.2,['s13'],.3);say('aC2',.3,['a4'],.3);say('sC6',.5,['s14'],1.2);S4=T
shot('wide4',3.6);shot('trem',2.2);say('aK1',.3,['a5'],.4);say('gK1',.7,['g1'],.5);say('aK2',.4,['a6'],.4);shot('fear',3.0);say('gK2',.2,['g2','g3'],.4,.6);say('gK3',.4,['g4'],.6);shot('cry',2.8);mk['wipe']=shot('wipe',2.6)+.4;shot('drop',3.6);say('gK4',.4,['g5'],.5);say('aK3',.1,['g6'],.5);say('gK5',.5,['g7'],1.3);S5=T
shot('emp',4.0);mk['knock']=shot('knk',3.0)+.9;shot('thr',2.8);say('nC',.4,['n1'],1.1);mk['hug']=shot('hugN',3.6)+1.0;shot('aRec',2.8);shot('flat',4.0);shot('know',4.2);say('dW',.4,['d3','d4'],.8,.8);shot('nsm',3.6);shot('black',1.0);mk['title']=shot('title',4.8);DUR=round(T,2)
if '--plan' in sys.argv: print(DUR,shots)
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

for c in cues:
    k=c['id'];x=A[k];ti=c['t'];pan=0
    if k=='e1': y=rev(lp(x,1500),1.6,3.0,1600);g=.42;pan=-.5
    elif k=='e2': y=rev(lp(x,2800),.8,2.4,2200);g=.6;pan=.45
    elif k=='e3': y=rev(x if rec(k) else x*.6+whisper(x)*.5,.12,1.2,3000);g=.95
    elif k in('a1','a2'): y=rev(x if rec(k) else whisper(x)*.6+x*.4,.05,.4);g=.78
    elif k in('d3','d4'): y=rev(x if rec(k) else whisper(x)*.6+x*.4,.1,.6);g=.8
    elif k in('s5','s10'): y=rev(x,.22,1.3);g=.88
    elif ti<S3: y=rev(x,.07,.5);g=.88
    elif ti<S4: y=rev(x,.03,.2);g=.88
    else: y=rev(x,.12,.7);g=.86
    put(y/np.abs(y).max(),ti,g,pan)
wn=rng.standard_normal(N);gu=.5+.5*np.sin(2*np.pi*.19*t+1)*np.sin(2*np.pi*.083*t)
wind=(bp(wn,160,420)*(1-gu*.5)+bp(wn,420,900)*gu*1.2)*(.55+.45*np.sin(2*np.pi*.31*t))
add(lp(wn,220),.045*seg(0,DUR-2,1,1));add(wind,.24*seg(0,S3,.5,.2)*(1-.75*seg(st['pov'],S2,.6,.1)),.013);add(wind,.05*seg(S3,S4,1,1),.013);add(wind,.16*seg(st['six'],st['sC4'],.2,.2),.01);add(wind,.05*seg(S5,DUR-5,1,1),.013)
step=lambda:bp(rng.standard_normal(int(.13*SR)),250,2600)*np.hanning(int(.13*SR))
for i in range(int((st['far']-st['beams'])/.31)): put(step(),st['beams']+.1+i*.31,.1+.16*(i*.31>st['run']-.0),(-1)**i*.2)
for i in range(12): put(bp(rng.standard_normal(int(.3*SR)),1500,6000)*np.hanning(int(.3*SR)),st['pov']+.1+i*.36,.05+.012*i,(-1)**i*.3)   # something in the grass
put(step(),mk['clap'],.6);put(puff(.4,900,4500),mk['clap']+.15,.25)
for a in(.6,2.2): put(drip(.8),st['wellO']+a,.3)
put(drip(.75),st['sock']+.9,.35)
for i in range(5): put(step(),st['rush']+.05+i*.25,.35)
put(knock(180,.2),mk['staff'],.7);put(knock(120,.25),mk['staff']+.02,.4)
put(rev(np.sin(2*np.pi*np.cumsum(np.linspace(260,90,int(.35*SR)))/SR)*np.exp(-np.arange(int(.35*SR))/SR*9),1.2,3.0,1400),mk['plop'],.5);put(drip(.6),mk['plop']+.25,.35)
put(squeal(1.1,190),mk['chest'],.07);put(knock(90,.25),mk['chest']+1.2,.35);put(puff(.4,1800,7000),mk['chest']+2.2,.12)
put(squeal(.35,520),mk['dig']-.1,.12);k_=np.arange(int(1.4*SR))/SR;ring=sum(np.sin(2*np.pi*f*k_)*np.exp(-k_*d)*a for f,d,a in((830,5,1),(1370,7,.6),(2210,9,.4),(3150,12,.25)))
for i,(a,g) in enumerate(((0,.4),(.55,.2),(1.15,.1),(1.8,.045))): put(rev(ring,.6+.5*i,2.5,3000-500*i),mk['dig']+a,g,(-1)**i*.3)
for i in range(16): put(step(),st['six']+.1+i*.33,.12,(-1)**i*.3)
for i in range(3): put(drip(.7),st['six']+3+i*.8,.3)
# lamp and stove crackle
for a0,b0,n_ in((S3,S4,60),(S4,S5,110)):
    for i in range(n_): put(click(1500+rng.random()*2500,.02),a0+rng.random()*(b0-a0-.3),.05*rng.random(),rng.random()-.5)
i=0
while S4+.4+i<S5-.3: put(rev(click(2300 if i%2 else 1900,.04),.3,.4),S4+.4+i,.07);i+=1
for i in range(3): put(drip(1),st['fear']+.4+i*.9,.22)
put(drip(1.25),st['drop']+1.3,.3)
for i in range(4): put(rev(knock(150+8*i,.14),.25,.6),mk['knock']+(0,.3,.6,.0)[i]+(1.4 if i==3 else 0)*0,.5 if i<3 else 0)
put(squeal(1.2,230),st['thr']+.1,.06)
for i in range(7): put(drip(1-.04*i),st['thr']+.6+i*.7,.24)
put(bp(rng.standard_normal(int(.35*SR)),200,1500)*np.hanning(int(.35*SR)),mk['hug'],.35)
add(np.sin(2*np.pi*1000*t)*.0+np.tanh(3*np.sin(2*np.pi*100*t))*.5,.018*seg(st['flat'],st['know'],.1,.1))
for i in range(6): put(heart(),st['know']+.3+i*.95,.3)
for i in range(4): put(drip(.85),st['nsm']+.3+i*.85,.3)
P=[(0,.25),(st['run'],.4),(st['far'],.2),(st['dC'],.35),(mk['clap'],.6),(st['wA'],.3),(st['pov'],.35),(S2-.1,1),(S2,.4),(mk['staff'],.55),(st['sB1'],.3),(st['deep'],.4),(S3-.1,.9),(S3,.08),(st['dig'],.35),(st['sC1'],.45),(st['aC1'],.15),(st['ph2'],.2),(st['six'],.5),(st['sC4']-.1,.8),(st['sC4'],.2),(st['trio'],.3),(st['sC6'],.45),(S4-.1,.7),(S4,.05),(st['fear'],.35),(st['gK2'],.25),(st['cry'],.2),(st['gK4'],.25),(st['gK5'],.45),(S5-.1,.95),(S5,.03),(st['nC'],.1),(mk['hug'],.12),(st['flat'],.4),(st['know'],.3),(st['dW'],.2),(st['nsm'],.5),(st['black']-.05,1),(st['black'],.2),(mk['title'],.6),(DUR-.8,.2),(DUR,0)]
I=np.interp(t,[q[0] for q in P],[q[1] for q in P])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a_ for f,r,a_ in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)]);add(np.tanh(dr*1.3),.2*I,.011)
hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)

for a,g in((mk['clap'],.45),(st['deep']+.1,.4),(st['six'],.35),(st['fear'],.35),(st['flat'],.5),(st['nsm']+1.6,.6),(mk['title'],.95)): put(boom(),a,g)
M=np.tanh(M*1.15);M/=np.abs(M).max()/.93;wavfile.write('ep3.wav',SR,(M*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,mk=mk,cues=cues),open('web/tl5.json','w'),ensure_ascii=False)
print('dur',DUR)
