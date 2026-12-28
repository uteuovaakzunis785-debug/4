import json
s=open('main6.js').read();s=s.replace('W=720,H=1280','W=1080,H=1920',1)
s=s.replace("window.jpg=","{const f=SH.refl;SH.refl=t=>{const r=f(t);R.toneMappingExposure=1.9;UP=[0,0,1];LK([0,-.12,-.02],[0,-2,.02],50,t,0);UP=null;return r}}\nwindow.jpg=",1)
open('mcov6.js','w').write(s)
