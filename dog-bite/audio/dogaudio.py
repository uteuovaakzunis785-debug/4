import numpy as np, json, wave
SR=44100; N=45*SR; rng=np.random.default_rng(7)
mus=np.zeros((2,N)); fx=np.zeros((2,N)); vo=np.zeros((2,N)); act=np.zeros(N)
hz=lambda m:440*2**((m-69)/12)
def put(b,t0,s,pan=0,g=1):
    i=int(t0*SR); s=s[:N-i]; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    b[0,i:i+len(s)]+=s*l*g*1.41; b[1,i:i+len(s)]+=s*r*g*1.41
def tone(m,d,v=.3,kind='mar'):
    f=hz(m); t=np.arange(int((d+.5)*SR))/SR; s=np.zeros_like(t)
    H=[(1,1),(4,.4),(10,.1)] if kind=='mar' else [(1,1),(2,.5),(3,.3),(4,.15)]
    for k,a in H: s+=a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(5 if kind=='mar' else 2.2)*(1+k*.3))
    return s*np.minimum(1,t/.003)*v
def bass(m,d,v=.35):
    f=hz(m); t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*3)*np.minimum(1,t/.005)*v
def kick(v=.6):
    t=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*np.cumsum(50+90*np.exp(-t*30))/SR)*np.exp(-t*12)*v
def hat(v=.08):
    n=int(.06*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x*np.exp(-np.arange(n)/SR*70)*v
def snap(v=.25):
    n=int(.15*SR); x=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*30); return x*v
BPM=112; b=60/BPM
C=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]   # C Am F G
def groove(t0,t1,mel=True,drums=True,v=1):
    t=t0; i=0
    while t<t1-1e-6:
        ch=C[(i//4)%4]; beat=i%4
        put(mus,t,bass(ch[0]-24,b*.9),0,v)
        if drums:
            put(mus,t,kick(.5 if beat in(0,2) else 0),0,v); put(mus,t+b/2,hat(),.3,v); put(mus,t,hat(.05),-.3,v)
            if beat in(1,3): put(mus,t,snap(.18),.1,v)
        for k,n in enumerate(ch): 
            if beat in(0,2): put(mus,t+k*.02,tone(n+12,b,.09),(k-1)*.4,v)
        t+=b; i+=1
MEL=[(72,1),(76,.5),(79,.5),(77,1),(76,1),(74,1),(72,.5),(74,.5),(76,2), (72,1),(69,1),(71,1),(72,1),(74,2),(None,2)]
def melody(t0,t1,v=.18):
    t=t0
    while t<t1:
        for n,d in MEL:
            if t>=t1: break
            if n: put(mus,t,tone(n,d*b,v),.2)
            t+=d*b
groove(0,5.9); melody(0,5.9,.16)
# тоқтау + шиеленіс
t=np.arange(int(1.2*SR))/SR; put(mus,9.2,0*t)
groove(8.6,18,mel=False,drums=True,v=.8)
groove(18,25,v=1); melody(18,25,.15)
# дәрігер: жайырақ
for k in range(int(8/(b*2))): ch=C[(k//2)%4]; [put(mus,25+k*b*2+j*.03,tone(n+12,b*2,.08,'pad'),(j-1)*.5) for j,n in enumerate(ch)]; put(mus,25+k*b*2,bass(ch[0]-24,b*1.8,.25))
groove(33,40,mel=False,drums=False,v=.7)
groove(40,44.5,v=1.1); melody(40,44.5,.2)
put(mus,44.5-.01,tone(84,1,.25)); put(mus,44.5,tone(60,1,.2))
mus[:,int(44.6*SR):]*=np.linspace(1,0,N-int(44.6*SR))
# ---- шулар ----
def noise(sec,lo,hi):
    n=int(sec*SR); X=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); X*=((f>lo)&(f<hi)); return np.fft.irfft(X,n)/3
fad=lambda s,a,c:s*np.minimum(1,np.arange(len(s))/SR/a)*np.clip((len(s)/SR-np.arange(len(s))/SR)/c,0,1)
put(fx,0,fad(noise(10,80,1200),1,1)*.06); put(fx,40,fad(noise(5,80,1200),1,1)*.05)
for k in range(9): put(fx,.4+k*.5,noise(.05,300,2500)*np.hanning(int(.05*SR))*.12,-.4)  # қадам
for k in range(10): put(fx,18.2+k*.4,noise(.05,300,2500)*np.hanning(int(.05*SR))*.14,.2)
def bark(t0):
    t=np.arange(int(.22*SR))/SR; f=np.interp(t,[0,.05,.22],[420,700,300]); s=np.sin(2*np.pi*np.cumsum(f)/SR); s=np.tanh(3*(s+.5*np.sin(2*np.pi*np.cumsum(f*2.01)/SR)))
    s+=noise(.22,500,3000)*1.5; put(fx,t0,s*np.sin(np.pi*t/.22)**.5*np.exp(-t*4)*.3,.2)
bark(6.0); bark(6.42); bark(7.9)
put(fx,6.6,noise(.25,100,800)*np.exp(-np.arange(int(.25*SR))/SR*14)*.4)  # тістеу
put(mus,6.55,np.sin(2*np.pi*np.cumsum(np.linspace(1200,200,int(.4*SR)))/SR)*np.linspace(.15,0,int(.4*SR)))  # whoosh
put(fx,10,fad(noise(7.9,1500,9000),.4,.6)*.08)   # су ағыны
put(fx,25,fad(noise(8,80,600),1,1)*.02); put(fx,33,fad(noise(7,80,600),1,1)*.02)
put(fx,29.1,np.sin(2*np.pi*3200*np.arange(int(.15*SR))/SR)*np.exp(-np.arange(int(.15*SR))/SR*30)*.06)
# ---- дауыс ----
for l in json.load(open('vo.json')):
    w=wave.open(f"vo/{l['id']}.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    rms=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=np.clip(x*(.17/rms),-.97,.97)
    put(vo,l['t'],x); i=int(l['t']*SR); act[i:i+len(x)]=1
k=int(.3*SR); env=np.convolve(np.convolve(act,np.ones(k)/k,'same'),np.ones(k)/k,'same'); duck=1-.6*np.clip(env*1.5,0,1)
mix=mus*.55*duck+fx+vo; mix/=np.abs(mix).max()/.9
w=wave.open('dogmix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix.T*32767).astype(np.int16).tobytes()); w.close(); print('ok')
