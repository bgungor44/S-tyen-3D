from refs11 import *
cv.setNumThreads(4)
N=360
grid=np.indices((N,N),dtype='float32')[::-1].transpose(1,2,0).copy()
def rem(x,m):return cv.remap(x,m,None,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
def gray(x):return cv.cvtColor(x,cv.COLOR_BGR2GRAY)
def mask(x):return np.clip((x[:,:,2].astype('f')-x[:,:,0]-12)/20,0,1)
def feature(x):return np.uint8(np.clip(170*mask(x)+.65*(240-gray(x).astype('f')),0,255))
def blur(x,s):return cv.GaussianBlur(x,(0,0),s)
def flow(a,b):return dis.calc(a,b,None)
dis=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
if __name__=='__main__':
 xs=[thumb(frame(i),N) for i in range(240)]
 fs=list(map(feature,xs))
 means=[]
 for i,x in enumerate(xs):
  m=mask(x)>.8
  means.append(np.mean(x[m],axis=0))
  for sign in [-1,1]:
   f=flow(fs[i],fs[(i+sign)%240])
   np.save('f11/%d_%d'%(i,sign),np.int16(np.clip(f*128,-32760,32760)))
 np.save('f11/color',means)
 print(np.ptp(means,axis=0))
