"""Omni.mp4 karelerini 180 eşit açıya (2°) yeniden örnekler. Kullanım: python 1_ornekle.py Omni.mp4 CIKTI RIFE_MODEL_KLASORU"""
import sys,os
import cv2,numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from rife_ncnn_vulkan_python import Rife
video,out,model=sys.argv[1:];os.makedirs(out,exist_ok=True)
N,FIRST,LAST=180,5,195          # ham videoda dönüşün ilk ve son karesi
KEYS=[5,79,120,159,196]         # ön, yan, arka, diğer yan, tekrar ön
v=cv2.VideoCapture(video);F=[]
for i in range(LAST+1):F.append(v.read()[1][:,280:1000])
# Yatay yüzey hareketi: kareler arası gerçek dönüş hızının ölçüsü
g=[cv2.resize(cv2.cvtColor(f,6),(360,360),interpolation=3) for f in F]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
s=[]
for i in range(FIRST,LAST):
  red=cv2.resize(F[i],(360,360),interpolation=3).astype(int);m=red[...,2]-red[...,1]>45
  s.append(np.abs(dis.calc(g[i],g[i+1],None)[...,0][m]).mean())
s=np.array(s+[s[-1]]);s=np.convolve(np.pad(s,4,mode='edge'),np.hanning(11)[1:-1]/np.hanning(11).sum(),'valid')
c=np.r_[0,np.cumsum(s)];k=c[np.array(KEYS)-FIRST]
# Çeyrek dönüşlerde sabitlenen, aralarda hızı sıçramayan açı eğrisi
ang=PchipInterpolator(k,[0,90,180,270,360])(c)
print('kare basina derece',np.diff(ang).round(2).tolist())
raw=np.arange(FIRST,LAST+2);F.append(F[FIRST])   # 196 = başlangıç karesi, dikiş RIFE ile kapanır
r=Rife(gpuid=-1,model=os.path.abspath(model),num_threads=4,width=736,height=736)
pad=lambda a:cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_REPLICATE)
real=0
for n in range(N):
  p=np.interp(n*360/N,ang,raw);i=int(p);t=p-i
  if t<.12:o=F[i];real+=1
  elif t>.88:o=F[i+1];real+=1
  else:o=np.asarray(r.process_cv2(pad(F[i]),pad(F[i+1]),float(t))).reshape(736,736,3)[8:-8,8:-8]
  cv2.imwrite(f'{out}/{n:03}.png',o)
print('ham kare',real,'ara kare',N-real)
