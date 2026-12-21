import numpy as np, cv2 as c
from pathlib import Path
from functools import lru_cache
dest=Path('../S-tyen-3D/20-tur')
for name in ['original','frames']:(dest/name).mkdir(exist_ok=True)
Path('video20').mkdir(exist_ok=True)
c.setNumThreads(4)
N=640
y,x=np.indices((N,N),np.float32)
def u(a):return np.clip(a,0,255).astype('uint8')
def blur(a,s):return c.GaussianBlur(a,(0,0),s)
def sample(a,X,Y):return c.remap(a,X.astype('f'),Y.astype('f'),c.INTER_LINEAR,borderMode=c.BORDER_REPLICATE)
@lru_cache(10)
def data(i):
 g=c.imread(f'guideFrames20/{i:03}.png',-1).astype('f')
 d=c.imread(f'depth20/{i:03}.png',-1)[:,:,0].astype('f')
 return g[:,:,:3],g[:,:,3]/255,(d/255-.5)*.4
def feat(a,m):
 return u(160*m+.36*(255-c.cvtColor(a,c.COLOR_BGR2GRAY))*m)
def rect(m):return c.boundingRect(u(m>.5))
dis=c.DISOpticalFlow_create(c.DISOPTICAL_FLOW_PRESET_MEDIUM)
@lru_cache(4)
def key(i):
 k=i//5
 a,b=k%6,k//6
 raw=c.imread(str(dest/f'sheets/{a}.png'))
 row,col=divmod(b,3)
 img=raw[row*512:row*512+512,col*512:col*512+512].astype('f')
 g,m,d=data(i)
 def mask(v):return np.clip((v[:,:,2]-v[:,:,1]-35)/55,0,1)
 X,Y,W,H=rect(m)
 L,T,A,B=rect(mask(img))
 v=sample(img,(x-X)*A/W+L,(y-Y)*B/H+T)
 flow=dis.calc(feat(g,m),feat(v,mask(v)),None)
 flow=c.resize(c.GaussianBlur(c.resize(flow,(160,160)),(0,0),5),(N,N),interpolation=c.INTER_CUBIC)
 v=sample(v,x+flow[:,:,0],y+flow[:,:,1])
 valid=mask(v)
 med=np.median(v[(valid>.9)&(m>.9)],axis=0)
 v+=(np.array([32,17,174])-med)*.72
 return v,valid
s=.085/(1+.085**2)**.5
co=(1-s*s)**.5
def project(i,j):
 g,m,d=data(i)
 a,b,z=data(j)
 h=(N/2-y-.5)*(.388/N)
 r=(x+.5-N/2)*(.388/N)
 p=d*co-h*s
 theta=(j-i)*(-np.pi/90)
 if j==0 and i>170:theta=(180-i)*(-np.pi/90)
 C,S=np.float32(np.cos(theta)),np.float32(np.sin(theta))
 X=x+(r*(C-1)-p*S)*(N/.388)
 delta=r*S+p*(C-1)
 Y=y+delta*(s*N/.388)
 vis=np.clip(1.6-np.abs(sample(z,X,Y)-d-co*delta)/.012,0,1)
 v,w=key(j)
 return sample(v,X,Y),sample(w*b,X,Y)*vis
for i in range(180):
 k=i//5*5
 g,m,d=data(i)
 v,w=project(i,k)
 t=(i-k)/5
 V,W=project(i,(k+5)%180)
 A=w*(1-t)
 B=W*t
 weight=A+B
 base=g*np.array([.89,.61,1.15],dtype='f')
 color=(v*A[:,:,None]+V*B[:,:,None]+base*(1-weight[:,:,None]))
 color=.76*color+.24*base
 color+=.26*(color-blur(color,1.25))
 frame=u(255+(color-255)*m[:,:,None])
 c.imwrite(f'video20/{i:03}.png',frame)
 c.imwrite(str(dest/f'frames/{i:03}.webp'),frame,[c.IMWRITE_WEBP_QUALITY,94])
 if i%5==0 and Path('seq20').exists():
  a,b=i//5%6,i//30
  real=c.imread(f'seq20/{a}{b}.jpg')
  c.imwrite(str(dest/f'original/{i//5:02}.webp'),c.resize(real,(720,960),interpolation=c.INTER_AREA),[c.IMWRITE_WEBP_QUALITY,91])
 if i%30==0:print(i,flush=True)


