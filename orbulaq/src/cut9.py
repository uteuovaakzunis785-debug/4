# narrator recording -> one file per shot; third value: when each subtitle piece starts
import numpy as np,json
from scipy.io import wavfile
CUT=dict(hook=(0,3.1,[0,1.34,2.34]),march=(4.24,6.1,[4.26]),erd=(6.52,10.52,[6.54,7.68,8.64,9.66]),jan=(10.84,12.82,[10.86,11.5]),six=(13.1,15.14,[13.12,14.14]),gorge=(15.44,18.7,[15.46,17.0,17.78]),wall=(19.02,22.13,[19.04,19.74,20.56,21.62]),hide=(22.48,26.03,[22.5,23.2,24.36,25.4]),enter=(26.32,27.82,[26.34,27.3]),fire=(28.12,30.2,[28.14,28.95]),charge=(30.36,32.76,[30.38,31.24,32.18]),jam=(32.96,35.38,[32.98,33.74,34.42]),zhal=(35.56,39.76,[35.58,36.58,37.84,38.88]),back=(40.0,42.16,[40.02,41.32]),win=(42.38,45.76,[42.4,43.76,44.86]),ask=(46.0,50.8,[46.02,47.54,48.52,49.6]))
s,x=wavfile.read('../rec9/v.wav');x=x/32768;P={}
for n,(a,b,p) in CUT.items():
    y=x[int(a*s):int(b*s)].copy();k=int(.012*s);y[:k]*=np.linspace(0,1,k);y[-3*k:]*=np.linspace(1,0,3*k)
    wavfile.write(f'vo/{n}_rec.wav',s,(y*32767).astype(np.int16));P[n]=[round(q-a,3) for q in p]
json.dump(P,open('pieces.json','w'))
