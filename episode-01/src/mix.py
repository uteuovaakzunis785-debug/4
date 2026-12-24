import numpy as np,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample
SR=44100;DUR=61.5;N=int(SR*DUR);rng=np.random.default_rng(4)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def load(n,pitch=1):
    sr,a=wavfile.read(f'vo/{n}.wav');return resample(a/32768,int(len(a)*2/pitch))
def ir(d,c):
    n=int(SR*d);return lp(rng.standard_normal(n)*np.exp(-np.arange(n)/n*6.5),c)/22
def rev(x,wet,d=1.6,c=3500):
    y=np.concatenate([x,np.zeros(int(SR*d))]);return y+wet*fftconvolve(y,ir(d,c))[:len(y)]
M=np.zeros((N,2))
def put(x,t,g=1,pan=0):
    i=int(t*SR);x=x[:N-i];M[i:i+len(x),0]+=x*g*min(1,1-pan);M[i:i+len(x),1]+=x*g*min(1,1+pan)
def phone(x):
    y=bp(x,350,3300,3);y=np.tanh(y*2.2)*.6;return y/np.abs(y).max()*.75
t=np.arange(N)/SR
cues=[]
def cue(id,who,txt,t0,x,sub=None):
    e=[float(np.sqrt((x[int(i*SR/30):int((i+1)*SR/30)]**2).mean())) for i in range(int(len(x)/SR*30))]
    m=max(e);cues.append(dict(id=id,who=who,text=txt,t=t0,d=len(x)/SR,env=[round(v/m,3) for v in e]))
# announcer: noisy then cleaned
a=load('ann_0');T0=.7;n=len(a);nz=rng.standard_normal(n)*.09+.05*np.sign(np.sin(2*np.pi*50*np.arange(n)/SR))
f=np.clip((np.arange(n)/SR-1.9)/.25,0,1);ap=phone(a)*.8*(1-f)+a*f*.8+nz*(1-f);put(ap,T0,.62);cue('ann','ann','Кешкі жаңалықтар.|Бүгін түнде далада|қатты жел болады.',T0,a)
# grandma
for id,f_,t0,txt in[('g1','g1_2',18.0,'Айсұлу...'),('g2','g2_2',20.0,'Айсұлу...'),('g3','g3_0',22.0,'Үйге қайт, күнім.')]:
    x=load(f_,.93);k=np.arange(len(x));x=np.interp(k+55*np.sin(2*np.pi*5.2*k/SR),k,x)
    air=bp(rng.standard_normal(len(x)),2000,7000)*np.abs(lp(np.abs(x),12))*1.6
    y=x+air;y=lp(y,7500);y/=np.abs(y).max();put(rev(y,.35,2.2,2600),t0,.85);cue(id,'g',txt,t0,x)
D=[('d1','d1_1',32.0,'Айсұлу?'),('d2','d2_0',33.0,'Бұл Дәурен ғой.'),('d3','d3_0',34.7,'Мен саған қалай|айтарымды білмей отыр едім.')]
for id,f_,t0,txt in D: x=load(f_,.97);put(phone(x),t0,.8);cue(id,'d',txt,t0,x)
for id,f_,t0,txt in[('a1','a1_1',37.6,'Не болды?'),('a2','a2_2',38.6,'Әжем қайда?'),('a3','a3_2',40.0,'Жаңа ғана маған|хабарлама жіберді.')]:
    x=load(f_,1.03);put(rev(x,.1,.5),t0,.85);cue(id,'a',txt,t0,x)
for id,f_,t0,txt in[('d4','d4_2',46.9,'Әжеңнің телефоны|үш күннен бері менде.'),('d5','d5_0',50.5,'Ол кісі жоғалып кетті.')]:
    x=load(f_,.97);put(rev(x,.16,.8),t0,.9);cue(id,'d',txt,t0,x)
x=load('tag_0',.88);x=np.concatenate([x,np.zeros(20000)]);y=x+bp(rng.standard_normal(len(x)),1500,6000)*np.abs(lp(np.abs(x),12))*3
y/=np.abs(y).max();put(rev(y,.9,3,2500),55.6,.8);cue('tag','g','Үйге қайт...',55.6,x)
def seg(t0,t1,fi=.3,fo=.3): return np.clip((t-t0)/fi,0,1)*np.clip((t1-t)/fo,0,1)
def add(x,g=1,w=0):
    M[:,0]+=x*g;M[:,1]+=np.roll(x,int(w*SR))*g
wn=rng.standard_normal(N)
add(lp(wn,260),.05*seg(0,57.5,1,1),.013)                       # room tone
# wind inside the message
lo,md,hi=bp(wn,180,420),bp(wn,420,800),bp(wn,800,1300);g=.5+.5*np.sin(2*np.pi*.23*t+1)*np.sin(2*np.pi*.11*t)
w=(lo*(1-g*.5)+md*g*1.3+hi*g**3*1.2)*(.55+.45*np.sin(2*np.pi*.37*t))
add(w,.42*seg(12.7,24.2,.9,.5)*np.where(t>17.8,.45,1),.009)
add(w,.22*seg(46.1,52.5,.2,.2),.02);add(w,.35*seg(54.8,58.5,.8,1.5),.012)
def drip(p=1):
    k=np.arange(int(.12*SR))/SR;return rev(np.sin(2*np.pi*(900*p*k+3200*p*k**2))*np.exp(-k*45),1.6,2,5000)
for a_,p in[(14.7,1),(15.9,.93),(17.0,1.05),(19.3,.9),(21.4,1),(55.0,.9)]: put(drip(p),a_,.55,.15)
def buzz(d):
    k=np.arange(int(d*SR))/SR;return (np.tanh(3*np.sin(2*np.pi*155*k))*.5+bp(rng.standard_normal(len(k)),500,2500)*.5*(np.sin(2*np.pi*31*k)>0))*np.clip(k/.03,0,1)*np.clip((d-k)/.05,0,1)
for a_ in(7.0,8.3,9.4): put(lp(buzz(.8),2500),a_,.3)
def click(f=1800,d=.03):
    k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*k)*np.exp(-k*180)+rng.standard_normal(len(k))*.3*np.exp(-k*300)
for a_ in(2.55,5.5,5.75,6.4,12.4,26.1,31.55): put(click(),a_,.3)
def tone(d):
    k=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*425*k)*np.clip(k/.01,0,1)*np.clip((d-k)/.01,0,1)
for a_ in(27.0,30.1): put(tone(1.0),a_,.22)
# phone line hiss
add(bp(wn,500,3000),.02*seg(31.6,46.1,.02,.02))
# score: drone with intensity curve; cut in the long silence
I=np.interp(t,[0,4,7,12,17,24,26,31.9,33,37,42,42.4,46.2,50,52,55.4,55.5,57.5,60,61.5],[.25,.35,.3,.35,.6,.7,.15,.12,.4,.6,.75,0,.0,.45,.9,.8,.25,1,.5,0])
dr=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*r*t))*a for f,r,a in[(49,.07,.5),(51.8,.05,.4),(98,.09,.22),(103.8,.06,.2),(147,.04,.08),(155.6,.03,.08)])
add(np.tanh(dr*1.3),.2*I,.011)
hs=sum(np.sin(2*np.pi*f*t+5*np.sin(2*np.pi*.3*t+f)) for f in(1244,1318,1397,1480))/4;add(lp(hs,3000),.035*np.clip(I-.45,0,1)*2,.017)
def heart():
    k=np.arange(int(.22*SR))/SR;b=np.sin(2*np.pi*(62*k-60*k**2))*np.exp(-k*17);return np.concatenate([b,b*.7])
for i in range(4): put(heart(),42.7+i*.95,.45)
for i in range(3): put(heart(),52.8+i*.75,.6)
def boom():
    k=np.arange(int(2.5*SR))/SR;return np.tanh(2*np.sin(2*np.pi*(38*k+18*(1-np.exp(-k*6))/6*3)))*np.exp(-k*1.7)+lp(rng.standard_normal(len(k)),900)*np.exp(-k*7)*.6
for a_,g_ in((.05,.4),(52.35,.75),(57.45,.85)): put(boom(),a_,g_)
r=rng.standard_normal(int(1.0*SR))*np.linspace(0,1,int(SR))**3;put(bp(r,400,5000),51.35,.3)
M*=np.clip((DUR-t)/1,0,1)[:,None];M=np.tanh(M*1.15);M/=np.abs(M).max()/.93
wavfile.write('mix.wav',SR,(M*32767).astype(np.int16))
pk=[round(float(np.abs(a[i:i+220]).max()),3) for i in range(0,len(a),220)]
json.dump(dict(dur=DUR,cues=cues,annPeaks=pk),open('web/tl.json','w'),ensure_ascii=False)
for c in cues: print(c['id'],round(c['t'],2),round(c['t']+c['d'],2))
