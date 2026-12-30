# Kredi Müşterisi Segmentasyonu

**Alan:** Kümeleme  
**Not defteri:** [`credit-customer-segmentation.ipynb`](credit-customer-segmentation.ipynb)

## Amaç

Bu çalışmanın amacı, 1.000 müşterinin demografik ve kredi kullanım özelliklerini KMeans ile anlamlı müşteri segmentlerine ayırmaktır. Kategorik değişkenler sayısal veya ikili biçime dönüştürülmüş, farklı küme sayıları silhouette skoru ve dirsek grafiğiyle karşılaştırılmış, ardından StandardScaler ile ölçeklendirilen veri üç kümede incelenmiştir.

## Sonuç

Ham veride üç küme için silhouette skoru yaklaşık 0,59 hesaplandı. `k=2` ile `k=9` arasındaki taramada en yüksek değer `k=2` için yaklaşık 0,62, `k=3` için yaklaşık 0,59 oldu. StandardScaler sonrası üç kümenin ortalamaları yaş (yaklaşık 41,9-43,9), cinsiyet, eğitim, çalışma durumu, kredi kullanımı, gelir ve kredi tutarı bakımından birbirine çok yakın çıktı. Kümelerin belirgin biçimde ayrışmaması, mevcut değişken seti ve `k=3` seçiminin anlamlı segmentasyon için yeterli olmadığını gösteriyor. Daha açıklayıcı sonuç için değişken seçimi, özellik mühendisliği ve farklı kümeleme yaklaşımları denenmelidir.

---

[Ana proje kataloğuna dön](../../../README.md)
