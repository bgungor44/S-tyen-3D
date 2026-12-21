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
