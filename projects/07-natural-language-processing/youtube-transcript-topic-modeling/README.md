# YouTube Transkriptinde Konu Modelleme ve Bölütleme

**Alan:** Doğal Dil İşleme · Konu Modelleme  
**Not defteri:** [`youtube-transcript-topic-modeling.ipynb`](youtube-transcript-topic-modeling.ipynb)

## Amaç

Bu çalışmanın amacı, `HAYATIN ANLAMI` başlıklı yaklaşık dört saatlik YouTube videosunun transkriptini temizleyip konu modellemesiyle otomatik bölümlere ayırmak ve her bölüm için anahtar kelimelere dayalı başlık üretmektir. Transkript dakikalara dönüştürülmüş, Türkçe karakterler normalize edilmiş, bağlantılar, noktalama ve gereksiz kelimeler ayıklanmış, Snowball kök bulucu uygulanmış, TF-IDF matrisi üzerinde NMF ile 10 konu çıkarılmıştır.

## Sonuç

Temizlenen transkript 279 dakikalık metne dönüştü ve `(1, 2)` aralıklı kelime gruplarıyla oluşturulan TF-IDF matrisi 279 satır ile 3.162 terimden oluştu. NMF modeli 10 konu üretti. Konuların başlık kelimeleri arasında `inanç`, `kitap`, `ayet`, `yağmur`, `bitki`, `bilimsel`, `tesadüf`, `tanrı` ve `ilah` gibi videonun felsefi ve dinî tartışmalarını yansıtan terimler yer aldı. Beş dakikalık yuvarlanan ortalama ve konu değişimleri kullanılarak en az üç dakika süren 37 bölüm ayrıldı. Bölüm başlıkları ilgili konuda en sık geçen kelimelerden türetildiği için içeriği kısmen özetliyor ancak insan tarafından anlamlandırılması gerekiyor. NMF eğitimi yakınsama uyarısı verdiği için daha fazla iterasyon, farklı konu sayıları ve bölüm sınırlarının insan değerlendirmesiyle karşılaştırılması sonucu iyileştirebilir.

---

[Ana proje kataloğuna dön](../../../README.md)
