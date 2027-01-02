m=open('main3.js').read()
def r(s,a,b):
    assert a in s,a[:60];return s.replace(a,b,1)
i=m.index("const SH={");j=m.index("const hnd=M(");k=m.index("let BK=1;");e=m.index("// ================= overlay",k)
tail=m[e:];sc=tail.index("const SC=");sce=tail.index("\n",sc);SCl=tail[sc:sce];tail=tail[:sc]+tail[sce+1:]
m=m[:i]+m[j:k]+SCl+"\n"+open('p4.js').read()+tail
m=m.replace("./tl3.json","./tl4.json").replace("'02:41'","'19:05'")
m=r(m,"txt('1-серия соңы'","txt('2-серия соңы'")
m=r(m,"['morning','enter','back','aF','feet'].includes(n)","t<E.felt.s")
a=m.index(" const f=n=='road'");b=m.index("subs(t)};",a)
m=m[:a]+""" let f=0;for(const q of['street','felt','hide','desk','nbed'])f=Math.max(f,1-ss(0,.3,Math.abs(t-E[q].s)));if(n=='hug')f=1-ss(0,.7,t);if(f>0){X.globalAlpha=f;X.fillStyle='#000';X.fillRect(0,0,W,H);X.globalAlpha=1}
 if(t<4.7){const p=ss(.6,1.1,t)*(1-ss(4.2,4.6,t));X.save();X.globalAlpha=p;X.fillStyle='#ffc83d';X.fillRect(50,112,6,122);txt('ҚҰДЫҚ',74,186,82,'#fff',800,'left');txt('2-серия',77,229,30,'#ffd76a',700,'left',5);X.restore()}
 """+m[b:]
m=m.replace("if(n!='morning'&&dayWin.on)dayWin(false);","").replace("dayWin.on=n=='morning';","")
open('main4.js','w').write(m)

m=open('main4.js').read();m=r(m,'smin,smax,ell','smin,smax,sph,ell');open('main4.js','w').write(m)
