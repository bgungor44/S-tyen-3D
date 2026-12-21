# Run in the same directory as Omni.mp4
import cv2 as cv, numpy as np
from pathlib import Path
from json import dumps
Path('spin').mkdir(exist_ok=True)
v=cv.VideoCapture('Omni.mp4')
small=[]
for i in range(197):
 ok,a=v.read()
 assert ok and a.shape[:2]==(720,1280)
 if i<5:continue
 frame=a[:,280:1000]
 small.append(cv.resize(frame,(240,240),interpolation=cv.INTER_AREA).astype('f'))
 if i!=196:
  assert cv.imwrite(f'spin/{i-5:03}.webp',frame,[cv.IMWRITE_WEBP_QUALITY,93])
# Allocate a quarter turn of finger travel between each measured cardinal pose.
keys=[0,74,115,154,191]
delta=np.mean(np.abs(np.diff(np.array(small),axis=0)),axis=(1,2,3))
weights=np.maximum(0.8,np.convolve(np.pad(delta,2,mode='edge'),np.ones(5)/5,mode='valid'))
positions=[]
for q,(start,end) in enumerate(zip(keys,keys[1:])):
 d=np.r_[0,np.cumsum(weights[start:end])]
 positions.extend(((q+d[:-1]/d[-1])/4).round(7).tolist())
Path('angles.js').write_text('const total=191,direction=1,angles='+dumps(keys[:-1])+',positions='+dumps(positions)+';')
