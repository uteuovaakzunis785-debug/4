import warnings;warnings.filterwarnings('ignore')
import numpy as np,json
from scipy.io import wavfile
from piper_tts import PiperVoice,SynthesisConfig
v=PiperVoice.load('tts/kk_KZ-issai-high.onnx'); sr=22050
L=[ # id, speaker, length_scale, text
('ann',1,1.05,"Кешкі жаңалықтар. Бүгін түнде далада қатты жел болады."),
('g1',5,1.45,"Айсұлу."),('g2',5,1.55,"Айсұлу."),('g3',5,1.45,"Үйге қайт, күнім."),
('d1',0,1.05,"Айсұлу?"),('d2',0,1.0,"Бұл Дәурен ғой."),('d3',0,1.12,"Мен саған қалай айтарымды білмей отыр едім."),
('a1',4,1.0,"Не болды?"),('a2',4,1.0,"Әжем қайда?"),('a3',4,1.0,"Жаңа ғана маған хабарлама жіберді."),
('d4',0,1.15,"Әжеңнің телефоны үш күннен бері менде."),('d5',0,1.25,"Ол кісі жоғалып кетті."),
('tag',5,1.6,"Үйге қайт.")]
for i,s,l,t in L:
  for k in range(3):
    c=np.concatenate([x.audio_float_array for x in v.synthesize(t,SynthesisConfig(speaker_id=s,length_scale=l,noise_scale=.6,noise_w_scale=.7))])
    e=np.where(np.abs(c)>.02)[0]; c=c[max(0,e[0]-800):e[-1]+2500]; c=c/np.abs(c).max()*.9
    wavfile.write(f'vo/{i}_{k}.wav',sr,(c*32767).astype(np.int16))
json.dump({i:t for i,_,_,t in L},open('vo/t.json','w'))
