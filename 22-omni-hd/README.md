# Kırmızı · 21-omni'nin HD sürümü

[Ürünü döndür](index.html) · [Video](Tur.mp4) · [Önceki sürüm](../21-omni/index.html)

Kaynak yalnızca `21-omni/Omni.mp4`; o klasör değiştirilmedi. index.html internet olmadan da açılır.

| | 21-omni | 22-omni-hd |
|---|---|---|
| Çözünürlük | 720 × 720 | dönerken 720, durunca ve yakınlaştırınca 1440 × 1440 |
| Kareler | 191, önde sık, yanlarda seyrek | 180, her 2° için bir kare |
| Fon | gri kare görünür | saydam, seçilebilir zemin ve gölge |
| Hareket | sürükleme | sürükleme, süzülme, oynatma, iki parmakla yakınlaştırma |

1. `1_ornekle.py` dönüş hızını optik akışla tahmin eder, eksik açıları RIFE 4.6 ile üretir, son kareyi ilk kareye bağlar. 54 kare doğrudan ham videodan, 126 kare ara kare.
2. `2_netlestir.py` Real-ESRGAN (realesr-general-x4v3) çıktısını kaynak dokuyla harmanlar, fonu ayırır, beyazımsı lekeleri azaltır, rengi 16-gercek çekimine yaklaştırır.
3. `3_paketle.py` sayfanın okuduğu paketleri yazar.
4. `4_video.py` Tur.mp4 dosyasını yazar (1080 × 1080, 30 fps, iki tur).

Gerekenler: numpy, scipy, opencv, torch, Pillow, rife-ncnn-vulkan-python-tntwise.

Sınırlar: Açılar tahmindir. Netleştirme yeni ölçüm eklemez; kopça, tokalar, fiyonk ve fitil sayısı yapay zekâ yorumudur ve gerçek ürünle birebir doğrulanmadı.
