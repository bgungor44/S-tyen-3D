import cv2,numpy as np
p='../15-studyo/'
for name in ('tur1','tur2'):
 c=cv2.VideoCapture(p+name+'.mp4');a=[];prev=None;diff=[]
 for i in range(240):
  _,x=c.read();x=x[:,280:1000]; 
  if prev is not None:diff.append(round(np.mean(cv2.absdiff(prev,x)),2))
  prev=x
  if i%5:continue
  y=cv2.resize(x,(128,128),interpolation=3);cv2.putText(y,str(i),(2,13),0,.39,(60,20,20),1,cv2.LINE_AA);a.append(y)
 cv2.imwrite(name+'b.jpg',np.vstack([np.hstack(a[j:j+8]) for j in range(0,len(a),8)]))
 print(name,sorted(enumerate(diff),key=lambda z:-z[1])[:6])
