# Sherlock Holmes Sonraki Kelime Tahmini

**Alan:** Doğal Dil İşleme · Derin Öğrenme  
**Not defteri:** [`sherlock-holmes-next-word-lstm.ipynb`](sherlock-holmes-next-word-lstm.ipynb)

## Amaç

Bu çalışmanın amacı, Sherlock Holmes metni üzerinde kelime düzeyinde bir sonraki kelimeyi tahmin eden LSTM tabanlı bir dil modeli eğitmektir. Metin NLTK ile tokenize edilmiş, yalnızca harf içeren tokenlar tutulmuş, en az iki kez geçen kelimeler ve bilinmeyen token sözlüğe alınmış, altı kelimelik kayan pencereyle beş kelimelik girdiler ve hedef kelimeler üretilmiştir. Keras modeli Embedding, SpatialDropout, LSTM, Dropout ve softmax çıkış katmanından oluşturulmuştur.

## Sonuç

Ham metin 125.772 token içerirken harf filtresinden 102.990 token kaldı ve 4.224 kelimelik sözlük oluşturuldu. Kayan pencere sonucunda 99.589 örnekli `X` matrisi `(99.589, 5)` ve aynı uzunlukta hedef dizisi elde edildi. Kayıtlı eğitim 12 epoch sürdü. Doğrulama kaybı 6,1131'den 5,4577'ye düştü ve doğrulama top-3 doğruluğu %12,68'den %25,57'ye çıktı. `When I hear you give your` girdisi için ilk üç öneri `own` (%4,6), `majesty` (%3,0) ve `friend` (%1,8) olarak düşük olasılıklarla sıralandı. Sonuçlar modelin dil örüntülerini kısmen öğrendiğini, buna karşılık yalnızca beş kelimelik bağlam, küçük sözlük ve tek metinle eğitimin tahmin güvenini sınırladığını gösteriyor.

---

[Ana proje kataloğuna dön](../../../README.md)
