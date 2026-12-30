# Seçim Sonuçları ve Reklam Harcaması Analizi

**Alan:** Veri Görselleştirme · İstatistiksel Analiz  
**Not defteri:** [`election-ad-spend-visualization.ipynb`](election-ad-spend-visualization.ipynb)

## Amaç

Bu çalışmanın amacı, Hindistan 2024 seçim sonuçları ile bölgesel reklam harcamalarını birleştirerek eyalet düzeyinde seçmen katılımı, oy dağılımı ve reklam yatırımı arasındaki ilişkileri görsel ve istatistiksel olarak incelemektir. Sonuç, reklamveren ve konum dosyalarındaki eyalet adları normalize edilip birleştirilmiş, toplam satırları ayıklanmış, korelasyonlar hesaplanmış ve aşama, bölge, ağaç haritası, harcama payı ile oy payı karşılaştırmaları Plotly ile görselleştirilmiştir.

## Sonuç

Birleştirme sonunda 543 satır ve 10 sütun kaldı. Reklam harcaması eksik olan Ladakh analiz dışında kaldı. Eyalet düzeyinde toplam reklam harcaması ile seçmen katılımı arasında zayıf negatif bir Spearman korelasyonu hesaplandı (yaklaşık -0,183). Otuz beş gözlemli doğrusal korelasyon da negatif ancak istatistiksel olarak anlamsızdı (`r ≈ -0,21`, `p = 0,232`). Seçmen başına harcama ile katılım arasında ise anlamlı bir ilişki bulunmadı (`r ≈ 0,10`, `p = 0,575`). Toplam reklam harcaması bölge büyüklüğüyle birlikte artıyor, bu da güçlü bir ölçek etkisine işaret ediyor. Harcama yoğunluğunun katılımı açıkladığına dair kanıt yok. Odisha, Chandigarh ve Sikkim beklenen harcamanın üzerinde, Uttar Pradesh ve West Bengal ise büyüklüklerine göre geride kalan eyaletler olarak öne çıkıyor. Analiz gözlemsel olduğu için harcama ile seçim davranışı arasında nedensel bir sonuç çıkarmaya elverişli değildir.

---

[Ana proje kataloğuna dön](../../../README.md)
