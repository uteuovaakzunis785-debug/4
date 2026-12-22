import json, subprocess, re, os, wave
D=json.load(open('subs.json')); os.makedirs('vo',exist_ok=True)
# сөйлеуші: (piper speaker, length_scale, pitch, ffmpeg extra)
SPK={'ЕРЛАН':(1,1.12,0.86,'highpass=f=70,lowpass=f=7000'),
     'НҰРЛАН':(0,1.05,1.06,'highpass=f=90,volume=0.85'),
     'ГҮЛНАР':(5,1.08,1.0,'highpass=f=100'),
     'АТА':(1,1.3,0.76,'highpass=f=120,lowpass=f=3500,aecho=0.8:0.6:180|420:0.35|0.2')}
last=None; out=[]
for i,l in enumerate(D['lines']):
    m=re.match(r'^([А-ЯӘҒҚҢӨҰҮҺІ]+)(?: \(V\.O\.\))?:\s*(.*)$',l['text'])
    who,txt=(m.group(1),m.group(2)) if m else (last,l['text'])
    last=who
    clean=txt.replace('«','').replace('»','').replace('...',',').replace('…',',').strip().rstrip(',')
    if who=='ЕРЛАН' and 'Суып' in clean: sp=(1,1.15,0.88,'highpass=f=70,lowpass=f=7000')  # жұмсақ
    else: sp=SPK[who]
    raw=f'vo/raw{i:02d}.wav'; fin=f'vo/line{i:02d}.wav'
    subprocess.run(['piper','-m','voices/kk_KZ-issai-high.onnx','-s',str(sp[0]),'--length-scale',str(sp[1]),'--noise-scale','0.6','--noise-w-scale','0.7','--sentence-silence','0.35','-f',raw],input=clean.encode(),check=True,capture_output=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',f'rubberband=pitch={sp[2]}:formant=preserved,{sp[3]},aresample=44100','-ac','1',fin],check=True)
    w=wave.open(fin); dur=w.getnframes()/w.getframerate()
    out.append({'i':i,'who':who,'text':clean,'start':l['start'],'end':l['end'],'dur':round(dur,2),'file':fin})
    print(f"{l['start']:7.1f} {who:7s} {dur:4.1f}s / окно {l['end']-l['start']:4.1f}s  {clean}")
json.dump(out,open('vo.json','w'),ensure_ascii=False,indent=1)
