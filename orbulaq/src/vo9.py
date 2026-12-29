import warnings;warnings.filterwarnings('ignore')
import numpy as np,json
from scipy.io import wavfile
from piper_tts import PiperVoice,SynthesisConfig
v=PiperVoice.load('../tts/kk_KZ-issai-high.onnx')
L=json.load(open('lines.json'))
for n,t in L:
    c=np.concatenate([x.audio_float_array for x in v.synthesize(t,SynthesisConfig(speaker_id=0,length_scale=1.06,noise_scale=.55,noise_w_scale=.6))]);e=np.where(np.abs(c)>.02)[0];c=c[max(0,e[0]-800):e[-1]+2500];c=c/np.abs(c).max()*.9
    wavfile.write(f'vo/{n}.wav',v.config.sample_rate,(c*32767).astype(np.int16));print(n,round(len(c)/v.config.sample_rate,2),end=' ')
