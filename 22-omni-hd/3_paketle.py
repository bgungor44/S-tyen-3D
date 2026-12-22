"""İşlenen kareleri sayfanın çevrimdışı da açabildiği .js paketlerine koyar. Kullanım: python 3_paketle.py KARELER"""
import sys,json,base64,os
import numpy as np
from PIL import Image
src=sys.argv[1];N=180
b=lambda d,i:base64.b64encode(open(f'{src}/{d}/{i:03}.webp','rb').read()).decode()
for k in range(4):open(f'sd{k}.js','w').write(f'window.kareler[{k}]='+json.dumps([b('sd',i) for i in range(k,N,4)],indent=0))
os.makedirs('hd',exist_ok=True)
for k in range(36):open(f'hd/{k:02}.js','w').write(f'window.hdler[{k}]='+json.dumps([b('hd',i) for i in range(k*5,k*5+5)],indent=0))
g=[]
for i in range(N):
  y,x=np.where(np.array(Image.open(f'{src}/sd/{i:03}.webp'))[...,3]>128)
  g.append([x.min()/720,x.max()/720])
g=np.array(g);p=np.vstack([g[-4:],g,g[:4]]);g=np.stack([np.convolve(p[:,c],np.ones(9)/9,'valid') for c in(0,1)],1).round(4)
open('veri.js','w').write('// YON: sürükleme yönü. golge: her 2° için ürünün sol ve sağ sınırı (0–1)\nconst YON=1,golge='+json.dumps(g.tolist())+'\n')
