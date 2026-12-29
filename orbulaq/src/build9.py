s=open('../yurt/main8.js').read();a=s.index("// ---- ornaments");b=s.index("const wrap=(c,a,b=1)")
p=s[:b].replace("./tl8.json","./tl9.json").replace("// ground\n","const n0_=S.children.length;\n// ground\n",1).replace("// mountains with snow","const n1_=S.children.length;\n// mountains with snow",1).replace("// spruces\n","const n2_=S.children.length;\n// spruces\n",1)
i=p.index("const SL={");j=p.index("};const uu=",i);p=p[:i]+"const SL={"+p[j:]
open('main9.js','w').write(p+open('new9.js').read().replace('//HOLO',open('holo9.js').read()))
