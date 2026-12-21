from matte import *
import sys
cap=cv.VideoCapture(sys.argv[1])
cap.set(1,10562)
d=Path('strap18');d.mkdir(exist_ok=True)
for i in range(180):
 ok,im=cap.read()
 assert ok
 # Follow the recorded buckle without modifying the garment.
 x=round(580+5.76*i)
 top=round(1360+330*(1-np.cos(np.pi*i/179)))
 f=im[top:top+1300,x-520:x+520]
 hsv=cv.cvtColor(f,cv.COLOR_BGR2HSV)
 m=cv.inRange(hsv,(0,96,42),(5,255,255))|cv.inRange(hsv,(165,93,42),(180,255,255))
 b,g,r=cv.split(f)
 m[cv.subtract(g,b)>5]=0
 m[(r<118)&(cv.subtract(r,g)<cv.add(g,14))]=0
 k=cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5))
 m=cv.morphologyEx(m,cv.MORPH_CLOSE,k)
 m=cv.morphologyEx(m,cv.MORPH_OPEN,k)
 n,l,s,_=cv.connectedComponentsWithStats(m)
 keep=s[:,4]>1000;keep[0]=False
 m=keep[l].astype('uint8')*255
 m=cv.GaussianBlur(m,(7,7),1.6)
 out=composite(f,m)
 cv.imwrite(str(d/f'{i:03}.png'),out,[cv.IMWRITE_PNG_COMPRESSION,1])
