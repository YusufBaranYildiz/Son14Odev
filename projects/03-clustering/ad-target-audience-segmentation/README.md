# Reklam Hedef Kitlesi Segmentasyonu

**Alan:** Kümeleme  
**Not defteri:** [`ad-target-audience-segmentation.ipynb`](ad-target-audience-segmentation.ipynb)

## Amaç

Bu çalışmanın amacı, reklam hedeflemesinde kullanılan 1.000 kullanıcı profilini KMeans ile davranışsal segmentlere ayırmaktır. Cinsiyet, konum, eğitim ve gelir gibi kategorik alanlar sayısal veya ikili biçime dönüştürülmüş, yaş aralıkları `age_0` ile `age_100` arasında 101 ikili sütunla temsil edilmiş, küme sayıları silhouette skoruyla karşılaştırılmış ve StandardScaler sonrası üç küme profili incelenmiştir.

## Sonuç

Üç küme için silhouette skoru 0,5601 hesaplandı. Küme sayısı taramasında en yüksek değer `k=2` için 0,6216, `k=3` için yaklaşık 0,56 oldu. Ölçeklendirilmiş veride üç kümenin ortalamaları beğeni sayısında yaklaşık 4.706-5.013, takip edilen hesapta 219-262, hafta içi oturumda 2,50-2,82, hafta sonu oturumda 4,51-4,72 ve tıklama oranında 0,124-0,128 aralığında kaldı. Kümeler arasındaki farklar ince olduğu için segmentler reklam stratejisi açısından yeterince belirgin değil. Yaşın 101 ikili değişkene ayrılması boyutu ve seyrekliği artırarak anlamlı ayrışmayı zorlaştırıyor. Daha kompakt yaş grupları ve daha seçici özellik setiyle yeniden denenmelidir.

---

[Ana proje kataloğuna dön](../../../README.md)
