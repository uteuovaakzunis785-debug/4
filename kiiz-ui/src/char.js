import * as T from 'three';import {V,clamp,lerp,ss,smin,smax,sph,ell,cap,chain,mesh,mat,M,Tube,rbox} from './lib.js';
const headF=(x,y,z)=>{let d=smin(sph(x,y,z,0,.07,0,.455),ell(x,y,z,0,-.12,.02,.455,.4,.44),.16);return smin(d,sph(Math.abs(x),y,z,.455,-.03,-.02,.075),.03)};
const zs=(x,y)=>{let z=.75;for(let i=0;i<24;i++)z-=headF(x,y,z)*.8;return z};
const handF=(x,y,z)=>{let d=ell(x,y,z,0,0,0,.095,.08,.1);for(let i=0;i<4;i++)d=smin(d,cap(x,y,z,[-.066+i*.044,.035,.075],[-.06+i*.04,-.045,.08],.031),.014);return smin(d,cap(x,y,z,[.08,.01,0],[.075,-.03,.085],.032),.02)};
const handG=mesh(handF,[-.17,-.15,-.15],[.17,.15,.17],.0125);
const gripF=(x,y,z)=>{let d=ell(x,y,z,.02,-.05,-.075,.13,.15,.06);for(let i=0;i<4;i++){const Y=.07-i*.062;d=smin(d,chain(x,y,z,[[-.06,Y,-.07,.036],[-.15,Y+.005,-.04,.034],[-.145,Y+.01,.03,.03],[-.105,Y+.012,.04,.026]]),.012)}return smin(d,chain(x,y,z,[[.08,-.12,-.06,.045],[.155,-.05,-.01,.04],[.14,.04,.04,.034]]),.02)};
export const gripG=mesh(gripF,[-.24,-.28,-.18],[.24,.18,.12],.0125);
export class Char{constructor(o){this.o=o;const g=this.g=new T.Group(),skin=mat(o.skin,.6,{vertexColors:true}),skin1=this.skin1=mat(o.skin,.6),sw=mat(o.shirt,.85),hair=mat(o.hair,.62,{sheen:.25});
 // torso
 const tf=(x,y,z)=>{let Z=z/.82,d=cap(x,y,Z,[0,.2,0],[0,.92,0],.37,.29);d=smin(d,cap(x,y,Z,[-.25,.95,0],[.25,.95,0],.15),.12);return d*.85+.0035*Math.sin(y*38+Math.sin(x*7)*1.2)*ss(.55,.3,y)};
 M(mesh(tf,[-.55,-.2,-.42],[.55,1.2,.42],.028),sw,null,g);
 if(o.jacket){const jf=(x,y,z)=>{let d=Math.abs(tf(x,y,z)-.03)-.022;return smax(d,-(Math.abs(x)-0<9?.115-Math.abs(x)+ (y-.9)*.12:1)*(z>0?1:-1)*(z>0?1:1),.02)};const jj=(x,y,z)=>z>.05?smax(Math.abs(tf(x,y,z)-.03)-.022,.09+(y-.3)*.05-Math.abs(x),.02):Math.abs(tf(x,y,z)-.03)-.022;M(mesh(jj,[-.6,-.25,-.48],[.6,1.25,.48],.022),mat(o.jacket,.8),null,g)}
 const col=M(new T.TorusGeometry(.19,.06,14,32),mat(o.collar,.85),[0,1.12,0],g);col.rotation.x=Math.PI/2;
 M(new T.CylinderGeometry(.14,.16,.25,20),skin1,[0,1.18,0],g);
 // head
 const H=this.H=new T.Group();H.position.set(0,1.17,0);g.add(H);const h=this.h=new T.Group();h.position.y=.43;H.add(h);
 const hg=mesh(headF,[-.6,-.6,-.55],[.6,.6,.55],.03),p=hg.attributes.position,c=[];for(let i=0;i<p.count;i++){const x=Math.abs(p.getX(i)),y=p.getY(i),z=p.getZ(i),b=z>0?Math.exp(-((x-.27)**2+(y+.09)**2)/.011)*o.blush:0,st=o.stubble&&z>0?ss(-.13,-.3,y)*.22:0;c.push(1-st,(1-b*.42)*(1-st),(1-b*.36)*(1-st*.8))}hg.setAttribute('color',new T.Float32BufferAttribute(c,3));M(hg,skin,null,h);
 M(new T.SphereGeometry(.052,24,18),skin1,[0,-.055,zs(0,-.055)+.018],h);
 // eyes
 const ec=document.createElement('canvas');ec.width=1024;ec.height=512;const x=ec.getContext('2d');x.fillStyle='#f4f3fb';x.fillRect(0,0,1024,512);
 const cir=(r,f)=>{x.fillStyle=f;x.beginPath();x.ellipse(256,256,r*1,r,0,0,7);x.fill()};cir(84,'#141018');const gr=x.createRadialGradient(256,280,20,256,256,78);gr.addColorStop(0,o.iris[0]);gr.addColorStop(1,o.iris[1]);cir(77,gr);cir(41,'#07060b');
 const et=new T.CanvasTexture(ec);et.colorSpace=T.SRGBColorSpace;const em=new T.MeshPhysicalMaterial({map:et,roughness:.12,clearcoat:1,emissive:0xffffff,emissiveMap:et,emissiveIntensity:.12});
 this.eyes=[];const r=.122,dark=mat(0x120c14,.6);for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.172,.075,zs(s*.172,.075)-.062);e.rotation.y=s*.12;h.add(e);
  const b=M(new T.SphereGeometry(r,40,28),em,null,new T.Group(),false);b.rotation.y=-Math.PI/2+Math.PI/2*0;const bg=new T.Group();b.rotation.y=0;bg.add(b);e.add(bg);
  const hl=[];for(const[hx,hy,hr]of[[.03,.026,.0165],[-.026,-.03,.008]]){const m=new T.Mesh(new T.SphereGeometry(hr,12,8),new T.MeshBasicMaterial({color:0xffffff}));m.position.set(hx,hy,Math.sqrt(r*r-hx*hx-hy*hy)-hr*.35);e.add(m);hl.push(m)}
  const mk=(top)=>{const l=new T.Group();const q=M(new T.SphereGeometry(r+.007,32,14,0,7,0,Math.PI/2),skin1,null,l,false);if(!top)q.rotation.x=Math.PI;const rim=M(new T.TorusGeometry(r+.007,top?(o.lash?.0085:.005):.003,8,40),top?dark:skin1,null,l,false);rim.rotation.x=Math.PI/2;e.add(l);return l};
  const up=mk(true),lo=mk(false);if(o.lash)for(const k of[0,1]){const a=.45+k*.28,q=M(new T.CapsuleGeometry(.006,.035,4,8),dark,[s*Math.cos(a)*(r+.018),.0,Math.sin(a)*(r+.018)],up,false);q.rotation.set(.6,0,-s*1.1)}
  this.eyes.push({s,bg,up,lo,hl})}
 // brows
 this.br=[-1,1].map(s=>{const cv=new T.QuadraticBezierCurve3(V(-.085,-.012,-.012),V(0,.035,.014),V(.085,-.012,-.012)),b=M(new T.TubeGeometry(cv,14,o.browR,10),hair,null,h,false);for(const k of[-1,1])M(new T.SphereGeometry(o.browR,10,8),hair,[k*.085,-.012,-.012],b,false);b.userData.s=s;return b});
 // mouth
 this.mo=[0,1,2].map(i=>{const n=25,m=7,G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(new Float32Array(n*m*3),3));const I=[];for(let a=0;a<n-1;a++)for(let b=0;b<m-1;b++){const k=a*m+b;I.push(k,k+1,k+m,k+m,k+1,k+m+1)}G.setIndex(I);const q=new T.Mesh(G,new T.MeshBasicMaterial({color:[o.lip,0x2a0a14,0xa03c50][i],side:2}));if(i==0)q.material=mat(o.lip,.5,{side:2});q.frustumCulled=false;h.add(q);return{G,n,m,q}});
 if(o.mustache){const mf=(x,y,z)=>chain(Math.abs(x),y,z,[[0,-.142,zs(0,-.142)+.012,.022],[.075,-.158,zs(.075,-.158)+.008,.026],[.135,-.142,zs(.135,-.142)+.004,.017],[.17,-.105,zs(.17,-.105)+.004,.009]]);M(mesh(mf,[-.22,-.24,.28],[.22,-.06,.56],.0125),hair,null,h,false)}
 // hair
 let hf,mn,mx;if(o.long){hf=(x,y,z)=>{const X=Math.abs(x);let gv=.007*Math.sin(Math.atan2(x,z+.05)*30);let d=smax(headF(x*.97,y,z)-.065,-ell(x,y,z,0,-.06,.5,.4,.53,.52),.04);d=smax(d,z*.9-.12-(y+.12)*1.5,.06);d=smax(d,-.32-y-Math.max(0,.1-z)*4,.06);
   d=smin(d,smax(cap(x,y,z*1.5,[0,.0,-.25],[0,-.72,-.38],.44,.3),z-.02,.05),.06);
   d=smin(d,chain(X,y,z,[[.015,.5,.2,.075],[.21,.45,.32,.085],[.385,.26,.27,.09],[.475,-.05,.17,.088],[.49,-.4,.13,.085],[.43,-.78,.18,.055]]),.05);return (d+gv)*.9};mn=[-.68,-1.12,-.62];mx=[.68,.68,.6]}
 else{hf=(x,y,z)=>{let d=smax(headF(x*.98,y,z)-.05,-ell(x,y,z,0,-.16,.42,.5,.52,.62),.04);d=smax(d,-.2-y+ss(-.12,.12,z)*.26,.05);for(let i=0;i<7;i++){const a=-.27+i*.09;d=smin(d,cap(x,y,z,[a,.37-.5*a*a,.31-.5*a*a],[a*.9+.07,.5-.6*a*a,.12+.02*(i%2)],.062,.085),.04)}return d+.006*Math.sin(x*42+z*14)*ss(.1,.4,y)};mn=[-.62,-.35,-.62];mx=[.64,.72,.55]}
 M(mesh(hf,mn,mx,.0225),hair,null,h);
 if(o.long)for(const s of[-1,1])M(new T.SphereGeometry(.022,12,10),mat(0xd9dce8,.2,{metalness:.8}),[s*.47,-.12,.04],h);
 // arms (shoulder caps)
 for(const s of[-1,1])M(new T.SphereGeometry(.152,24,18),mat(o.jacket||o.shirt,.85),[s*.32,.93,0],g);
 this.arm=[-1,1].map(s=>({s,t:new Tube(mat(o.jacket||o.shirt,.85),g),hand:M(handG,skin1,null,g),cuff:M(new T.TorusGeometry(.082,.034,12,24),mat(o.jacket||o.collar,.85),null,g)}));
 this.pose({})}
 // e: yaw,pitch,roll, gx,gy gaze, open(1 normal,1.25 wide), blink, brow(raise), worry, mouth(0..1), smile(-1..1), mw
 pose(e){e={yaw:0,pitch:0,roll:0,gx:0,gy:0,open:1,blink:0,brow:0,worry:0,mouth:0,smile:0,mw:1,lean:0,breath:0,...e};
  this.H.rotation.set(e.pitch,e.yaw,e.roll,'YXZ');this.H.position.y=1.17+e.breath*.008;this.g.rotation.x=e.lean;
  for(const y of this.eyes){y.bg.rotation.set(-e.gy*.5,e.gx*.6,0);const a=lerp(-.35,-1.05,clamp(e.open-.5))+ (e.gy<0?-e.gy*.25:0);y.up.rotation.set(lerp(a,.93,e.blink),0,-y.s*(.1+.16*e.worry));for(const q of y.hl)q.visible=e.blink<.35;y.lo.rotation.x=lerp(.95-e.smile*.35*(e.smile>0),1.0,e.blink)}
  for(const b of this.br){const s=b.userData.s,X=s*.185,Y=.262+e.brow*.045+e.worry*.01;b.position.set(X,Y,zs(X,Y)+.01);b.rotation.set(-.35,s*.42,s*(-.34*e.worry+.02))}
  const W=.088*e.mw*(1+.25*Math.max(0,e.smile))*(1-.18*e.mouth),y0=-.235;this.mo.forEach(({G,n,m,q},i)=>{const P=G.attributes.position.array;let k=0;const o=clamp(e.mouth);q.visible=i==0||o>.03;const pad=[.0075,0,0][i];
   for(let a=0;a<n;a++){const u=a/(n-1)*2-1,c=Math.sqrt(Math.max(0,1-u*u)),w=W+pad,x=u*w,mid=y0+e.smile*.045*(u*u-.35);let up=mid+o*.035*c+pad*Math.max(c,.25),lo=mid-o*.1*c-pad*Math.max(c,.25);if(i==2){lo+=.004;up=lo+Math.max(0,(o*.05)*c*(1-u*u*.5))}for(let b=0;b<m;b++){const y=lerp(lo,up,b/(m-1));P[k++]=x*(i==2?.7:1);P[k++]=y;P[k++]=zs(x,y)+[.003,.006,.009][i]}}G.attributes.position.needsUpdate=true;if(i==0)G.computeVertexNormals()})}
 // hands: target vec, elbow out/down/back, hand euler
 setArm(i,tgt,el=[.18,-.28,-.08],rot=null,vis=true){const A=this.arm[i],s=A.s,S=V(s*.32,.93,0),Tt=V(...tgt),mid=S.clone().add(Tt).multiplyScalar(.5).add(V(s*el[0],el[1],el[2]));const d=A.t.set(S,mid,Tt,.15,.125,.088);A.cuff.position.copy(Tt);A.cuff.quaternion.setFromUnitVectors(V(0,0,1),d);A.hand.position.copy(Tt).addScaledVector(d,.09);if(rot)A.hand.rotation.set(...rot);else A.hand.quaternion.setFromUnitVectors(V(0,0,1),d);A.hand.visible=vis;A.hand.scale.x=-s;return A.hand}}
