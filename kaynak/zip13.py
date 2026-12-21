from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib
base=Path('../outputs/Sütyen 3D');d=base/'13-atolye'
f=base/'index.html';s=f.read_text('utf-8')
tag='<p><a href="12-model/index.html"'
assert tag in s
if '13-atolye/index.html' not in s:
 s=s.replace('3B modeli incele ve karşılaştır ↗','İlk 3B model ve 240 kare ↗').replace(tag,'<p><a href="13-atolye/index.html" style="display:inline-block;padding:12px 19px;border-radius:28px;background:#492432;color:white;text-decoration:none">İki 3B modeli karşılaştır ↗</a></p>'+tag)
 f.write_text(s,'utf-8')
(d/'Karsilastirma.jpg').write_bytes(Path('full13.jpg').read_bytes())
(d/'Kullanim.txt').write_text("""Pudra • İki 3B model

Arşivi açıp index.html dosyasına çift tıklayın. Her iki model sayfaya gömülüdür. İnternet veya bir Colab oturumu gerekmez. WebGL 2 destekleyen bir tarayıcı kullanın.

Ekrandaki modellerden birini sürükleyince ikisi de aynı kamerayla döner. Yakınlaşmak için tekerleği, iki parmağınızı veya + ve − düğmelerini kullanın. Sağ tuşla kadrajı taşıyabilirsiniz. Yan bant, Askı, Kumaş ve Nakış düğmeleri iki modelde de aynı noktaya yaklaşır. Sıfırla ön görünüme döner. Dar ekranlarda ilk model üstte, yeni model altta görünür.

Pudra-II.glb web için yeni 3B varlıktır. Pudra-II.blend düzenlenebilir Blender 4.5 dosyasıdır. Görsel malzemeler paketlenmiştir. İki model de katalog amaçlıdır. Üretim kalıbı veya gerçek ölçülerin birebir taraması değildir.

Yeni modelin kaplarındaki fitiller ve astar önceden oluşturulmuş ön ve arka stüdyo referanslarından UV eşlemeyle alınmıştır. Bant ve askıların mikro dokusu fiziksel ürünün yakın çekiminden örneklenmiştir. Metal aksam, kanatlar, kap profili ve kapalı bölgeler referanslara göre yorumlanmıştır.
""",'utf-8-sig')
assert hashlib.sha256((base/'12-model/Pudra.glb').read_bytes()).hexdigest().upper()=='E08A1D1D5C68515E6FAD51282272E7B910E61475DF3B8C4070F4F018AA76037B'
z=base/'Pudra-II.zip'
with ZipFile(z,'w',ZIP_DEFLATED,compresslevel=5) as a:
 for p in d.iterdir():
  if p.is_file():a.write(p,p.name)
 a.write('node_modules/three/LICENSE','Three-LICENSE.txt')
with ZipFile(z) as a:assert a.testzip() is None
print(z.stat().st_size)
