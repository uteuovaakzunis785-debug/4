import json,os,math
o=json.load(open('tl4_old.json'));n=json.load(open('web/tl4.json'));os.rename('fr4','fr4_old');os.mkdir('fr4')
def rng(T):
    S=T['shots'];N=int(T['dur']*30);r={}
    for i,(k,s) in enumerate(S): r[k]=(math.ceil(s*30-1e-3),min(N,math.ceil(S[i+1][1]*30-1e-3)) if i+1<len(S) else N)
    return r,N
a,NO=rng(o);b,N=rng(n);talk=set('kA1 kG1 kA2 kG2 vA vD vN1 photo vD3 vN4 grab vD5 pS1 lips pS2 pS3 rA rG turn scr2 behind nM crack nlips pause'.split());todo=0
for k,(s,e) in b.items():
    if k in talk: todo+=e-s;continue
    assert abs((e-s)-(a[k][1]-a[k][0]))<=1,k
    for i in range(s,e): os.link(f'fr4_old/{min(a[k][0]+i-s,a[k][1]-1):05d}.jpg',f'fr4/{i:05d}.jpg')
print(N,'render',todo)
