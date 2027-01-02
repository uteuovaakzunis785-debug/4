import * as T from 'three';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
// ---- SDF helpers
export const smin=(a,b,k)=>{const h=clamp(.5+.5*(b-a)/k);return b*(1-h)+a*h-k*h*(1-h)},smax=(a,b,k)=>-smin(-a,-b,k);
export const sph=(x,y,z,cx,cy,cz,r)=>Math.hypot(x-cx,y-cy,z-cz)-r;
export const ell=(x,y,z,cx,cy,cz,a,b,c)=>{const X=(x-cx),Y=(y-cy),Z=(z-cz),k0=Math.hypot(X/a,Y/b,Z/c),k1=Math.hypot(X/a/a,Y/b/b,Z/c/c);return k1<1e-6?-Math.min(a,b,c):k0*(k0-1)/k1};
export const cap=(x,y,z,a,b,r1,r2)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2];const h=clamp(((x-a[0])*dx+(y-a[1])*dy+(z-a[2])*dz)/(dx*dx+dy*dy+dz*dz));return Math.hypot(x-a[0]-dx*h,y-a[1]-dy*h,z-a[2]-dz*h)-lerp(r1,r2??r1,h)};
export const chain=(x,y,z,p)=>{let d=9;for(let i=1;i<p.length;i++)d=smin(d,cap(x,y,z,p[i-1],p[i],p[i-1][3],p[i][3]),.03);return d};
// surface nets
export function mesh(f,min,max,h){
 const n=[0,1,2].map(i=>Math.ceil((max[i]-min[i])/h)+1),[nx,ny,nz]=n,F=new Float32Array(nx*ny*nz),id=(i,j,k)=>i+nx*(j+ny*k);
 for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)F[id(i,j,k)]=f(min[0]+i*h,min[1]+j*h,min[2]+k*h);
 const vi=new Int32Array(nx*ny*nz).fill(-1),P=[],I=[];
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){let c=0,x=0,y=0,z=0,v=[];for(let q=0;q<8;q++)v[q]=F[id(i+(q&1),j+(q>>1&1),k+(q>>2))];
  for(let a=0;a<8;a++)for(const b of[1,2,4])if(!(a&b)&&(v[a]<0)!==(v[a|b]<0)){const t=v[a]/(v[a]-v[a|b]);x+=(a&1)+(b==1?t:0);y+=(a>>1&1)+(b==2?t:0);z+=(a>>2)+(b==4?t:0);c++}
  if(c){vi[id(i,j,k)]=P.length/3;P.push(min[0]+(i+x/c)*h,min[1]+(j+y/c)*h,min[2]+(k+z/c)*h)}}
 const q=(a,b,c,d,fl)=>fl?I.push(a,b,c,a,c,d):I.push(a,c,b,a,d,c);
 for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const s=F[id(i,j,k)]<0;
  if(s!==F[id(i+1,j,k)]<0)q(vi[id(i,j-1,k-1)],vi[id(i,j,k-1)],vi[id(i,j,k)],vi[id(i,j-1,k)],s);
  if(s!==F[id(i,j+1,k)]<0)q(vi[id(i-1,j,k-1)],vi[id(i-1,j,k)],vi[id(i,j,k)],vi[id(i,j,k-1)],s);
  if(s!==F[id(i,j,k+1)]<0)q(vi[id(i-1,j-1,k)],vi[id(i,j-1,k)],vi[id(i,j,k)],vi[id(i-1,j,k)],s)}
 const N=[],e=h*.6;for(let i=0;i<P.length;i+=3){const[x,y,z]=[P[i],P[i+1],P[i+2]];let a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),c=f(x,y,z+e)-f(x,y,z-e),l=Math.hypot(a,b,c)||1;N.push(a/l,b/l,c/l)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setIndex(I);return g}
export const mat=(c,r=.65,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:r,sheen:.5,sheenRoughness:.5,sheenColor:new T.Color(c).lerp(new T.Color(0x99aaff),.5),...o});
export const M=(g,m,p,par,cast=true)=>{const x=new T.Mesh(g,m);if(p)x.position.set(...p);x.castShadow=cast;x.receiveShadow=true;par&&par.add(x);return x};
export function rbox(w,h,d,r=.02,s=3){const sh=new T.Shape(),a=w/2-r,b=h/2-r;sh.absarc(a,b,r,0,Math.PI/2);sh.absarc(-a,b,r,Math.PI/2,Math.PI);sh.absarc(-a,-b,r,Math.PI,1.5*Math.PI);sh.absarc(a,-b,r,1.5*Math.PI,2*Math.PI);
 const bv=Math.min(r,d/2)*.6;const g=new T.ExtrudeGeometry(sh,{depth:d-2*bv,bevelEnabled:true,bevelSize:bv*.8,bevelOffset:-bv*.8,bevelThickness:bv,bevelSegments:s,curveSegments:8});g.translate(0,0,-(d-2*bv)/2);return g}
// deforming tube through points with radii
export class Tube{constructor(m,par,seg=26,rad=18){this.s=seg;this.r=rad;const g=this.g=new T.BufferGeometry(),n=(seg+1)*(rad+1);this.p=new Float32Array(n*3);this.n=new Float32Array(n*3);g.setAttribute('position',new T.BufferAttribute(this.p,3));g.setAttribute('normal',new T.BufferAttribute(this.n,3));const I=[];for(let i=0;i<seg;i++)for(let j=0;j<rad;j++){const a=i*(rad+1)+j,b=a+rad+1;I.push(a,a+1,b,b,a+1,b+1)}g.setIndex(I);this.m=M(g,m,null,par);this.m.frustumCulled=false}
 set(A,B,C,r0,r1,r2){const q=(t)=>{const u=1-t;return V(0,0,0).addScaledVector(A,u*u).addScaledVector(B,2*u*t).addScaledVector(C,t*t)};let up=V(.3,.2,1).normalize(),k=0;
  for(let i=0;i<=this.s;i++){const t=i/this.s,c=q(t),d=q(Math.min(1,t+.01)).sub(q(Math.max(0,t-.01))).normalize(),x=up.clone().cross(d).normalize(),y=d.clone().cross(x);let r=t<.5?lerp(r0,r1,t*2):lerp(r1,r2,t*2-1);r*=1+.03*Math.sin(t*26)*(t>.3&&t<.75?1:.2);
   for(let j=0;j<=this.r;j++,k+=3){const a=j/this.r*Math.PI*2,nx=x.x*Math.cos(a)+y.x*Math.sin(a),ny=x.y*Math.cos(a)+y.y*Math.sin(a),nz=x.z*Math.cos(a)+y.z*Math.sin(a);this.p[k]=c.x+nx*r;this.p[k+1]=c.y+ny*r;this.p[k+2]=c.z+nz*r;this.n[k]=nx;this.n[k+1]=ny;this.n[k+2]=nz}}
  this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=true;return q(1).sub(q(.93)).normalize()}}
export function canvasTex(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return{c,x:c.getContext('2d'),t}}
