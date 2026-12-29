import numpy as np,subprocess as sp,base64,json
from scipy.ndimage import gaussian_filter as gf,map_coordinates
rd=lambda f,s=512:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={s}:{s}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(s,s,3)/255.
def jpg(a,q=2):
    h,w=a.shape[:2];return base64.b64encode(sp.run(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-i','-','-q:v',str(q),'-pix_fmt','yuvj444p','-f','mjpeg','-'],input=(np.clip(a,0,1)*255).astype(np.uint8).tobytes(),capture_output=True).stdout).decode()
out={}
def nrm(h,s): 
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;n=np.stack([-dx,dy,np.ones_like(h)],2);n/=np.linalg.norm(n,axis=2,keepdims=True);return n*.5+.5
def pack(k,l,r,n): 
    l=l/l.mean()*.5;out[k]=[jpg(np.stack([l,r,l*0+.5],2)),jpg(n)];print(k,round(l.std(),3),round(r.mean(),2))
for k,f,amp,con in(('wood','rough_wood',1.3,.8),('linen','rough_linen',5,3),('leather','brown_leather',3,1.4),('rock','rock_face_03',1.2,1),('bark','pine_bark',1,.9),('snow','snow_02',1,1),('grass','leafy_grass',1,1)):
    d=rd(f'pbr/{f}_d.jpg');n=rd(f'pbr/{f}_n.jpg')*2-1;r=rd(f'pbr/{f}_r.jpg')[...,0];l=d.mean(2);l=l-gf(l,60,mode='wrap')+l.mean();l=np.clip(l.mean()+(l-l.mean())*con,.02,1)
    n[...,:2]*=amp;n/=np.linalg.norm(n,axis=2,keepdims=True);pack(k,l,r,n*.5+.5)
    if k=='grass': out['grassC']=[jpg(d)]
# felt: matted fibres
rng=np.random.default_rng(3);S=512;h=np.zeros((S,S))
for i in range(9000):
    x,y=rng.random(2)*S;a=rng.random()*6.28;c=(rng.random()-.5)*.09;m=int(22+rng.random()*40);t=np.arange(m);A=a+c*t;X=(x+np.cumsum(np.cos(A))).astype(int)%S;Y=(y+np.cumsum(np.sin(A))).astype(int)%S;h[Y,X]=np.maximum(h[Y,X]*.7,.3+.7*rng.random())
h=gf(h,.8,mode='wrap')+.9*gf(rng.standard_normal((S,S)),9,mode='wrap')*9*.35;h=(h-h.min())/(h.max()-h.min());pack('felt',.72+.5*h,.9+0*h,nrm(h,3.2))
# short fur: strands running down
v=rng.standard_normal((S,S));w=gf(v,(9,.8),mode='wrap');w2=gf(rng.standard_normal((S,S)),(30,16),mode='wrap')*20;yy,xx=np.mgrid[0:S,0:S];w=map_coordinates(w,[yy,xx+w2*5],order=1,mode='wrap');h=(w-w.min())/(w.max()-w.min());pack('fur',.45+.9*h,.85+0*h,nrm(h,5))
sky=sp.run(['ffmpeg','-v','error','-i','pbr/sky.jpg','-vf','scale=6144:3072,crop=6144:1700:0:0','-q:v','4','-f','mjpeg','-'],capture_output=True).stdout
open('tex.js','w').write('export const PX='+json.dumps(out)+';export const SKY="'+base64.b64encode(sky).decode()+'";export const HDR="'+base64.b64encode(open('pbr/sky.hdr','rb').read()).decode()+'";')
