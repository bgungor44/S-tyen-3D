# Kırmızı · 360° deneme

[Ürünü döndür](index.html) · [MP4](Tur.mp4)

36 gerçek açı 4K çekimden seçildi. refs klasöründeki altı kompozisyonda hücre sırası soldan sağa, sonra aşağı. Açı = 10 × (dosya numarası + 6 × hücre numarası). sheets aynı düzende mankensiz yapay zekâ çıktılarıdır. 17-kirmizi geometrisi silüet, görünürlük ve derinlik için kullanılıyor. Kumaş, kap, askı ve kopça birebir ürün ölçümü değildir. Etiket yeniden oluşturulmadı.

Ara kareleri tekrar üretmek için deponun yanındaki work klasörüne bu dizindeki üç betiği kopyalayın. Node, Chrome, playwright-core, Python, NumPy, OpenCV ve FFmpeg gerekir. Çekim kareleri seq20/00.jpg ile seq20/55.jpg arasında iki haneli dosya adında (ilk hane kompozisyon, ikinci hane hücre) saklanır. Yalnızca mankensiz turu üretmek için build20.py içinde gerçek kareleri yazan if i%5 bloğunu atlayabilirsiniz.

    node render20.cjs 180 640
    node depth20.cjs 180 640
    python build20.py
    ffmpeg -framerate 24 -i video20/%03d.png -vf "scale=640:640:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -crf 15 -c:v libx264 -movflags +faststart -an ../S-tyen-3D/20-tur/Tur.mp4
