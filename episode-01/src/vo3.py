import warnings;warnings.filterwarnings('ignore')
import numpy as np,json
from scipy.io import wavfile
from piper_tts import PiperVoice,SynthesisConfig
def f0(c,sr):
    o=[]
    for i in range(0,len(c)-2048,1024):
        w=c[i:i+2048]
        if np.sqrt((w**2).mean())<.15*np.abs(c).max()*.5: continue
        a=np.correlate(w,w,'full')[2047:];lo,hi=sr//400,sr//70;k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:o.append(sr/k)
    return round(float(np.median(o))) if o else 0
for w in 'agd':
    sr,x=wavfile.read(f'rec/{w}.wav');print('rec',w,f0(x/32768,sr))
v=PiperVoice.load('tts/kk_KZ-issai-high.onnx')
L=[('d1',0,1.08,"Даланы түгел қарадық."),('d2',0,1.08,"Аяқ киімі есіктің алдында тұр."),('d3',0,1.12,"Пальтосы ілулі."),('d4',0,1.18,"Жалаңаяқ шығып кеткен."),
('a1',4,1.03,"Терезені неге жапқан?"),('d5',0,1.15,"Мұнда бәрі жабады."),('a2',4,1.05,"Неге?"),
('d6',0,1.12,"Маған бір уәде бер."),('d7',0,1.15,"Түнде біреу атыңды атап шақырса, үндеме."),('d8',0,1.2,"Кім болса да."),
('a3',4,1.03,"Әжем де бала кезімде осылай қорқытатын."),('d9',0,1.22,"Ол сені қорқытқан жоқ."),
('g2',5,1.35,"Айсұлу, тоңып кеттім."),('g3',5,1.35,"Есікті ашшы."),('a4',4,1.2,"Әже?"),('g4',5,1.5,"Бір."),
('g5',5,1.3,"Тұрдың ба, күнім?"),('g6',5,1.35,"Кел. Шай ішейік.")]
for i,s,l,t in L:
  for k in range(3):
    c=np.concatenate([x.audio_float_array for x in v.synthesize(t,SynthesisConfig(speaker_id=s,length_scale=l,noise_scale=.6,noise_w_scale=.7))])
    e=np.where(np.abs(c)>.02)[0];c=c[max(0,e[0]-800):e[-1]+2500];c=c/np.abs(c).max()*.9
    wavfile.write(f'vo3/{i}_{k}.wav',22050,(c*32767).astype(np.int16))
  print(i,round(len(c)/22050,2),f0(c,22050))
json.dump({i:t for i,_,_,t in L},open('vo3/t.json','w'))
