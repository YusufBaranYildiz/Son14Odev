# Görsel Benzerlikle Moda Ürünü Önerme

**Alan:** Öneri Sistemleri · Bilgisayarlı Görü  
**Not defteri:** [`fashion-visual-recommendation.ipynb`](fashion-visual-recommendation.ipynb)

## Amaç

Bu çalışmanın amacı, moda ürünlerini görsel benzerliklerine göre önermek için içerik tabanlı bir ürün öneri sistemi kurmaktır. 96 ürün görseli 224x224 boyutuna getirilmiş, önceden eğitilmiş ResNet50 ağı `include_top=False` ve ortalama havuzlama ile özellik çıkarıcı olarak kullanılmış, ürün çiftleri arasındaki benzerlik kosinüs benzerliğiyle hesaplanmıştır.

## Sonuç

İlk ürün için döndürülen beş önerinin kosinüs skorları 0,5317 ile 0,5041 arasında değişti. Son ürün için istenen on öneride skorlar 0,7475 ile 0,6496 aralığındaydı. Bu skorlar, çıkarılan görsel özelliklerin benzer moda ürünlerini makul düzeyde gruplayabildiğini gösteriyor. Yalnızca 96 görsel içeren küçük katalog, CPU üzerinde çalışma ve modelin ImageNet ağırlıklarıyla doğrudan kullanılması sonuçların genellenebilirliğini sınırlıyor. Daha büyük katalog, alan verisiyle ince ayar ve GPU kullanımı önerilerin isabetini artırabilir.

---

[Ana proje kataloğuna dön](../../../README.md)
