from refs11 import *
import json
m=[]
for i in range(240):
 x=frame(i)
 mask=cv.medianBlur(cv.inRange(cv.subtract(x[:,:,2],x[:,:,0]),24,255),5)
 m.append(cv.resize(mask,(180,180),interpolation=cv.INTER_AREA)>120)
m=np.stack(m)
phase=json.loads((out/'phase.js').read_text().split('=')[1].strip(';'))
np.savez_compressed('Pudra240.npz',mask=m,angle=phase)
for i in [0,23,43,96,156,187,230]:
 print(i,[np.where(m[i,y:y+8].any(0))[0][[0,-1]].tolist() for y in (32,65,108,126,137)])
