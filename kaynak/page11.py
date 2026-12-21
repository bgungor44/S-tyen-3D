from refs11 import *
s=(out/'index.html').read_text(encoding='utf-8-sig')
s=s.replace('Önceki tur','Mevcut tur').replace('Geliştirilmiş tur','Doku denemesi').replace('phase.js','../10-gelistirilmis/phase.js')
s=s.replace("a?'kare/'+String(i).padStart(3,'0')+'.webp':'../08-omni/akici/v'+(96-i)+'.webp'","(a?'kare/':'../10-gelistirilmis/kare/')+String(i).padStart(3,'0')+'.webp'").replace('Math.round(pos*96)%96','index').replace('(i?240:96)','240').replace('load(0,(a+96+dir)%96)','for(let k=1;k<=5;k++)load(0,(a+240+k*dir)%240)')
s=s.replace('sağdaki turu','iki turu').replace('Pudra · 360° karşılaştırma','Pudra · Form ve doku').replace('Dokuya yaklaş','2× yakınlaştır').replace('w*.25,w*.39','w*.25,w*.39')
s=s.replace('</main>','<p>Solda mevcut 240 kare, sağda aynı karelerin hareket ve doku düzeltmesi uygulanmış hâli.</p></main>')
(dest/'index.html').write_text(s,encoding='utf-8')
for f,tag in [(base/'index.html','<a style="display:inline-block;margin:10px 0;background:#592f3c'),(out/'index.html','</main>')]:
 s=f.read_text(encoding='utf-8')
 if '11-doku/' not in s:
  assert tag in s
  link=('' if f.parent==base else '../')+'11-doku/index.html'
  s=s.replace(tag,'<p><a style="color:#67263e;font-weight:600" href="'+link+'">240 kare · Form ve doku karşılaştırması ↗</a></p>'+tag,1)
  f.write_text(s,encoding='utf-8')
