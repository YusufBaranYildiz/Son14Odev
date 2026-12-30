# Apple Hisse Fiyatı Regresyonu

**Alan:** Regresyon · Zaman Serisi  
**Not defteri:** [`apple-stock-price-regression.ipynb`](apple-stock-price-regression.ipynb)

## Amaç

Bu çalışmanın amacı, Apple hisse senedinin 2010-2020 dönemindeki kapanış fiyatını gecikmeli değerlerle tahmin etmek ve birçok regresyon modelini kronolojik eğitim-test ayrımıyla karşılaştırmaktır. Fiyat sütunları sayısal biçime dönüştürülmüş, `Lag_1` ile `Lag_3` özellikleri üretilmiş ve LSTM modeli için 60 günlük girdi pencereleri de hazırlanmıştır.

## Sonuç

Kronolojik testte LinearRegression R² = 0,9921 ve RMSE = 3,7313 üretirken yalnızca bir önceki fiyatı kullanan Naive model 0,9920 R² elde etti. Huber, Ridge, doğrusal SVR ve SGD da 0,990-0,992 bandında kaldı. Random Forest -0,5045, Decision Tree -0,5066, Gradient Boosting -0,5164 ve XGBoost -0,5816 gibi ağaç tabanlı modeller negatif test R² değerleriyle başarısız oldu. Yüksek doğrusal skorlar, modelin öğrendiği bilginin büyük ölçüde bir önceki fiyatı taşımaktan geldiğini gösteriyor. Naive modelle neredeyse aynı sonuç, katma değerin çok sınırlı olduğuna işaret ediyor. LSTM için veri pencereleri hazırlanmış ancak bir LSTM modeli eğitilip değerlendirilmemiştir, bu nedenle defterde tamamlanmış bir hibrit model karşılaştırması bulunmuyor.

---

[Ana proje kataloğuna dön](../../../README.md)
