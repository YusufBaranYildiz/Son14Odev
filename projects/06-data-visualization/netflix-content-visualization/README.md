# Netflix İçerik ve İzlenme Analizi

**Alan:** Veri Görselleştirme  
**Not defteri:** [`netflix-content-visualization.ipynb`](netflix-content-visualization.ipynb)

## Amaç

Bu çalışmanın amacı, Netflix içerik ve izlenme verilerini dil, içerik türü ve yıl boyunca keşfederek görsel bir özet sunmaktır. 24.812 kayıt temizlenmiş, `Hours Viewed` alanındaki virgüller kaldırılarak sayısal değere dönüştürülmüş ve Plotly ile dil, yapım türü, yıllara göre izlenme, pay ve balon grafikleri üretilmiştir.

## Sonuç

Grafikler yıllar ilerledikçe toplam izlenmenin arttığını, İngilizce film ve dizilerin izlenme ile yapım sayılarında açık ara önde olduğunu gösteriyor. Kore içerikleri ikinci sırada gelirken Japonca ve Rusça yapımlar da öne çıkan diğer diller arasında yer alıyor. Dil payı ve animasyonlu yatay çubuk grafikleri, içerik türlerine göre farklı dil dağılımlarını görünür kılıyor. Buna karşılık `Release Date` alanı boş olan 16.646 kayıt yıllara göre analizlerin dışında kaldığı için zaman karşılaştırmaları yalnızca tarihi bilinen alt kümeyi temsil ediyor. Grafikler betimsel ilişkiler sunar, izlenme artışının nedeni hakkında kanıt üretmez.

---

[Ana proje kataloğuna dön](../../../README.md)
