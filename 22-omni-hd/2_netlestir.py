"""720 px kareleri 1440 px'e çıkarır, beyaz fonu saydamlaştırır, rengi gerçek çekime yaklaştırır.
Kullanım: python 2_netlestir.py KARELER CIKTI realesr-general-x4v3.pth realesr-general-wdn-x4v3.pth [parca toplam]"""
import sys,os
import cv2,numpy as np,torch,torch.nn as nn,torch.nn.functional as F
from PIL import Image
src,out,A,B=sys.argv[1:5];part,parts=(int(x) for x in (sys.argv[5:7] or (0,1)))
torch.set_num_threads(max(1,4//parts));cv2.setNumThreads(1)
for d in('hd','sd'):os.makedirs(f'{out}/{d}',exist_ok=True)
class SR(nn.Module):
  def __init__(s):
    super().__init__();b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
    for _ in range(32):b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
    s.body=nn.ModuleList(b+[nn.Conv2d(64,48,3,1,1)])
  def forward(s,x):
    o=x
    for l in s.body:o=l(o)
    return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
ld=lambda p:torch.load(p,map_location='cpu',weights_only=True)['params']
a,b=ld(A),ld(B);net=SR();net.load_state_dict({k:.5*a[k]+.5*b[k] for k in a});net.eval()
@torch.inference_mode()
def x2(im):
  t=torch.from_numpy(im[...,::-1].copy()).permute(2,0,1)[None].float()/255
  o=net(t)[0].permute(1,2,0).clamp(0,1).numpy()[...,::-1]*255
  return cv2.resize(o,(im.shape[1]*2,im.shape[0]*2),interpolation=cv2.INTER_AREA)
def smooth(x,a,b):
  t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def one(im):
  red=im[...,2].astype(int)-im[...,1]>30
  y,x=np.where(red);y0,y1,x0,x1=max(0,y.min()-8),min(720,y.max()+9),max(0,x.min()-8),min(720,x.max()+9)
  cut=im[y0:y1,x0:x1]
  # Yapay netlik + kaynak kumaş dokusu; yalnız ağ çıktısı plastik görünüyor
  c=.55*x2(cut)+.45*cv2.resize(cut,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);g=c[...,1].copy();c=c+.55*(c-cv2.GaussianBlur(c,(0,0),1.6))
  # Fon: beyaza yakın ve yeterince büyük bölgeler (halka içleri dahil)
  n,lab,st,_=cv2.connectedComponentsWithStats((g>205).astype('u1'),connectivity=4)
  thick=np.zeros(n);np.maximum.at(thick,lab.ravel(),cv2.distanceTransform((g>205).astype('u1'),cv2.DIST_L2,5).ravel())
  keep=(st[:,4]>=60)&(thick>=2.8);keep[0]=False
  bg=keep[lab].astype('u1')
  # Askılar arasındaki incelen boşlukları, fona bağlı kaldıkça uçlarına kadar izle
  m,l2=cv2.connectedComponents((g>150).astype('u1'),connectivity=8)
  hit=np.zeros(m,bool);hit[np.unique(l2[bg>0])]=True;hit[0]=False
  bg=(hit[l2]&(cv2.dilate(bg,np.ones((3,3),'u1'),iterations=14)>0)).astype('u1')
  near=cv2.dilate(bg,cv2.getStructuringElement(2,(9,9)))>0
  alpha=np.where(near,1-smooth(g,90,226),1.)
  # Kenardaki beyaz karışımını çıkar: rengi hemen içerideki kumaştan al
  solid=((alpha>.97)&(cv2.dilate(bg,np.ones((5,5),'u1'))==0)).astype('f4')
  w=cv2.GaussianBlur(solid,(0,0),3)[...,None];inside=cv2.GaussianBlur(c*solid[...,None],(0,0),3)/np.maximum(w,1e-4)
  far=cv2.GaussianBlur(solid,(0,0),14)[...,None];wide=cv2.GaussianBlur(c*solid[...,None],(0,0),14)/np.maximum(far,1e-4)
  inside=np.where(w>.02,inside,wide)
  e=cv2.GaussianBlur((near&(alpha<.98)).astype('f4'),(0,0),1)[...,None];e=np.clip(e*1.6,0,1)
  c=c*(1-e)+inside*e
  # Beyazımsı lekeler: kırmızının içindeki beyaz payını yumuşakça sınırla
  mn=np.minimum(c[...,0],c[...,1]);lim=56.;ex=np.maximum(mn-lim,0);cut_=ex-ex/(1+ex/16)
  c=c-cut_[...,None]*np.array([.92,1,.7])
  # Gerçek çekimdeki daha doygun kırmızıya ölçülü yaklaşma
  l=c.mean(2,keepdims=True);c=l+(c-l)*1.06;c=c*np.array([1,.85,.97]);c[...,2]=255*(np.clip(c[...,2],0,255)/255)**.98
  full=np.zeros((1440,1440,4),'f4');full[...,:3]=(35,30,170)
  full[y0*2:y1*2,x0*2:x1*2,:3]=c;full[y0*2:y1*2,x0*2:x1*2,3]=alpha*255
  return np.clip(full+.5,0,255).astype('u1')
if __name__=='__main__':
  for f in sorted(os.listdir(src))[part::parts]:
    o=one(cv2.imread(f'{src}/{f}'));rgb=Image.fromarray(o[...,[2,1,0,3]],'RGBA');n=f[:3]
    rgb.save(f'{out}/hd/{n}.webp',quality=88,alpha_quality=90,method=5)
    rgb.resize((720,720),Image.LANCZOS).save(f'{out}/sd/{n}.webp',quality=80,alpha_quality=80,method=5)
