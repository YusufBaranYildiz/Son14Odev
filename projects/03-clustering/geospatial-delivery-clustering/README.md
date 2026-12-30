# Coğrafi Teslimat Noktası Kümeleme

**Alan:** Kümeleme · Konum Analitiği  
**Not defteri:** [`geospatial-delivery-clustering.ipynb`](geospatial-delivery-clustering.ipynb)

## Amaç

Bu çalışmanın amacı, Zomato teslimat noktalarını konum ve operasyonel özelliklerine göre coğrafi kümelerde incelemektir. Ham veri Hindistan koordinat aralığı, eksik değerler ve aykırı biçimler bakımından temizlenmiş, sayısal değişkenler ölçeklendirilmiş ve KMeans ile farklı küme sayıları silhouette skoru üzerinden değerlendirilmiştir.

## Sonuç

Temizlik sonrası 37.918 kayıt ve 26 sütun kaldı. Üç küme için silhouette skoru 0,2494 hesaplandı. `k=2` ile `k=9` arasındaki taramada en yüksek değer `k=2` için 0,2605 oldu ve hiçbir küme sayısı güçlü bir ayrışma eşiğine ulaşmadı. Ölçeklendirilmiş veride üç küme etiketi üretilmiş olsa da düşük silhouette değerleri kümelerin iç içe geçtiğini ve operasyonel açıdan belirgin biçimde ayrışmadığını gösteriyor. Anlamlı sonuç için koordinat dönüşümü, farklı özellik mühendisliği ve yoğunluk tabanlı alternatifler denenmelidir.

---

[Ana proje kataloğuna dön](../../../README.md)
