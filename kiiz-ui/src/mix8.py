import numpy as np,json,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,lfilter,resample_poly
SR=44100;rng=np.random.default_rng(4)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,fs=SR,output='sos'),x)
# (shot, shortest length, text, cut in the narrator's file)
LN=[('hook',4.8,'Бір шеге|қақпай,|қалай үй тігуге|болады?',(.08,3.0)),('place',4.4,'Алдымен тегіс|әрі құрғақ жер|таңдаймыз.',(3.42,6.18)),('door',3.0,'Есігін орнатып,',(6.3,7.34)),('ker',5.8,'керегені|дөңгелете жаямыз.',(7.42,9.2)),('tang',4.4,'Қанаттарын|таңғышпен|мықтап байлаймыз.',(9.38,12.08)),('bas',4.6,'Басын басқұрмен|айналдыра|орап шығамыз.',(12.18,14.8)),('shan0',3.4,'Енді ең қасиетті|бөлігі, шаңырақ!',(14.9,17.82)),('shan',4.6,'Оны бақанмен|көтереміз.',(17.92,19.62)),('uyk1',3.8,'Уықтың бір ұшын|шаңыраққа сұғып,',(19.75,21.68)),('uyk',4.6,'екінші ұшын|керегеге байлаймыз.',(21.78,23.85)),('ske',2.2,'Сүйегі дайын!',(23.94,25.05)),('shi',4.6,'Сыртынан ши|тұтамыз.',(25.17,26.62)),('tuy',4.0,'Керегені|туырлықпен,',(26.72,28.16)),('uz',4.0,'уықты үзікпен|жабамыз.',(28.22,30.0)),('tun',3.6,'Төбесіне|түндік жабамыз.',(30.12,31.7)),('ins',4.2,'Жарық та, түтін де|осы жерден өтеді.',(31.82,34.32)),('rope',4.4,'Соңында арқанмен|белдеулеп байлаймыз.',(34.48,37.4)),('wind',3.0,'Енді жел соқса да,|мызғымайды!',(37.5,39.8)),('fin',2.4,'Міне, үй дайын!',(39.94,41.3)),('camel',3.6,'Көшкенде жинап,|түйеге артып аласың.',(41.45,44.1)),('ask',4.8,'Ал сен киіз үйде|қонып көрдің бе?|Комментке жаз!',(44.29,47.3))]
sr,Y=wavfile.read('../rec8/y1.wav');Y=sosfilt(butter(2,75,'high',fs=sr,output='sos'),Y/32768);assert sr==SR
T=0;cues=[];shots=[];A=[]
for n,mn,tx,(a,b) in LN:
    x=Y[int(a*SR):int(b*SR)].copy();q=int(.012*SR);x[:q]*=np.linspace(0,1,q);x[-3*q:]*=np.linspace(1,0,3*q);A.append(x);d=len(x)/SR
    shots.append([n,round(T,3)]);t0=T+(.3 if n in('hook','tang','bas','ask','rope') else .15);P=tx.split('|');w=np.array([len(p)+(3 if p[-1] in ',.!?' else 1) for p in P],float);w=np.r_[0,np.cumsum(w)/w.sum()]
    cues.append(dict(id=n,t=round(t0,3),d=round(d,3),p=[[p,round(t0+d*w[k],3),round(t0+d*w[k+1]+(.3 if k==len(P)-1 else 0),3)] for k,p in enumerate(P)]));T+=max(mn,d+.35)
DUR=round(T,2);N=int(SR*DUR)+1;t=np.arange(N)/SR;M=np.zeros((N,2));V=np.zeros(N);st=dict(shots);en={shots[i][0]:(shots[i+1][1] if i+1<len(shots) else DUR) for i in range(len(shots))}
def put(x,a,g=1,pan=0):
    i=int(max(0,a)*SR);x=x[:max(0,N-i)];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
nm=lambda y:y/np.abs(y).max()
def pluck(f,d=1.1,b=.5,br=5200):
    n=int(d*SR);p=int(SR/f);a=np.zeros(p+2);a[0]=1;a[p]=-b*.994;a[p+1]=-(1-b)*.994;return nm(lfilter([1],a,np.r_[lp(rng.standard_normal(p),br),np.zeros(n)])[:n])*np.linspace(1,0,n)**.5
# music: own two-string gallop
nf=lambda s:440*2**((s-69)/12);C={s:pluck(nf(s)) for s in range(45,90)};B=60/112
mel=[69,69,72,74,72,69,67,69, 64,67,69,72,69,67,64,62, 69,72,74,76,74,72,69,72, 67,69,67,64,62,64,57,57, 74,74,76,79,76,74,72,74, 69,72,74,72,69,67,64,67, 62,64,67,69,72,69,67,64, 62,64,62,59,57,57,57,57]
dr=[57,57,57,57,52,52,52,52,57,57,57,57,50,50,57,57]*2
k=0;x=0.
while x<DUR-1.6:
    m=mel[k%64];d=dr[(k//4)%32]
    for o,g in((0,1),(.5,.55),(.75,.7)): put(C[m],x+o*B,.10*g,.12);put(C[d],x+o*B,.075*g,-.12)
    n=int(.12*SR);q=np.arange(n)/SR;put(np.sin(2*np.pi*(95*q-180*q*q))*np.exp(-q*26),x,.20 if k%2==0 else .10);put(bp(rng.standard_normal(int(.05*SR)),3000,9000)*np.exp(-np.arange(int(.05*SR))/SR*80),x+.5*B,.05)
    x+=B;k+=1
for s in(57,69,76): put(pluck(nf(s),1.8),x,.14)
# effects
kn=lambda f=140,d=.14:np.sin(2*np.pi*f*np.arange(int(d*SR))/SR)*np.exp(-np.arange(int(d*SR))/SR*30)+.5*bp(rng.standard_normal(int(d*SR)),300,2200)*np.exp(-np.arange(int(d*SR))/SR*55)
wh=lambda d,a=300,b=2600:nm(bp(rng.standard_normal(int(d*SR)),a,b))*np.hanning(int(d*SR))
put(wh(.9),st['hook']+1.9,.16)
for i in range(9): put(kn(120+40*(i%4)),st['hook']+2.0+i*.17,.22,rng.random()-.5)
for i in range(4): put(wh(.22,200,1400),st['place']+.4+i*.55,.12)
put(kn(80,.25),st['door']+1.45,.5)
for i in range(16): put(kn(420+60*(i%5),.05),st['ker']+.15+i*(en['ker']-st['ker']-.5)/16,.12,rng.random()-.5)
for i in range(6): put(wh(.32,900,5000),st['tang']+.35+i*.58,.09)
put(wh(en['bas']-st['bas']-.4,500,3000),st['bas']+.2,.07)
put(wh(1.2,150,900),st['shan']+.2,.2);put(kn(90,.25),en['shan']-.7,.4)
put(kn(300,.08),st['uyk1']+2.1,.35)
for i in range(22): put(kn(250+30*(i%6),.07),st['uyk']+.25+i*(en['uyk']-st['uyk']-.8)/22,.15,rng.random()-.5)
for n in('shi','tuy','uz','tun'): put(wh(en[n]-st[n]-.3,250,1900),st[n]+.1,.11)
for i in range(6): put(wh(.32,900,4500),st['rope']+.3+i*.62,.09)
w=nm(bp(rng.standard_normal(N),250,900))*(.6+.4*np.sin(2*np.pi*.7*t))*np.clip((t-st['wind'])/.3,0,1)*np.clip((en['wind']-t)/.4,0,1);put(w,0,.22)
for i in range(4): put(np.sin(2*np.pi*np.cumsum(780+300*np.arange(int(.1*SR))/SR*(i+1))/SR)*np.hanning(int(.1*SR)),st['fin']+.15+i*.09,.12)
def bird(a):
    for j in range(4): n=int(.08*SR);q=np.arange(n)/SR;put(np.sin(2*np.pi*(3100*q+(5000-2600*j)*q*q))*np.hanning(n),a+j*.12,.025,rng.random()*1.4-.7)
for a in np.arange(1,DUR-3,5.3): bird(a+rng.random())
D=np.zeros(N)
for c,x in zip(cues,A):
    i=int(c['t']*SR);V[i:i+len(x)]+=x*np.sqrt(.02/np.mean(x[np.abs(x)>.02]**2));D=np.maximum(D,np.clip((t-c['t']+.12)/.15,0,1)*np.clip((c['t']+c['d']+.2-t)/.3,0,1))
o=M*(1-.5*D)[:,None]*np.clip((DUR-t)/.6,0,1)[:,None]*.9+V[:,None]*1.25;o=np.tanh(o*1.1);o*=.93/np.abs(o).max();wavfile.write('y.wav',SR,(o*32767).astype(np.int16))
json.dump(dict(dur=DUR,shots=shots,cues=cues),open('tl8.json','w'),ensure_ascii=False);print('\ndur',DUR,shots)
