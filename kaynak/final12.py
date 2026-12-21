from pathlib import Path
p=Path('model12.py');s=p.read_text().replace('export_tangents=True','export_tangents=True,export_vertex_color="ACTIVE"')
p.write_text(s)
p=Path('view12.js')
s=p.read_text().replace('c.autoRotateSpeed=1.65','c.autoRotateSpeed=2.2').replace('let redraw=true','let redraw=true,last=performance.now()').replace('c.update();if(split)sync()', 'let now=performance.now();c.update(Math.min(.08,(now-last)/1000));last=now;if(split)sync()')
p.write_text(s)
d=Path('../outputs/Sütyen 3D')
p=d/'index.html'
s=p.read_text('utf-8-sig')
if '12-model/index.html' not in s:
 tag='<p><a style="color:#67263e;font-weight:600" href="11-doku/index.html">'
 assert tag in s
 p.write_text(s.replace(tag,'<p><a href="12-model/index.html" style="background:#622338;color:white;display:inline-block;text-decoration:none;border-radius:28px;padding:12px 19px">3B modeli incele ve karşılaştır ↗</a></p>'+tag),'utf-8')
p=d/'12-model'/'Kullanim.txt'
p.write_text("""PUDRA  |  3B ürün stüdyosu

12-model klasöründeki index.html dosyasını güncel Chrome veya Edge ile açın. WebGL 2 gerekir. Model sayfaya gömülüdür. Karşılaştırma için yanındaki 10-gelistirilmis/kare klasör yapısını koruyun.

Modeli sürükleyin. Fare tekerleğiyle yakınlaşın, sağ tuşla kaydırın. Ön düğmesi başlangıç kadrajına döndürür. 240 kareyle karşılaştır düğmesi yatay dönüşü senkronize eder. Videodaki hız değişimleri nedeniyle açılar yaklaşık eşleşir.

Pudra.glb web ve 3B uygulamalar içindir. Pudra.blend düzenlenebilir Blender 4.5 projesidir. Dokular iki dosyada da paketlidir.

240 yapay zekâ video karesinden çıkarılan siluetler 180 × 180 örnekleme alanında ölçüldü. Colab Tesla T4 analizinde en geniş kesit yaklaşık 137,79 × 116,43 birim çıktı. Tepe ve taban çevresindeki kesitler formu kurmak için rehber olarak kullanıldı. Ölçek tahminidir. Model katalog görselleştirmesi içindir, ölçülü üretim kalıbı değildir. Fitilli malzemede gerçek kumaşın yakın çekiminden iplik ayrıntısı ve düzenli yivler birlikte kullanıldı. Askı, astar, kopça ve işlemenin gizli bölgeleri yorumlanarak oluşturuldu.

Pudra240.npz dosyasında ürün maskeleri ve açı tahminleri bulunur. Analizi tekrarlamak için bu dosyayı Tesla T4 bağlı Colab defterinin oturum depolamasına yükleyip defterdeki hücreyi çalıştırın. Görüntüleyici için Colab gerekmez.
""",'utf-8-sig')
