import cv2 as cv,numpy as np
from pathlib import Path
base=Path('../outputs/Sütyen 3D')
out=base/'10-gelistirilmis'
def frames():
 cap=cv.VideoCapture(str(base/'05-nano-omni/tur.mp4'))
 while True:
  ok,im=cap.read()
  if not ok:break
  yield im[:,280:1000].copy()
 cap.release()
def bounds(im):
 mask=cv.medianBlur(cv.inRange(cv.subtract(im[:,:,2],im[:,:,0]),24,255),5)
 return cv.boundingRect(mask)
if __name__=='__main__':
 boxes=[];thumb=[]
 for i,im in enumerate(frames()):
  boxes.append(bounds(im));thumb.append(cv.resize(im,(180,180),interpolation=cv.INTER_AREA))
 boxes=np.array(boxes);thumb=np.array(thumb)
 delta=np.abs(thumb.astype(float)-np.roll(thumb,1,axis=0)).mean((1,2,3))
 for k in range(0,len(boxes),10):print(k,boxes[k],delta[k:k+10].round(1))
 print('range',boxes.min(0),boxes.max(0),len(boxes))
 cv.imwrite('inspect10.jpg',np.vstack([np.hstack(thumb[a:a+6]) for a in [0,6,12,222,228,234]]))
 np.savez('measure.npz',boxes=boxes,thumb=thumb,delta=delta)
