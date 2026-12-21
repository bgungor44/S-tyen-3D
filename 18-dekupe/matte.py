from pathlib import Path
import cv2 as cv,numpy as np
cv.setNumThreads(2)
base=Path(__file__).parent
def source(i):
 return cv.imread('take18/%03d.jpg'%i)[1120:2740]
def matte(f,i):
 b,g,r=cv.split(f)
 # Chroma key on the red garment in the recording
 m=cv.inRange(cv.cvtColor(f,cv.COLOR_BGR2HSV),(0,101,42),(5,255,255))|cv.inRange(cv.cvtColor(f,cv.COLOR_BGR2HSV),(166,100,42),(180,255,255))
 m[cv.subtract(g,b)>5]=0
 m[(r<118)&(cv.subtract(r,g)<cv.add(g,14))]=0
 tag=(i<107 or i>=404)
 if tag:
  dark=cv.inRange(f,(0,0,0),(135,101,105))
  dark[:686]=0;dark[1250:]=0
  dark |= cv.inRange(f,(0,45,0),(110,180,65)) & cv.compare(g,cv.add(r,12),cv.CMP_GT)
  m|=dark
 k=cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7))
 m=cv.morphologyEx(m,cv.MORPH_CLOSE,k)
 m=cv.morphologyEx(m,cv.MORPH_OPEN,k)
 n,l,s,_=cv.connectedComponentsWithStats(m)
 keep=(s[:,4]>5000)&(s[:,1]+s[:,3]>615)
 keep[(s[:,1]>1250)|(s[:,1]+s[:,3]<950)]=False;keep[0]=False
 m=keep[l].astype('uint8')*255
 cs,_=cv.findContours(m,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
 cv.drawContours(m,[c for c in cs if cv.contourArea(c)<(19000 if tag else 520)],-1,255,-1)
 return cv.GaussianBlur(cv.erode(m,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3))),(9,9),1.8)
def composite(f,m):
 bg=np.full_like(f,249)
 return cv.blendLinear(f,bg,m.astype('f')/255,1-m.astype('f')/255)
def check(ids,n=4,w=300):
 ims=[]
 for i in ids:
  f=source(i)
  m=matte(f,i)
  c=cv.resize(composite(f,m),(w,w*3//4),interpolation=cv.INTER_AREA)
  cv.putText(c,str(i),(w//2-15,25),0,.56,(0,0,0),1)
  ims.append(c)
 cv.imwrite('key18.jpg',np.vstack([np.hstack(ims[j:j+n]) for j in range(0,len(ims),n)]),[cv.IMWRITE_JPEG_QUALITY,95])



