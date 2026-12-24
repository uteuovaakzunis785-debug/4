m=open('main4.js').read();assert 'W=720,H=1280' in m
m=m.replace('W=720,H=1280','W=1080,H=1920')
i=m.index("// ================= overlay")
m=m[:i]+"""SH.hA=t=>{HM(t);aH(t,{open:1.35,brow:.75,worry:.9,mouth:.14,gx:.75,gy:.05},false);A.g.position.x=-.24;gH(t,-1.15,{pitch:.1,open:1.3,gx:.05,gy:-.25,smile:.25});G.g.position.set(.56,.3,-1.15);hGl.position.set(.2,2.6,.6);hGl.target.position.set(.48,1.6,-1.15);hGl.intensity=17;lap.visible=lamp.visible=knob.visible=false;hSc.intensity=4.5;LK([.05,1.62,2.85],[.09,1.76,0],58,t,0);return H_};
"""+m[i:]
open('mc4.js','w').write(m)
