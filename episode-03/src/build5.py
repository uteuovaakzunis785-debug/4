m=open('main4.js').read()
def r(s,a,b):
    assert s.count(a)>=1,a[:60];return s.replace(a,b,1)
i=m.index("const SH={\nhug:");j=m.index("black:null,title:null};",i)
m=m[:i]+"const SH={"+m[j:]
i=m.index("// ================= overlay")
m=m[:i]+open('p5.js').read()+m[i:]
m=m.replace("./tl4.json","./tl5.json")
m=r(m,"txt('2-серия соңы'","txt('3-серия соңы'");m=r(m,"txt('2-серия',77","txt('3-серия',77")
m=r(m,"day=t<E.felt.s","day=t>=E.wide4.s")
m=r(m,"['street','felt','hide','desk','nbed']","['wellO','chest','wide4','emp']");m=r(m,"if(n=='hug')f=1-ss(0,.7,t)","if(n=='beams')f=1-ss(0,.7,t)")
m=m.replace("t<4.7","t<4.35").replace("ss(4.2,4.6,t)","ss(3.9,4.3,t)")
m=r(m,'cam.fov=f;','cam.fov=2*Math.atan(Math.tan(f*Math.PI/360)*FK)*180/Math.PI;');m=r(m,'let UP=null;','let UP=null,FK=1;')
open('main5.js','w').write(m)
