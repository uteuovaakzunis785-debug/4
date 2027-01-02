m=open('main5.js').read()
def r(s,a,b,n=1):
    assert s.count(a)>=1,a[:60];return s.replace(a,b,n)
i=m.rindex("// ================= overlay")
p6=open('p6.js').read().rstrip();assert p6.endswith('}')
m=m[:i]+p6[:-1]+open('p7.js').read()+'}\n'+m[i:]
m=r(m,"import TL from './tl5.json';","import TL from './tl7.json';import {Reflector} from 'three/examples/jsm/objects/Reflector.js';")
m=r(m,"txt('3-серия соңы',0,66,34,'#ffd76a',700)","txt('СОҢЫ',0,92,64,'#ffd76a',800)")
a=m.index("X.globalAlpha=ss(1.8,2.3,u);X.fillStyle='#d8324a'");b=m.index("X.restore()",a);m=m[:a]+m[b:]
m=r(m,"txt('3-серия',77,229,30,'#ffd76a',700,'left',5)","txt('5-серия. Жауап',77,229,30,'#ffd76a',700,'left',5)")
m=r(m,"day=t>=E.wide4.s","day=t>=E.haul.s&&t<E.slp.s")
m=r(m,"['wellO','chest','wide4','emp']","['rope','dec1','haul','win','slp']");m=r(m,"if(n=='beams')f=","if(n=='st1')f=")
m=r(m," subs(t)};"," if(n=='win'){const u=t-E.win.s;X.globalAlpha=ss(.5,1,u)*(1-ss(3.7,4.2,u));txt('Бір айдан кейін',360,1010,46,'#fff',700);X.globalAlpha=1}\n subs(t)};")
open('main7.js','w').write(m)
