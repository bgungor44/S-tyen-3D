import cv2 as cv,numpy as np,sys
from pathlib import Path
root=Path(__file__).resolve().parent
def select(n=480):
 s=np.load(root.parent/'16-gercek/speed.npy')
 s=np.maximum(0,np.convolve(s,[.1,.2,.4,.2,.1],'same'))
 marks=[65,220,414,625,710]
 ids=[]
 for a,b in zip(marks,marks[1:]):
  dist=np.r_[0,np.cumsum(s[a:b])]
  ids.extend(np.interp(np.arange(n//4)*dist[-1]*4/n,dist,np.arange(a,b+1)))
 return np.round(np.roll(ids,-n//2)*6).astype(int)+6600
if __name__=='__main__':
 ids=select()
 print(len(set(ids)),flush=True)
 d=Path('take18');d.mkdir(exist_ok=True)
 cap=cv.VideoCapture(sys.argv[1]);cap.set(1,int(ids.min()))
 for k in range(ids.min(),ids.max()+1):
  assert cap.grab()
  if k in ids:
   im=cap.retrieve()[1]
   for i in np.where(ids==k)[0]:
    assert cv.imwrite(str(d/f'{i:03}.jpg'),im[480:3360],[cv.IMWRITE_JPEG_QUALITY,98,cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    if i%60==0:print(i,flush=True)
