"""Export existing frames only. Map approximate yaw from landmarks, without morphs or interpolation of pixels."""
import cv2, numpy as np, json
from pathlib import Path
base=Path(__file__).resolve().parent
variants=[
(4,'Tam dönüş · 4. çekim',False,[2,41,63,82,98,116,129,139,148,160,174,185,195,207,218,229,240],'İki yan profil de videodan. Yatay sürükle. Açılar yaklaşık, yan bant ve askılarda küçük farklar görülebilir.'),
(3,'Yarım tur · Simetrik',True,[0,40,69,95,120,144,168,194,226],'İlk yarı videodan, ikinci yarı aynalanmış. Kopça yönünü gerçek arka çekimden kontrol et.')]
tours=[]
for n,name,mirror,marks,note in variants:
 folder=base/('v%d'%n)
 folder.mkdir(exist_ok=True)
 c=cv2.VideoCapture(str(base/('tur%d.mp4'%n)))
 frames=[]
 for i in range(240):
  ok,im=c.read()
  assert ok
  if i<marks[0] or i>marks[-1]:continue
  path=folder/('%03d.webp'%i)
  if not path.exists():
   h,w=im.shape[:2];x=(w-h)//2
   assert cv2.imwrite(str(path),im[:,x:x+h],[cv2.IMWRITE_WEBP_QUALITY,94])
  frames.append(path.relative_to(base).as_posix())
 c.release()
 tours.append(dict(name=name,frames=frames,mirror=mirror,note=note,marks=[x-marks[0] for x in marks]))
(base/'frames.js').write_text('const tours='+json.dumps(tours,ensure_ascii=False),encoding='utf8')
