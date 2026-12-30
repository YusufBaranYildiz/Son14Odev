# Dinamik Fiyatlandırma ve Yolculuk Maliyeti Tahmini

**Alan:** Regresyon  
**Not defteri:** [`dynamic-pricing-cost.ipynb`](dynamic-pricing-cost.ipynb)

## Amaç

Bu çalışmanın amacı, dinamik fiyatlandırma veri setindeki 1.000 yolculuğun tarihsel maliyetini (`Historical_Cost_of_Ride`) açıklayan değişkenleri incelemek ve farklı regresyon modellerinin tahmin başarısını karşılaştırmaktır. Konum, sadakat, zaman ve araç türü gibi kategorik alanlar etiket kodlamasından geçirilmiş, veri eğitim ve test kümelerine ayrılmış, doğrusal modellerden ağaç tabanlı ve kernel tabanlı modellere kadar geniş bir yelpaze denenmiştir.

## Sonuç

Doğrusal regresyon test kümesinde R² = 0,8753 ve RMSE ≈ 67,44 değerlerine ulaştı. Ridge 0,8752, Lasso 0,8750 ve karşılaştırma tablosunda öne çıkan Huber ile Lasso yaklaşık 0,876 R² üretti. En iyi skorlar doğrusal ve düzenlenmiş doğrusal modellerde toplanırken Random Forest 0,8531, Gradient Boosting 0,8590, Decision Tree 0,7399, KNN 0,6773, ElasticNet 0,2326 ve SVR 0,1505 değerlerinde kaldı. Bu tablo, tarihsel yolculuk maliyetinin mevcut özelliklerle büyük ölçüde doğrusal bir ilişki taşıdığını gösteriyor. Buna karşılık tek bir R² değerine dayanmadan hata dağılımı ve iş açısından maliyet etkisi de değerlendirilmelidir.

---

[Ana proje kataloğuna dön](../../../README.md)
