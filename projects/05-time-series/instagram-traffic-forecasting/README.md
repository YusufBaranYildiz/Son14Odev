# Instagram Günlük Erişim Tahmini

**Alan:** Zaman Serisi  
**Not defteri:** [`instagram-traffic-forecasting.ipynb`](instagram-traffic-forecasting.ipynb)

## Amaç

Bu çalışmanın amacı, 1 Nisan 2022-31 Mart 2023 dönemindeki günlük Instagram erişimini modelleyerek kısa vadeli erişim tahmini yapmaktır. 365 günlük eksiksiz seri çarpımsal mevsimsel ayrıştırmayla incelenmiş ve `(1, 1, 1) x (1, 1, 1, 7)` yapısında mevsimsel SARIMAX modeli eğitilmiştir.

## Sonuç

Mevsimsel ayrıştırma serinin trend, 30 günlük mevsimsel ve artık bileşenlerini ayırdı. SARIMAX modelinin AIC değeri 8.009,073 oldu. Gelecek sekiz gün için üretilen erişim tahminleri 21.149,04, 20.318,07, 19.519,74, 18.752,79, 18.015,97, 17.308,10, 16.628,04 ve 15.974,70 biçiminde istikrarlı bir düşüş izledi. Bu sonuç, serinin son dönem eğilimi ve haftalık mevsimselliği sürdüğü varsayımıyla kısa vadede erişim kaybına işaret ediyor. Tek değişkenli model kampanya, içerik türü, tatil ve algoritma değişimleri gibi dış etkenleri içermediğinden daha uzun vadeli tahminler ve nedensel yorumlar için yeterli değildir.

---

[Ana proje kataloğuna dön](../../../README.md)
