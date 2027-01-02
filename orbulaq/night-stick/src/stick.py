import re
s=open('new9.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# ---- white figures with a dark contour
r("const mkHero=o=>{","""const WHm=new T.MeshStandardMaterial({color:0xf6f6fa,roughness:.55,emissive:0xffffff,emissiveIntensity:.10}),OLm=new T.MeshBasicMaterial({color:0x040408,side:1}),sU=new T.SphereGeometry(1,28,20),cU=new T.CylinderGeometry(1,1,1,24,1,true),YY=V(0,1,0);
class Limb{constructor(par,r,n=3,ol=.026){this.r=r;this.ol=ol;const k=(g,m)=>{const q=new T.Mesh(g,m);q.castShadow=m==WHm;q.receiveShadow=m==WHm;q.frustumCulled=false;par.add(q);return q};this.s=[...Array(n)].map(()=>[k(sU,WHm),k(sU,OLm)]);this.c=[...Array(n-1)].map(()=>[k(cU,WHm),k(cU,OLm)])}
 set(...P){P.forEach((p,i)=>this.s[i].forEach((m,j)=>{m.position.copy(p);m.scale.setScalar(this.r+j*this.ol)}));for(let i=0;i<P.length-1;i++){const d=P[i+1].clone().sub(P[i]),L=d.length()||1e-3;this.c[i].forEach((m,j)=>{m.position.copy(P[i]).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(YY,d.clone().divideScalar(L));m.scale.set(this.r+j*this.ol,L,this.r+j*this.ol)})}}}
const bendAt=(a,b,L,hint)=>{const d=b.clone().sub(a),q=Math.min(d.length(),L*1.98),h=Math.sqrt(Math.max(0,L*L-q*q/4)),n=d.clone().normalize(),k=hint.clone().addScaledVector(n,-hint.dot(n)).normalize();return a.clone().addScaledVector(d,.5).addScaledVector(k,h)};
const mkHero=o=>{""")
r("c=ch.g;G.add(c);","c=ch.g;G.add(c);const bh=new T.Group();bh.visible=false;[...ch.h.children].forEach(q=>bh.add(q));ch.h.add(bh);")
r("if(o.beard){","if(0){")
i=s.index("const av=M(");j=s.index("}\n",i);s=s[:j]+";av.visible=false"+s[j:]
r("let cp=null;","const bn=new T.Group();bn.visible=false;[...c.children].forEach(q=>{if(q!==ch.H)bn.add(q)});c.add(bn);{const m=new T.Mesh(sU,WHm),q=new T.Mesh(sU,OLm);m.castShadow=true;m.scale.setScalar(.47);q.scale.setScalar(.50);m.position.y=q.position.y=-.01;ch.h.add(m,q)}const LT=new Limb(c,.135,2),LA=[new Limb(c,.095),new Limb(c,.095)],LL=[new Limb(G,.108,4),new Limb(G,.108,4)];if(o.band){const q=M(new T.TorusGeometry(.475,.045,10,40),mt(o.band,.8),[0,.13,0],ch.h);q.rotation.x=PI/2;q.scale.z=1.7}{const q=M(new T.TorusGeometry(.135,.05,10,32),mt(o.jacket,.8),[0,.2,0],c);q.rotation.x=PI/2;q.scale.z=1.5}let cp=null;")
r("tt.set(hp,md,f.clone().add(V(0,.3,0)),.17,.155,.12);b.position.copy(f);","tt.m.visible=b.visible=false;{const a0=V(s*.07,.93-sq*.42,0),an=f.clone().add(V(0,.11,0));LL[i].set(a0,bendAt(a0,an,ride?.62:.44,ride?V(s*.8,.35,1):V(s*.12,0,1)),an,an.clone().add(V(0,-.005,.17)))}")
i=s.index("for(const k in wp){wp[k].visible");
s=s[:i]+"LT.set(V(0,.06,0),V(0,1.0,0));[0,1].forEach(i=>{const a=V(i?.10:-.10,.97,.0),b=ch.arm[i].hand.position;LA[i].set(a,bendAt(a,b,.56,V(i?.7:-.7,-.8,-.25)),b)});"+s[i:]
# ---- crowds: same figure, contour made of inside-out shells
i=s.index("const body=(o,y)=>{");j=s.index(" if(o.torch)L.push",i)
s=s[:i]+"""const seg=(a,b,r,leg)=>{const A=V(...a),B=V(...b),d=B.clone().sub(A),L=d.length(),m=(x)=>new T.Matrix4().compose(A.clone().addScaledVector(d,.5),new T.Quaternion().setFromUnitVectors(YY,d.clone().normalize()),V(1,1,1)),g=q=>new T.CapsuleGeometry(q,L,4,9);return[{g:g(r),c:0xf6f6fa,m:m(),leg},{g:g(r+.024),c:0x040408,m:m(),inv:1,leg}]};
const body=(o,y)=>{const W_=0xf6f6fa,L=[{g:sG(.252,18,13),c:W_,m:mx(0,y+.88,0)},{g:sG(.277,18,13),c:0x040408,m:mx(0,y+.88,0),inv:1},{g:new T.TorusGeometry(.25,.032,6,20),c:o.a,m:mx(0,y+.945,0,PI/2,0,0,1,1,1.7)},...seg([0,y+.0,0],[0,y+.52,0],.085)];
 for(const s of[-1,1]){const h=s>0?[.32,y+.25,.36]:(o.gun?[.12,y+.40,.62]:[-.14,y+.2,.42]),e=[s*.34,y+.2,.06];L.push(...seg([s*.06,y+.5,0],e,.06),...seg(e,h,.06));if(y>1)L.push(...seg([s*.05,y+.0,0],[s*.46,y-.16,.24],.07),...seg([s*.46,y-.16,.24],[s*.48,y-.66,.06],.07),...seg([s*.48,y-.68,.06],[s*.48,y-.68,.18],.07))}
 L.push({g:cG(.1,.1,.09,12),c:o.a,m:mx(0,y+.12,0)});
 if(o.quiv){L.push({g:cG(.07,.055,.5,9),c:0x6b3a20,m:mx(-.05,y+.3,-.2,.25,0,.5)});for(let i=0;i<4;i++)L.push({g:cG(.022,.012,.08,4),c:0xf2ede2,m:mx(-.2+i*.03,y+.62+.02*i,-.29,.25,0,.5)});L.push({g:new T.TorusGeometry(.42,.02,5,16,PI*.95),c:0x7a4a26,m:mx(.33,y+.25,.36,0,PI/2,-PI/2+.05)})}
 if(o.sab)L.push({g:rbox(.02,.85,.07,.008,1),c:0xd4dae2,m:mx(.32,y+.68,.5,.35)});
 if(o.ban)L.push({g:cG(.022,.022,3.4,6),c:0x7a4a26,m:mx(.32,y+1.0,.36)},{g:cG(0,.05,.26,6),c:0xc8d0d8,m:mx(.32,y+2.83,.36)},{g:rbox(.02,.5,.75,.008,1),c:o.t2||o.a,m:mx(.32,y+2.35,-.03)});
"""+s[j:]
# inside-out shells in merge
r("L.forEach(({g,c,m:mx,leg})=>{","L.forEach(({g,c,m:mx,leg,inv})=>{")
r("for(const i of q.index.array)I.push(i+o);","{const ia=q.index.array;for(let i=0;i<ia.length;i+=3)inv?I.push(ia[i]+o,ia[i+2]+o,ia[i+1]+o):I.push(ia[i]+o,ia[i+1]+o,ia[i+2]+o)}")
i=s.index("L.push({g:cG(.24,.36,.75,8),c:o.a,m:mx(0,1.85,-.04)}");j=s.index("if(o.torch)L.push({g:cG(.03,.02,2,4)",i)
s=s[:i]+"L.push({g:cG(.10,.10,.8,6),c:0xf6f6fa,m:mx(0,1.85,0)},{g:cG(.07,.07,.95,5),c:0xf6f6fa,m:mx(0,1.98,.16,0,0,PI/2.0,1,.75,1)},{g:cG(.075,.075,1.15,5),c:0xf6f6fa,m:mx(0,1.4,.12,0,0,PI/2,1,.85,1)},{g:sG(.255,10,8),c:0xf6f6fa,m:mx(0,2.5,0)},{g:cG(.268,.268,.085,10),c:o.a,m:mx(0,2.58,0)});"+s[j:]
# keep the contour black, and do not over-light the white bodies
r("totalEmissiveRadiance+=diffuseColor.rgb*uTL*","totalEmissiveRadiance+=diffuseColor.rgb*uTL*.62*")
for a,b in(("cape:0xd0222a,","cape:0xd0222a,band:0,"),):r(a,b)
r("hat:'helm',plume:0xb8262a,gun:1","band:0xb4202a,gun:1")
open('new9.js','w').write(s)
