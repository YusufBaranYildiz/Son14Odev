# Sigorta Hasar Talebi Sınıflandırması

**Alan:** Sınıflandırma  
**Not defteri:** [`insurance-claim-classification.ipynb`](insurance-claim-classification.ipynb)

## Amaç

Bu çalışmanın amacı, sigorta poliçelerine ait 58.592 kayıttan hasar talebi (`claim_status`) alınıp alınmayacağını tahmin etmektir. `policy_id` düşürülmüş, motor gücü ve torku metinden sayısal değerlere ayrılmış, kategorik değişkenler ikili kodlanmış ve eğitim-test ayrımıyla birden fazla sınıflandırma modeli karşılaştırılmıştır.

## Sonuç

Veri setinde pozitif sınıfın oranı yaklaşık %6,4'tür. BernoulliNB ve lojistik regresyon test verisinin tamamını negatif tahmin ederek %93,63 doğruluk elde etti, ancak pozitif sınıfta hiç doğru tahmin üretmedi. Karışıklık matrisi `[[10973, 0], [746, 0]]` olan bu sonuç, dengesiz veride doğruluğun yanıltıcı olduğunu gösteriyor. Decision Tree ve Random Forest az sayıda pozitif talebi yakalarken MultinomialNB daha yüksek pozitif yakalama karşılığında çok sayıda yanlış pozitif üretti. Gradient Boosting, AdaBoost ve KNN de azınlık sınıfını büyük ölçüde kaçırdı. Sınıf 1 için precision, recall ve F1 skorlarının sıfıra yakın kalması nedeniyle asıl iyileştirme sınıf ağırlığı, yeniden örnekleme, stratifikasyon ve karar eşiği ayarıyla yapılmalıdır.

---

[Ana proje kataloğuna dön](../../../README.md)
