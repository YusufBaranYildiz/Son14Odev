# Emlak Fiyat Tahmini

**Alan:** Regresyon  
**Not defteri:** [`estate-price-prediction.ipynb`](estate-price-prediction.ipynb)

## Amaç

Bu çalışmanın amacı, emlak işlemlerine ait özelliklerle metrekare başına konut fiyatını (`House price of unit area`) tahmin etmek ve farklı regresyon algoritmalarını karşılaştırmaktır. İşlem tarihi yıl ve ay bilgisine ayrılmış, tarih sütunu düşürülmüş ve model karşılaştırması aynı eğitim-test ayrımı üzerinde yürütülmüştür.

## Sonuç

Doğrusal regresyon test R² değeri 0,5296 ve RMSE değeri 11,4074 oldu. Bireysel denemelerde Ridge 0,5306, Lasso 0,5495, model karşılaştırma tablosunda ise MLP 0,5380 ile öne çıktı. En yüksek açıklama gücü yaklaşık 0,53-0,55 bandında kalsa da doğrusal temelli modeller genel olarak ağaç tabanlı alternatiflerin çoğundan daha iyi performans gösterdi. Hedef değişkenin varyansının yaklaşık yarısı açıklanamadığı için mevcut değişken seti güçlü ve genellenebilir bir fiyat tahmini için sınırlıdır. Ekonomik koşullar, bina kalitesi ve mahalle özellikleri gibi dışsal etkenlerin modele eklenmesi veya yeni özellikler türetilmesi gerekiyor.

---

[Ana proje kataloğuna dön](../../../README.md)
