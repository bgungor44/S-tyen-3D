from flow11 import *
from functools import lru_cache
@lru_cache(48)
def F(i,s):return np.load('f11/%d_%d.npy'%(i%240,s)).astype('f')/128
def full(m):return cv.resize(m,(720,720),interpolation=cv.INTER_CUBIC)
G=np.indices((720,720),dtype='float32')[::-1].transpose(1,2,0).copy()
def hp(y):return y-blur(y,1.55)
def refmap(k,name,flip):
 r=read(base/'05-nano-omni'/(name+'.jpg'))
 if flip:r=r[:,::-1].copy()
 x=frame(k)
 def box(im):return cv.boundingRect(np.uint8(mask(im)>.55))
 u,v,w,h=box(r);a,b,c,d=box(x)
 r=cv.warpAffine(r,np.float32([[c/w,0,a-u*c/w],[0,d/h,b-v*d/h]]),(720,720),flags=cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE)
 fx=feature(thumb(x,N));fr=feature(thumb(r,N))
 shift=blur(flow(fx,fr),3)
 align=G+2*full(shift)
 r=rem(r,align)
 # Refine small offsets in the weave within the coarse alignment.
 rx=gray(r).astype('f'); y=gray(x).astype('f')
 def weave(y):return np.uint8(np.clip(128+hp(y)*5,0,255))
 fine=cv.calcOpticalFlowFarneback(weave(y),weave(rx),None,.5,2,17,3,5,1.1,0)
 detail=rem(hp(rx),G+np.clip(blur(fine,1.4),-3,3))
 conf=blur(mask(r)*mask(x),3)*np.exp(-blur(np.abs(rx-y),4)/32)
 match=blur(hp(y)*detail,4)/np.sqrt((blur(hp(y)**2,4)+1)*(blur(detail**2,4)+1))
 conf*=np.clip((match+.08)*1.8,0,1)
 offset=blur(shift,6)
 offset*=np.minimum(1,3/(np.linalg.norm(offset,axis=2)+.001))[:,:,None]
 print(k,round(float(conf.mean()),3),flush=True)
 return offset,detail,conf
anchors={k:refmap(k,name,f) for k,name,f in [(0,'front',0),(23,'diagonal',0),(96,'rear',0),(187,'diagonal',1)]}
colors=np.load('f11/color.npy')
colors=sum(np.roll(colors,j,axis=0) for j in range(-3,4))/7
target=np.clip(np.std(hp(gray(thumb(read(base/'05-nano-omni/front.jpg'),720)).astype('f'))[425:490,200:275]),3.6,6.2);print(target)
@lru_cache(14)
def Y(i):return gray(frame(i)).astype('f')
def render(i):
 x=frame(i);y=Y(i);m=mask(x)
 k=min(anchors,key=lambda j:abs((j-i+120)%240-120))
 dist=(k-i+120)%240-120
 radius=24 if k==96 else 19
 weight=max(0,np.cos(min(1,abs(dist)/radius)*np.pi/2))**2
 coord=grid
 total=np.zeros_like(grid)
 num=np.zeros_like(y);den=np.ones_like(y)*2
 for s in (-1,1):
  path=grid
  for n in range(1,max(5,abs(dist) if weight>.001 and s*dist>0 else 0)+1):
   path=path+rem(F(i+s*(n-1),s),path)
   if n<=5:total+=(path-grid)*[0,.14,.12,.1,.08,.06][n]
   if n<=2:
    t=rem(Y((i+s*n)%240),G+full(path-grid)*2)-y
    valid=np.exp(-t*t/115)*(.95 if n==1 else .62)
    num+=valid*t;den+=valid
   if n*s==dist:coord=path
 delta=blur(total,3)
 delta*=np.minimum(1,1.6/(np.linalg.norm(delta,axis=2)+.001))[:,:,None]
 luma=num/den
 if weight>.001:
  offset,detail,conf=anchors[k]
  mapping=G+full(coord-grid)*2
  delta-=.68*weight*rem(offset,coord)
  ref=rem(detail,mapping)
  luma+=weight*rem(conf,mapping)*np.clip(1.25*ref-.68*hp(y),-10,10)
 # Normalize local rib contrast to a reference sample.
 amp=np.sqrt(blur(hp(y)**2,3)+.1)
 luma+=np.clip(target/amp-1,-.08,.32)*hp(y)*np.clip((amp-1)/1.6,0,1)
 bias=np.clip((np.median(colors,0)-colors[i])*.58,-4,4)
 corrected=x.astype('f')+blur(m,1.2)[:,:,None]*(luma[:,:,None]+np.float32(bias))
 return cv.remap(np.uint8(np.clip(np.rint(corrected),0,255)),G-2*full(delta),None,cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE)
if __name__=='__main__':
 for i in range(240):
  im=render(i)
  (dest/'kare'/('%03d.webp'%i)).write_bytes(cv.imencode('.webp',im,[cv.IMWRITE_WEBP_QUALITY,97])[1].tobytes())
  if i%40==0:print(i,flush=True)

