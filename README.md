# Kırmızı · Nano Banana 3 ve Gemini Omni

[Ürünü döndür](21-omni/index.html) · [Ham video](21-omni/Omni.mp4) · [Üretim notları](21-omni/README.md)

# Kırmızı · 180 karelik mankensiz deneme

[360° ve gerçek çekim](20-tur/index.html) · [Video](20-tur/Tur.mp4) · [Yöntem ve sınırlamalar](20-tur/README.md)

# Kırmızı · Gerçek çekimden ayrılan detaylar

[Karşılaştırma](18-dekupe/index.html) · [8 saniyelik tur](18-dekupe/Detay.mp4) · [Askı ve halka](18-dekupe/Aski.mp4)

Yakın çekim çalışması. Ürünün görünen dış yüzeyi renk maskesiyle mankenden ayrıldı. Yeni kumaş, iç astar veya ara açı üretilmedi. Mankenin örttüğü ve kadraj dışında kalan kısımlar gösterilmez. İnce kenarlarda maske kayıpları olabilir. Önceki GLB bu videoda kullanılmadı.

Karşılaştırma sayfası eşleştirilmiş 120 açı gösterir. MP4 dosyasında 480 ayrı kaynak karesi vardır. Kadraj arka kopçaya doğru daralır. Maskenin tamamen opak olduğu alanlarda yeniden boyutlandırma ve video sıkıştırması öncesi kaynak renkleri kodda doğrulanır.

Python, NumPy ve OpenCV ile aynı çalışma dizininden select_frames.py dosyasına kaynak MOV yolunu verin, sonra video.py çalıştırın. strap.py kaynak MOV yolunu alır. prod18 ve strap18 PNG dizileri 60 fps H.264 olarak kodlanır. Kaynak MOV repoya eklenmez.

# Kırmızı · Mankensiz 3B model

[İnteraktif görünüm](17-kirmizi/index.html) · [Video](17-kirmizi/Kirmizi.mp4) · [GLB](17-kirmizi/Kirmizi.glb) · [Çekimi incele](16-gercek/index.html)

17-kirmizi/index.html dosyası indirildikten sonra WebGL destekli tarayıcıda çevrimdışı çalışır. Sürükleyerek her yönden inceleyebilir, iki parmakla veya tekerlekle yakınlaştırabilirsiniz.

Bu sürümde önceki parametrik kalıp kırmızı ürünün çekimine göre yeniden düzenlendi. Dış kumaş ve askı renkleri 16-gercek turunun 030 ve 060 numaralı karelerinden UV koordinatlarıyla örneklenir. İki kap aynı kumaş alanını simetrik kullanır. İç astar, görünmeyen bölgeler ve bağlantılar yaklaşık modellenmiştir. Üretim ölçüsü veya üç boyutlu tarama değildir. Manken ve satış etiketi gösterilmez.

Modeli yeniden oluşturmak için Blender Python 4.5 ile model.py dosyasını çalıştırın. Paketleme için Node.js, three ve esbuild kurulu ortamda pack.cjs dosyasını çalıştırın. Sonuçta GLB ve görüntüleyici index.html içine gömülür. Video aynı modelin 0,6° aralıklarla alınmış 600 görünümünden oluşur.

# Kırmızı · Gerçek çekim

[240 karelik turu aç](16-gercek/index.html) · [Pudra ürün sayfası](index.html)

Klasör yapısını koruyarak 16-gercek/index.html dosyasını açın. Sürükleme, ok tuşları, otomatik oynatma ve yakınlaştırma desteklenir. Bu görünüm tek eksenli bir fotoğraf dizisidir. Çekimdeki manken ve etiket korunur.

Kaynak video 2160 × 3840, yaklaşık 120 fps. Dönüş hızı değiştiği için kareler optik akışla ölçülen harekete göre seçildi. Açı değerleri yaklaşık. Bazı kenarlar kaynak videoda kadrajın dışında. Alt köşelerdeki el ve masa görüntüsünü azaltmak için arka plana renk maskesi uygulandı. Ses ve ham video dahil edilmedi.

Aynı çekimden yeniden üretmek için Python, NumPy ve OpenCV ile 16-gercek dizininde `python export.py IMG_2453.MOV` çalıştırın. speed.npy bu çekime özel hareket ölçümlerini içerir.

# Pudra · Ürün stüdyosu

[360° görünümü aç](15-studyo/index.html) · [Ürün sayfası](index.html) · [Geometri karşılaştırması](14-karsilastirma/index.html)

Repoyu indirip arşivi çıkardıktan sonra tarayıcıda **15-studyo/index.html** dosyasını açın. Kurulum gerekmez. GitHub dosya önizlemesi HTML çalıştırmaz.

Yatay sürükleme, dokunma, ok tuşları, otomatik oynatma ve yakınlaştırma desteklenir. Gerçek fotoğrafı açıp tura döndüğünüzde aynı açıyı görürsünüz.

## Görüntüler

- **Gerçek çekimler** için [orijinallere](01-orijinaller/) bakın. Dört pudra çekimi [fotoğraf bölümünde](05-nano-omni/ref/) de yer alıyor.
- **15-studyo** altında Nano Banana ile orijinal fotoğraflardan oluşturulan ön ve arka görseller, iki referans tablosu, beş Gemini videosu ve seçilen iki tur var. Bunlar görsel canlandırmadır. Gerçek ürünün ölçülmüş taraması veya üretim kalıbı değildir. Kumaş çizgileri, yan dikişler, askı ayarları ve kopça farklılaşabilir.
- **4. video** iki yan profili ve arka görünüşü içerir. İlk iki kare dışarıda bırakıldı. Ön görünüme dönerken askılar hafifçe kayabilir. **3. video** yarım dönüş sağlar. İkinci yarı görüntüleyicide yatay yansıtılır. İlk videoda sehpa, ikincide çift görüntü, beşincide kesmeler görüldüğü için bu üçü arşivde tutulur.
- **12–14** klasörleri önceki gerçek 3B dosyaları ve karşılaştırmaları içerir. **kaynak** önceki çalışmaların betik arşividir. Bazı eski betikler orijinal çalışma ortamına, ara dosyalara ve ayrıca yüklenen paketlere bağlıdır.

## Güncel turu yeniden hazırlamak

Python ortamına opencv-python ve numpy kurulduğunda repo kökünde aşağıdaki komut çalışır.

```sh
python 15-studyo/export.py
```

Betik mevcut WebP karelerini korur ve eksik olanları ilgili MP4 içinden çıkarır. Kareler videonun kare biçimli merkezinden alınır. Yeni ara görüntü üretilmez. Açılar yaklaşık görsel işaretler üzerinden belirlenir. Kameranın yüksekliği sabittir.


