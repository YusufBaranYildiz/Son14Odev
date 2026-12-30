# İçerik Tabanlı Müzik Önerisi

**Alan:** Öneri Sistemleri  
**Not defteri:** [`music-content-recommendation.ipynb`](music-content-recommendation.ipynb)

## Amaç

Bu çalışmanın amacı, Deezer API üzerinden toplanan şarkı metadata'sını kullanarak içerik tabanlı bir müzik öneri sistemi kurmaktır. `eminem` araması sayfalama ile genişletilmiş, 299 şarkının adı, sanatçısı, süresi, popülerlik sırası ve açık söz bilgisi alınmış, sayısal özellikler MinMaxScaler ile ölçeklenmiş ve kosinüs benzerliği hesaplanmıştır.

## Sonuç

`Lose Yourself` için döndürülen ilk beş öneri sırasıyla `Without Me`, `Till I Collapse`, `The Real Slim Shady`, `Love The Way You Lie` ve `The Monster` oldu. Bu parçaların popülerlik sıraları yaklaşık 908 bin ile 961 bin arasındadır. Sistem, 299 şarkılık katalogda aynı sanatçının benzer popülerlik düzeyindeki parçalarını başarıyla öne çıkardı. Ancak kullanılan özellikler yalnızca süre, popülerlik sırası ve açık söz göstergesinden oluştuğu için öneriler ses benzerliği, tür, tempo veya söz içeriği temelinde değil, ağırlıklı olarak metadata ve popülerlik benzerliği temelinde oluşuyor.

---

[Ana proje kataloğuna dön](../../../README.md)
