from matte import *
from concurrent.futures import ThreadPoolExecutor
import math
def frame(i):
 f=source(i)
 m=matte(f,i)
 # Camera tracks the narrower back closure. Use identical crops on both layers.
 a=i*math.pi/240
 back=((1-math.cos(a))/2)**2
 width=round(2160-770*back)
 h=round(width*2/3)
 y=round(740+345*back+98*math.sin(a)**2)
 y=max(h//2,min(y,1620-h//2-1))
 x=(2160-width)//2
 for seam,dx,dy,span in [(23,0,-13,4),(24,0,10,4),(25,0,6,4),(240,-15,18,25),(375,-14,23,15)]:
  delta=i-seam+.5
  if abs(delta)<span:
   ease=math.copysign(.25*(1+math.cos(math.pi*delta/span)),delta)
   x+=round(dx*ease);y+=round(dy*ease)
 region=np.s_[y-h//2:y-h//2+h,x:x+width]
 f=f[region];m=m[region]
 out=composite(f,m)
 assert (out[m==255]==f[m==255]).all()
 z=cv.resize(out,(1920,1280),interpolation=cv.INTER_LANCZOS4)
 cv.imwrite('prod18/%03d.png'%i,z,[cv.IMWRITE_PNG_COMPRESSION,1])
 if i%4==0:
  for path,img in [('original',f),('cut',out)]:
   cv.imwrite(str(base/path/('%03d.webp'%(i//4))),cv.resize(img,(1080,720),interpolation=cv.INTER_AREA),[cv.IMWRITE_WEBP_QUALITY,89])
 cv.imwrite('audit18/%03d.jpg'%i,cv.resize(z,(300,200),interpolation=cv.INTER_AREA))
 if i%60==0:print(i,flush=True)
if __name__=='__main__':
 for d in [base/'cut',base/'original',Path('prod18'),Path('audit18')]:d.mkdir(exist_ok=True)
 with ThreadPoolExecutor(4) as pool:list(pool.map(frame,range(480)))


