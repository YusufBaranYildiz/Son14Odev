# CartPole Q-Learning Ajanı

**Alan:** Pekiştirmeli Öğrenme  
**Not defteri:** [`cartpole-q-learning.ipynb`](cartpole-q-learning.ipynb)

## Amaç

Bu çalışmanın amacı, Gymnasium `CartPole-v1` ortamında direği dik tutmak için tabular Q-learning ile bir kontrol politikası öğrenmektir. Sürekli durum uzayı `(3, 3, 6, 12)` biçiminde ayrıklaştırılmış, Q tablosu 20.000 bölüm boyunca güncellenmiş ve epsilon-greedy keşif oranı kademeli olarak azaltılmıştır. Öğrenilen politika test edilmiş, Q değerleri üzerinden aksiyon tercihleri görselleştirilmiştir.

## Sonuç

Eğitim ilerledikçe son 1.000 bölümün ortalama ödülü 96,4'ten 499,4'e yükseldi. Test edilen 20 bölümün tamamında maksimum 500 ödül alındı ve ortalama 500,0 elde edildi. Q-değeri farkı görselleştirmesi de öğrenilen politikayı destekledi. Pozitif değerler sağa, negatif değerler sola aksiyon eğilimini gösterdi. Bu sonuçlar, seçilen ayrıklaştırma ve öğrenme ayarlarıyla tabular Q-learning politikasının bu ortamda maksimum bölüm ödülüne ulaştığını gösteriyor.

---

[Ana proje kataloğuna dön](../../../README.md)
