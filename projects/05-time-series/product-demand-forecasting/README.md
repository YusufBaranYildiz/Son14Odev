# Ürün Talebi ve Envanter Tahmini

**Alan:** Zaman Serisi  
**Not defteri:** [`product-demand-forecasting.ipynb`](product-demand-forecasting.ipynb)

## Amaç

Bu çalışmanın amacı, P1 ürününe ait günlük talep ve envanter serisini inceleyerek kısa vadeli talep tahmini yapmaktır. 62 gözlemli seride tarih indeksi ve günlük frekans düzenlenmiş, eksik değerler enterpolasyonla doldurulmuş ve mevsimsel SARIMAX `(1, 1, 1) x (1, 1, 1, 7)` modeli kurulmuştur.

## Sonuç

Kurulan modelin AIC değeri 593,783 oldu. Yedi günlük talep tahminleri sırasıyla 90,09, 113,66, 148,61, 109,28, 101,27, 151,43 ve 123,81 olarak hesaplandı. Envanter tahminleri ise tüm ufuk boyunca 0,0 değerinde kaldı. Talep dalgalı bir seyir izlerken envanterin tükenmiş görünmesi, stok planlaması açısından dikkat edilmesi gereken temel bulgudur. Yalnızca 62 gözlem ve tek ürün bulunması, tek değişkenli modelin tahminlerini sınırlı güvenilirlikte bırakıyor.

---

[Ana proje kataloğuna dön](../../../README.md)
