import numpy as np,trimesh,sys,cv2
from pathlib import Path
d=Path('../14-karsilastirma')
for f in d.glob('*.glb'):
 m=trimesh.load(f,force='mesh',process=False)
 v=m.vertices.copy()
 print(f.name,m.extents,len(v),m.visual.kind)
 if f.name.startswith('Trellis'):v=v[:,[0,2,1]];v[:,2]*=-1
 v=(v-(v.max(0)+v.min(0))/2)/np.ptp(v,axis=0).max()*190
 a=[]
 for i in range(8):
    t=np.pi*i/4
    z=v[:,2]*np.cos(t)+v[:,0]*np.sin(t)
    x=v[:,0]*np.cos(t)-v[:,2]*np.sin(t)
    pix=np.stack([x,-v[:,1]],1).round().astype(int)+140
    im=np.zeros((280,280),np.uint8)
    np.maximum.at(im,(pix[:,1],pix[:,0]),np.clip(145+z,45,255).astype(np.uint8))
    a.append(cv2.dilate(im,np.ones((3,3),np.uint8))[30:250,30:250])
 cv2.imwrite(f.stem+'.jpg',np.vstack([np.hstack(a[:4]),np.hstack(a[4:])]))
