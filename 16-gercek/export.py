from pathlib import Path
import cv2 as cv,numpy as np,sys
def choose():
 s=np.load(Path(__file__).with_name('speed.npy'))
 s=np.maximum(0,np.convolve(s,[.2,.6,.2],'same'))
 marks=[65,220,414,625,710]
 ids=[]
 for a,b in zip(marks,marks[1:]):
  dist=np.r_[0,np.cumsum(s[a:b])]
  ids.extend(np.interp(np.arange(60)*dist[-1]/60,dist,np.arange(a,b+1)))
 return np.round(np.roll(ids,-120)*6).astype(int)+6600
def clean(im):
 # Remove table and hands only outside the torso below the cups.
 h,w=im.shape[:2]
 y0=int(h*.744)
 rows=im[y0:]
 b,g,r=cv.split(rows.astype(np.int16))
 mask=((r-b>38)&((g-b>28)|((g<r*.45)&(r>95)))).astype('uint8')
 mask=cv.morphologyEx(mask,cv.MORPH_OPEN,np.ones((5,5),np.uint8))
 x=np.arange(w)
 l=np.argmax(mask,axis=1)[:,None]
 rr=np.argmax(mask[:,::-1],axis=1)[:,None]
 weight=np.clip(np.maximum(l-x,rr-x[::-1])/4,0,1)*np.clip(np.arange(len(rows))[:,None]/(h*.052),0,1)
 rows[:]=np.round(rows+weight[:,:,None]*([185,174,168]-rows))
 return im
if __name__=='__main__':
 out=Path(__file__).parent/'frames'
 out.mkdir(exist_ok=True)
 cap=cv.VideoCapture(sys.argv[1])
 ids=choose()
 assert len(set(ids))==240
 cap.set(1,int(ids.min()))
 for k in range(ids.min(),ids.max()+1):
  assert cap.grab()
  if k in ids:
   i=int(np.where(ids==k)[0][0])
   im=cap.retrieve()[1][480:3360]
   im=clean(cv.resize(im,(1200,1600),interpolation=cv.INTER_AREA))
   assert cv.imwrite(str(out/f'{i:03}.webp'),im,[cv.IMWRITE_WEBP_QUALITY,91])
   if i%30==0:print(i,flush=True)

