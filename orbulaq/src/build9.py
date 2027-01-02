s=open('../yurt/main8.js').read();a=s.index("// ---- ornaments");b=s.index("const wrap=(c,a,b=1)")
p=s[:b].replace("./tl8.json","./tl9.json").replace("// ground\n","const n0_=S.children.length;\n// ground\n",1).replace("// mountains with snow","const n1_=S.children.length;\n// mountains with snow",1).replace("// spruces\n","const n2_=S.children.length;\n// spruces\n",1)
i=p.index("const SL={");j=p.index("};const uu=",i);p=p[:i]+"const SL={"+p[j:]

def r(a,b,n=1):
    global p
    assert p.count(a)==n,(a[:50],p.count(a));p=p.replace(a,b)
# height-map displacement in the vertex stage (5th value of a surface spec)
r("const[k,sc,l,n]=p,","const[k,sc,l,n,dh=0]=p,")
r("s.uniforms.pA={value:new T.Vector3(sc,l,n)};","s.uniforms.pA={value:new T.Vector3(sc,l,n)};s.uniforms.pH={value:dh};")
r("vOP=${ob?'aO':'position'};`);","vOP=${ob?'aO':'position'};${dh?'{vec3 a=pow(abs(normalize(normal+1e-4)),vec3(5.));a/=(a.x+a.y+a.z);vec3 q=position*pS;float d=texture2D(pV,q.zy).r*a.x+texture2D(pV,q.xz).r*a.y+texture2D(pV,q.xy).r*a.z;transformed+=normal*(d-.5)*pH;}':''}`);if(dh){s.vertexShader='uniform sampler2D pV;uniform float pH,pS;\\n'+s.vertexShader;s.uniforms.pV=s.uniforms.pD;s.uniforms.pS={value:sc}}")
r("'pb'+(ob?1:0)","'pb'+(ob?1:0)+(dh?'d':'')")
r("p:['rock',nn==1?.045:.07,1.3,1.3]","p:['rock',nn==1?.045:.07,1.3,1.3,nn==1?6:3]")
r('sun.shadow.mapSize.set(2048,2048)','sun.shadow.mapSize.set(4096,4096)')
r("S.environmentIntensity=.42}","S.environmentIntensity=.42;{const d=h.data,hf=h.type==T.HalfFloatType,n=d.length/(h.width*h.height);let bx=0,bv=-1;for(let i=0;i<h.width*h.height;i++){const v=hf?T.DataUtils.fromHalfFloat(d[i*n]):d[i*n];if(v>bv){bv=v;bx=i%h.width}}const a=((bx+.5)/h.width-.5)*2*PI,az=Math.atan2(Math.cos(a),Math.sin(a)),th=Math.atan2(7,9)-az;S.environmentRotation.set(0,th,0);window.ibl=[bv,az,th]}}")
r("0x7d9a4a,.22)","0x7d9a4a,.08)")
open('main9.js','w').write(p+open('new9.js').read().replace('//HOLO',open('plain9.js').read()))
