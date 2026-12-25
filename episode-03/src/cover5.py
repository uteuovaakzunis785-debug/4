s=open('main5.js').read();s=s.replace('W=720,H=1280','W=1080,H=1920',1)
s=s.replace("window.jpg=","{const f=SH.nsm;SH.nsm=t=>{const r=f(t);nh.intensity=.75;nD5.intensity=5;LK([.74,1.12,.95],[.4,1.13,3.1],52,t,0);return r}}\nwindow.jpg=",1)
open('mcov5.js','w').write(s)
