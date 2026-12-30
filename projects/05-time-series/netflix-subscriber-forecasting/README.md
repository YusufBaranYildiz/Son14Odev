# Netflix Abone Sayısı Tahmini

**Alan:** Zaman Serisi · Derin Öğrenme  
**Not defteri:** [`netflix-subscriber-forecasting.ipynb`](netflix-subscriber-forecasting.ipynb)

## Amaç

Bu çalışmanın amacı, Netflix'in 2013-2023 dönemindeki çeyreklik abonelik sayısını (milyon) zaman serisi yöntemleriyle modelleyerek geleceğe yönelik tahmin üretmek ve SARIMAX ile deneysel LSTM yaklaşımını karşılaştırmaktır. Serinin durağanlığı ADF testiyle sınanmış, mevsimsel ayrıştırma yapılmış, farklı SARIMAX yapıları AIC ve son altı çeyreklik holdout hatalarıyla değerlendirilmiştir.

## Sonuç

Orijinal seri durağan değildir (ADF p = 0,9726), birinci farktan sonra durağanlık sağlanmıştır (p = 0,000179). Varsayılan SARIMAX(1,0,0) modelinin AIC değeri 278,939 iken `(0,1,1) x (0,1,1,4)` mevsimsel modelinde 193,852'ye düştü. Bu model 2023'ün son çeyreğinden 2025'in üçüncü çeyreğine kadar abonelik sayısının 238,246 milyondan 237,242 milyona yavaşça azalacağını öngördü. Son altı çeyreklik holdout değerlendirmesinde RMSE 16,66 milyon ve MAE 16,05 milyon hesaplandı. LSTM bölümü ise veri hazırlığı ve deneme düzeyinde kalmış, güvenilir metrik üretmemiştir. Bu nedenle iki model arasında geçerli bir başarı karşılaştırması yapılamıyor.

---

[Ana proje kataloğuna dön](../../../README.md)
