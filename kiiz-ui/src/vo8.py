import warnings;warnings.filterwarnings('ignore')
import numpy as np
from scipy.io import wavfile
from piper_tts import PiperVoice,SynthesisConfig
v=PiperVoice.load('../tts/kk_KZ-issai-high.onnx')
L=['Бір шеге қақпай, қалай үй тігуге болады?','Алдымен тегіс әрі құрғақ жер таңдаймыз.','Есігін орнатып, керегені дөңгелете жаямыз.','Қанаттарын таңғышпен мықтап байлаймыз.','Басын басқұрмен айналдыра орап шығамыз.','Енді ең қасиетті бөлігі, шаңырақ! Оны бақанмен көтереміз.','Уықтың бір ұшын шаңыраққа сұғып, екінші ұшын керегеге байлаймыз.','Сүйегі дайын! Сыртынан ши тұтамыз.','Керегені туырлықпен, уықты үзікпен жабамыз.','Төбесіне түндік жабамыз. Жарық та, түтін де осы жерден өтеді.','Соңында арқанмен белдеулеп байлаймыз. Енді жел соқса да, мызғымайды!','Міне, үй дайын! Көшкенде жинап, түйеге артып аласың.','Ал сен киіз үйде қонып көрдің бе? Комментке жаз!']
for i,t in enumerate(L):
    c=np.concatenate([x.audio_float_array for x in v.synthesize(t,SynthesisConfig(speaker_id=0,length_scale=1.0,noise_scale=.55,noise_w_scale=.6))]);e=np.where(np.abs(c)>.02)[0];c=c[max(0,e[0]-800):e[-1]+2500];c=c/np.abs(c).max()*.9
    wavfile.write(f'vo/l{i+1}.wav',v.config.sample_rate,(c*32767).astype(np.int16));print(i+1,round(len(c)/v.config.sample_rate,2),end=' ')
