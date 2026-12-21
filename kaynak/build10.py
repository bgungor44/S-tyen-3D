from motion10 import *
import json
a=np.load('measure.npz')
b=a['boxes']
def smooth(x,n=4):
 w=np.hanning(n*2+1);return np.convolve(np.pad(x,n,mode='edge'),w/w.sum(),'valid')
y=b[:,1]+b[:,3]/2
dy=np.median(y)-smooth(y)
d=smooth(a['delta'][1:],9)[::-1]
ph=[0]
for l,r in zip([0,43,96,156],[43,96,156,240]):
 z=d[l:r] if r<240 else np.r_[d[l:],1.4]
 z=.35+.65*z/z.mean()
 ph.extend(ph[-1]+np.cumsum(z)/z.sum()/4)
(out/'phase.js').write_text('const phases='+json.dumps(np.round(ph[:-1],7).tolist())+';')
(out/'kare').mkdir(exist_ok=True)
cv.setNumThreads(3)
def shift(im,i):
 return cv.warpAffine(im,np.float32([[1,0,0],[0,1,dy[i]]]),(720,720),flags=cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE)
ends={};stats=[]
def save(i,im):
 gray=cv.cvtColor(im,cv.COLOR_BGR2GRAY).astype('float32')
 gain=np.clip((im[:,:,2].astype('float32')-im[:,:,0]-16)/24,0,1)
 boost=np.clip((gray-cv.GaussianBlur(gray,(0,0),1.15))*.62,-5,5)*gain
 im=np.uint8(np.clip(np.rint(im+boost[:,:,None]),0,255))
 (out/'kare'/('%03d.webp'%(239-i))).write_bytes(cv.imencode('.webp',im,[cv.IMWRITE_WEBP_QUALITY,94])[1].tobytes())
for i,im in enumerate(frames()):
 if 9<=i<=230 and (out/"kare"/("%03d.webp"%(239-i))).exists():continue
 im=shift(im,i)
 if i<9 or i>230:ends[i]=im
 else:save(i,im)
# Register only the loop boundary, taper correction smoothly. No frame mixing.
grid=np.indices((720,720),dtype='float32')[::-1].transpose(1,2,0).copy()
for j,k in [(0,239),(239,0)]:
 g=lambda i:cv.cvtColor(ends[i],cv.COLOR_BGR2GRAY)
 flow=cv.calcOpticalFlowFarneback(g(k),g(j),None,.5,4,45,5,7,1.5,0)
 flow=cv.GaussianBlur(np.clip(flow,-16,16),(0,0),9)
 for n in range(9):
  i=j+n*(1 if j==0 else -1)
  save(i,cv.remap(ends[i],grid+flow*float(.21*(1+np.cos(np.pi*n/9))),None,cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE))
print('vertical range',np.ptp(y),np.ptp(y+dy))
def read(i):return cv.imdecode(np.frombuffer((out/'kare'/('%03d.webp'%i)).read_bytes(),np.uint8),1)
print('seam',cv.absdiff(ends[0],ends[239]).mean(),cv.absdiff(read(0),read(239)).mean())

