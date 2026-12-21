import cv2,numpy as np,sys
p='../15-studyo/'
n=sys.argv[1]
c=cv2.VideoCapture(p+n+'.mp4')
print([c.get(i) for i in (3,4,5,7)])
a=[]
for i in range(16):
 c.set(1,int(i*(c.get(7)-1)/15));ok,x=c.read();h,w=x.shape[:2];a.append(cv2.resize(x[:,(w-h)//2:(w+h)//2],(194,194),interpolation=3))
cv2.imwrite(n+'.jpg',np.vstack([np.hstack(a[j:j+4]) for j in range(0,16,4)]))
