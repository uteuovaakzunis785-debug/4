m=open('main5.js').read()
def r(s,a,b,n=1):
    assert s.count(a)>=1,a[:60];return s.replace(a,b,n)
i=m.rindex("// ================= overlay")
m=m[:i]+open('p6.js').read()+m[i:]
m=r(m,"./tl5.json","./tl6.json")
m=r(m,"txt('3-серия соңы'","txt('4-серия соңы'");m=r(m,"txt('3-серия',77","txt('4-серия',77")
m=r(m,"day=t>=E.wide4.s","day=t<E.seek.s")
m=r(m,"['wellO','chest','wide4','emp']","['seek','win','flr']");m=r(m,"if(n=='beams')f=","if(n=='eat')f=")
m=r(m,"X.drawImage(R.domElement,0,0);","const vis=t>=E.win.s&&t<E.flr.s||n=='tpB';if(vis)X.filter='saturate(.62) contrast(1.06)';X.drawImage(R.domElement,0,0);X.filter='none';")
open('main6.js','w').write(m)
