s=open('base9.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# colours: ours warm red, enemy blue
r("shirt:0x8d1f24,jacket:0x1d4f94","shirt:0xe9dcc0,jacket:0xa81c22");r("cape:0xa81f24","cape:0xd0222a")
r("shirt:0xc99a3a,jacket:0x5a1c2c","shirt:0xc8d2e6,jacket:0x1f3f9c");r("cape:0x3a2230","cape:0x2b55c4");r("jacket:0x2a62a8,hair","jacket:0xa81c22,hair")
r("'#a81f24','#f0b43a')","'#a81f24','#f0d8a0')");r("0x110c0a,'#3a2230','#d8a02a'","0x110c0a,'#1f3f9c','#d8e4ff'")
r("mkFlag('#1d5fae','#f0b43a',S)","mkFlag('#b81f26','#f6e6c0',S)");r("mkFlag('#5a1c2c','#f0b43a',S)","mkFlag('#1f3f9c','#d8e4ff',S)")
i=s.index("const kz=new Host(");j=s.index("dz=new Host(",i);k=s.index("zz=new Host(",j);l=s.index("gn=new Crowd(",k);m=s.index("\n",l)
A,B,Z,G=s[i:j],s[j:k],s[k:l],s[l:m]
for a,b in((0x2a62a8,'0xb4202a'),(0x2f6fb8,'0xc8b89a'),(0x1f4f8c,'0x8c1a22'),(0x3f86c8,'0xe0d2b0'),(0x3a78b8,'0xc4302a')):A=A.replace(hex(a),b);G=G.replace(hex(a),b)
A=A.replace("t:0xb8262a","t:0xf0e0c0")
for a,b in((0x7a2434,'0x2b50b8'),(0x8a2f2a,'0xc4d0e8'),(0x6a1f38,'0x20408f'),(0xb8472a,'0x4d7ae0'),(0x5a1c2c,'0x1c3a94'),(0xd8a02a,'0xdfe8ff'),(0x2a1c16,'0xdfe8ff')):B=B.replace(hex(a),b)
A=A.replace("spear:1","torch:1");B=B.replace("spear:1","torch:1");Z=Z.replace("spear:1","torch:1")
A=A.replace("},110,490)" if 0 else "}],110,490)","}],110,490,TLk,[1.7,.72,.2])");B=B.replace("}],190,1610)","}],190,1610,TLd,[.5,.8,1.7])");Z=Z.replace("}],170,1230)","}],170,1230,TLz,[1.6,.75,.25])")
s=s[:i]+"const GL=[],TLk={value:new T.Color(1.1,.52,.2)},TLd={value:new T.Color(.30,.55,1.5)},TLz={value:new T.Color(.5,.3,.12)};\n"+A+B+Z+G.rstrip(";").replace(",26)",",26,0,TLk)")+";"+s[m:]
r("class Host{constructor(v,a,b){this.a=new Army(v,a);this.b=new Army(v,b,1);","class Host{constructor(v,a,b,tl,gc_){this.a=new Army(v,a,0,tl,gc_);this.b=new Army(v,b,1,tl,gc_);")
r("class Army{constructor(v,n,lo){","class Army{constructor(v,n,lo,tl,gc_){this.tv=v.map(p=>p.torch);this.gc=gc_;this.lo=lo;")
r("Math.ceil(n/v.length),lo));","Math.ceil(n/v.length),lo,tl));")
r("p[5]=(p[5]??1)*this.z[i];return p}","p[5]=(p[5]??1)*this.z[i];if(this.tv[k]){const q=p[5],C=Math.cos(p[3]),S_=Math.sin(p[3]),f=1+.14*Math.sin(gu.value*19+i*5.1)+.08*Math.sin(gu.value*31+i);GL.push([p[0]+(.32*C+.36*S_)*q,p[1]+3.12*q+.05*Math.abs(Math.sin(cu.uPh.value*.5+i))*(p[4]||0),p[2]+(-.32*S_+.36*C)*q,...this.gc,.55*f*q])}return p}")
r("class Crowd{constructor(parts,n,lo){","class Crowd{constructor(parts,n,lo,tl){")
r("if(lo)m.onBeforeCompile=()=>0;","if(lo)m.onBeforeCompile=()=>0;")
r("s.uniforms.uPh=cu.uPh;","s.uniforms.uPh=cu.uPh;s.uniforms.uTL=tl;s.fragmentShader='uniform vec3 uTL;varying float vJ;\\n'+s.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\ntotalEmissiveRadiance+=diffuseColor.rgb*uTL*(.18+.82*pow(clamp(normal.y*.5+.5,0.,1.),1.5))*(.45+.55*vJ);');")
r("nvM=aM;{","nvM=aM;vJ=.5+.5*sin(aI.x*7.);{");r("varying vec2 vM;uniform float uPh;","varying vec2 vM;varying float vJ;uniform float uPh;")
r(" if(o.spear)L.push"," if(o.torch)L.push({g:cG(.025,.018,2.6,6),c:0x5a3a22,m:mx(.32,y+.15,.36)},{g:cG(.06,.035,.16,8),c:0x3a3a40,m:mx(.32,y+1.42,.36)});if(o.spear)L.push")
r("if(o.spear||o.ban)L.push","if(o.torch)L.push({g:cG(.03,.02,2,4),c:0x5a3a22,m:mx(.32,2,.36)});if(o.spear||o.ban)L.push")
# mood, sky, lights
r("const ALL=[J,E_","""const fil2=new T.PointLight(0xffa050,0,0,1.6);S.add(fil2);let CUR='moon';const DAWN=new Set(['zhal','back','ask']);
S.children.forEach(o=>{if(o.isMesh&&o.geometry.parameters?.radius==300)o.visible=false});
const skU={dw:{value:0},t:{value:0},md:{value:new T.Vector3(-.03,.36,-1).normalize()},ev:{value:0}};
const skM=new T.ShaderMaterial({side:1,depthWrite:false,uniforms:skU,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}',fragmentShader:`uniform float dw,t,ev;uniform vec3 md;varying vec3 d;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}float fb(vec2 p){return .5*n(p)+.25*n(p*2.1+3.)+.13*n(p*4.2+7.)+.07*n(p*8.5+1.);}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);float mu=max(dot(v,md),0.);
vec3 N=mix(vec3(.030,.070,.24),vec3(.004,.007,.030),smoothstep(0.,.55,y));N+=vec3(.05,.11,.34)*pow(mu,9.)*.9+vec3(.12,.2,.42)*pow(mu,90.)*.8;
vec2 g=vec2(atan(v.x,-v.z)*85.,asin(clamp(v.y,-1.,1.))*85.),c=floor(g);float s=h(c);vec2 q=fract(g)-.5-(vec2(h(c+3.),h(c+7.))-.5)*.6;float st=step(.90,s)*smoothstep(.11+.10*h(c+1.),.0,length(q))*(.6+.4*sin(t*3.+s*400.));N+=vec3(.6,.7,1.)*st*.8*smoothstep(.02,.2,y)*(1.-smoothstep(.93,.98,mu));
float cl=smoothstep(.42,.75,fb(vec2(atan(v.x,-v.z)*2.6+t*.012,y*9.)));N=mix(N,vec3(.030,.045,.11)+vec3(.10,.13,.22)*pow(mu,12.),cl*.75);
vec3 mx_=normalize(cross(vec3(0,1,0),md)),my=cross(md,mx_);vec2 m=vec2(dot(v,mx_),dot(v,my))/.088;float r=length(m);float mo=smoothstep(1.,.965,r)*step(0.,dot(v,md));N=mix(N,vec3(.92,.93,.86)*(.50+.50*smoothstep(.25,.62,fb(m*1.9+4.)))*(1.-.18*r*r),mo*(1.-ev));
vec3 D=mix(vec3(.95,.50,.22),vec3(.20,.20,.42),smoothstep(0.,.5,y));vec3 sd=normalize(vec3(.07,.27,-1.));float su=max(dot(v,sd),0.);D+=vec3(1.1,.62,.18)*pow(su,6.)*.45+vec3(1.4,1.0,.45)*pow(su,60.)*.7+vec3(7.,5.6,3.)*smoothstep(.9982,.9988,su)*(1.-ev);float ray=.5+.5*sin(atan(v.x-sd.x,v.y-sd.y)*22.+t*.2);D+=vec3(.5,.3,.1)*ray*pow(su,18.)*.35;D=mix(D,vec3(.60,.33,.33)+vec3(.6,.35,.15)*pow(su,8.),cl*.45);
gl_FragColor=vec4(mix(N,D,dw),1.);}`});const skO=new T.Mesh(new T.SphereGeometry(250,48,32),skM);skO.frustumCulled=false;skO.renderOrder=-5;S.add(skO);
const envs=[0,1].map(w=>{const q=new T.Scene(),m=new T.Mesh(new T.SphereGeometry(50,48,32),new T.ShaderMaterial({side:1,uniforms:{...skU,dw:{value:w},ev:{value:1}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:skM.fragmentShader}));q.add(m);const p=new T.PMREMGenerator(R);return p.fromScene(q,0,.1,100).texture});S.environmentRotation.set(0,0,0);
S.fog=new T.Fog(0x0b1744,24,170);
const mood=n=>{const w=DAWN.has(n);skU.dw.value=w?1:0;S.environment=envs[w?1:0];S.environmentIntensity=w?.62:2.1;S.fog.color.set(w?0xa5705c:0x0b1744);S.background=S.fog.color;fil2.intensity=0;TLk.value.setRGB(...(w?[.75,.36,.14]:[1.25,.58,.2]));TLd.value.setRGB(...(w?[.12,.14,.3]:[.34,.62,1.75]));if(w){sun.color.set(0xffb070);sun.intensity=2.4}else{sun.color.set(0x7f9cff);sun.intensity=1.7}vU.sc.value.set(w?0xffc090:0x6f90ff).multiplyScalar(w?.6:.8)};
const ALL=[J,E_""")
r("sun.position.set(x+10.5,16.5,z+13.5)","{const w=DAWN.has(CUR);w?sun.position.set(x+5,9,z-17):sun.position.set(x-8,17,z-11)}")
r("sun.intensity=3;sun.color.set(0xffdfae);S.environmentIntensity=.72;fill.intensity=0;fill.distance=0}","mood(CUR);arI.visible=false;fill.intensity=0;fill.distance=0}")
r("fill.intensity=i;S.environmentIntensity=e}","fill.intensity=i*.3}")
r("vU.sc.value.set(0xffdca0).multiplyScalar(1.15);","")
# glows
r("const parts=(t,n)=>{","""const GN=1400,gg=new T.BufferGeometry(),gP=new Float32Array(GN*3),gC=new Float32Array(GN*4);gg.setAttribute('position',new T.BufferAttribute(gP,3));gg.setAttribute('c4',new T.BufferAttribute(gC,4));
const glo=new T.Points(gg,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'attribute vec4 c4;varying vec4 c;varying float z;const float px='+(H*pr_*.5).toFixed(1)+';void main(){vec4 v=viewMatrix*vec4(position,1.);v.z+=.12;gl_Position=projectionMatrix*v;float s=c4.w*px*projectionMatrix[1][1]/max(.3,-v.z)*2.2;gl_PointSize=clamp(s,2.4,260.);c=vec4(c4.rgb,min(1.,s/5.));z=s;}',fragmentShader:'varying vec4 c;varying float z;void main(){float d=length(gl_PointCoord-.5)*2.;float k=exp(-d*d*34.)*7.+exp(-d*d*7.)*.75+max(0.,1.-d)*.10;if(z<14.)k=mix(exp(-d*d*4.)*2.6,k,smoothstep(5.,14.,z));gl_FragColor=vec4((c.rgb+vec3(.5)*exp(-d*d*50.))*k*smoothstep(1.,.7,d),1.);}'}));glo.frustumCulled=false;S.add(glo);
const glows=()=>{const n=Math.min(GN,GL.length);for(let i=0;i<n;i++){const g=GL[i];gP.set([g[0],g[1],g[2]],i*3);gC.set([g[3],g[4],g[5],g[6]],i*4)}gg.setDrawRange(0,n);gg.attributes.position.needsUpdate=gg.attributes.c4.needsUpdate=true;GL.length=0};
const parts=(t,n)=>{glows();skU.t.value=t;""")
r("S.children","S.children",s.count("S.children"))
# bloom + motion blur + grade
i=s.index("const cM=new T.ShaderMaterial");j=s.index("const fq=",i)
s=s[:i]+"""const rC=mkRT(W/4,H/4,{depthBuffer:false}),rD=mkRT(W/4,H/4,{depthBuffer:false}),rE=mkRT(W/8,H/8,{depthBuffer:false}),rF=mkRT(W/8,H/8,{depthBuffer:false});
const bM=new T.ShaderMaterial({uniforms:{a:{value:null},d:{value:new T.Vector2()},th:{value:0}},vertexShader:qv,depthTest:false,depthWrite:false,toneMapped:false,fragmentShader:`uniform sampler2D a;uniform vec2 d;uniform float th;varying vec2 u;void main(){vec3 c=vec3(0.);float W_=0.;for(int i=-7;i<=7;i++){float w=exp(-float(i*i)/18.);vec3 q=min(texture2D(a,u+d*float(i)).rgb,vec3(9.));if(th>0.){float l=max(q.r,max(q.g,q.b));q*=smoothstep(th,th*2.2,l);}c+=q*w;W_+=w;}gl_FragColor=vec4(c/W_,1.);}`});
const cM=new T.ShaderMaterial({uniforms:{a:{value:rA.texture},b:{value:rB.texture},g1:{value:rD.texture},g2:{value:rF.texture},mb:{value:0},dw:skU.dw},vertexShader:qv,depthTest:false,depthWrite:false,fragmentShader:`uniform sampler2D a,b,g1,g2;uniform float mb,dw;varying vec2 u;void main(){vec2 e=vec2(1.)/vec2(textureSize(b,0));vec3 A=vec3(0.);float j=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));if(mb>.01){for(int i=0;i<16;i++){A+=texture2D(a,clamp(u+vec2((float(i)+j)/16.-.5,0.)*mb,.001,.999)).rgb;}A/=16.;}else A=texture2D(a,u).rgb;
vec4 v=.25*(texture2D(b,u+e*vec2(.7,.7))+texture2D(b,u+e*vec2(-.7,.7))+texture2D(b,u+e*vec2(.7,-.7))+texture2D(b,u-e*.7));vec3 c=A*v.a+v.rgb+texture2D(g1,u).rgb*.38+texture2D(g2,u).rgb*.55;float l=dot(c,vec3(.3,.55,.15));c=mix(vec3(l),c,1.14);c*=1.-.55*smoothstep(.45,1.05,length((u-.5)*vec2(.9,1.15))*1.35);c=mix(c,c*vec3(1.06,.98,.95)+vec3(.010,.004,.0),dw);gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`});
const pass=(m,rt)=>{fq.material=m;R.setRenderTarget(rt);R.render(fS,fC)},blur=(src,x,y,w,h,rt,th)=>{bM.uniforms.a.value=src;bM.uniforms.d.value.set(x/w,y/h);bM.uniforms.th.value=th;pass(bM,rt)};
"""+s[j:]
r("fq.material=vM_;R.setRenderTarget(rB);R.render(fS,fC);R.setRenderTarget(null);fq.material=cM;R.render(fS,fC)}","pass(vM_,rB);blur(rA.texture,1,0,W/4,H/4,rC,.75);blur(rC.texture,0,1,W/4,H/4,rD,0);blur(rD.texture,1.3,0,W/8,H/8,rE,0);blur(rE.texture,0,1.3,W/8,H/8,rF,0);cM.uniforms.mb.value=MB*.42;pass(cM,null)}")
r("const VL={","let MB=0;const VL={cmd:.004,march:.004,aerial:.002,moon:.002,guns:.02,hush:.012,zhal:.003,back:.004,ask:.003,")
i=s.index("const volley=[");j=s.index("]",i);s=s[:i]+"const volley=[.01,.04,.08,.12,.48,.52,.56,1.0,1.04,1.08,1.72,1.76,2.07,3.2"+s[j:]
r("GS.a=.55*ss(.3,.7,u)","GS.a=.55*ss(.02,.4,u)");r("Math.max(0,u-.3)*1.3","Math.max(0,u-.02)*1.3")
r('lerp(-1.1,.22,q)','lerp(-3,.22,q)')
# frame
r("const frame=t=>{","const frame=t=>{{for(const[a,q]of TL.shots)if(t>=q-1e-4)CUR=a}GL.length=0;")
r("const ov=SH[n](t);","const ov=SH[n](t);MB=whip(t);")
i=s.index("{const g=X.createRadialGradient(360,600,420");j=s.index("ov&&ov();",i);s=s[:i]+s[j+len("ov&&ov();"):]
i=s.index(" const D=TL.dur;if(t>D-.5)");
s=s[:i]+""" for(const[a,b,tx]of TL.caps){if(t<a||t>b)continue;const k=ss(a,a+.35,t)*(1-ss(b-.3,b,t));X.save();X.globalAlpha=k;X.font='italic 500 39px NSI,NSX,NSL,serif';X.textAlign='center';X.shadowColor='rgba(0,0,12,.95)';X.shadowBlur=9;X.shadowOffsetY=2;X.fillStyle='#f6f2e6';tx.split('|').forEach((l,i)=>{for(let q=0;q<2;q++)X.fillText(l,360,186+i*52)});X.restore()}
"""+s[i:].replace("D-.5","D-.45").replace("D-.05,t","D-.02,t")
r("const FKs={erd:1.12,jan:1.12,win:1.12,ask:1.1};","const FKs={};\n"+open('shots10.js').read())
s=s.replace("document.fonts.load(f,'Қа a')","document.fonts.load(f,'Қа a')").replace("['900 62px Nunito','900 62px NunitoX','900 62px NunitoL']","['italic 500 39px NSI','italic 500 39px NSX','italic 500 39px NSL']")
open('new9.js','w').write(s)
import base64
f=lambda k:base64.b64encode(open(f'fnt/package/files/noto-serif-{k}-500-italic.woff2','rb').read()).decode()
h=open('../orb/i9.html').read();i=h.index('<style>')+7
h=h[:i]+''.join(f"@font-face{{font-family:{n};font-style:italic;font-weight:500;src:url(data:font/woff2;base64,{f(k)})}}" for n,k in(('NSI','cyrillic'),('NSX','cyrillic-ext'),('NSL','latin')))+h[i:]
open('i9.html','w').write(h)
