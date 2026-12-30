# YouTube Trend Video Analizi

**Alan:** Veri Görselleştirme · Metin Analizi  
**Not defteri:** [`youtube-trends-visualization.ipynb`](youtube-trends-visualization.ipynb)

## Amaç

Bu çalışmanın amacı, YouTube Data API üzerinden alınan ABD trend videolarını kategori, izlenme, etkileşim, etiket, başlık kelimeleri ve yayın saati bakımından keşfetmektir. En fazla 200 video için istek yapılmış, dönen 191 videonun açıklama, tarih ve istatistik alanları düzenlenmiş, kelime frekansları çıkarılmış. Kelime bulutu, ağaç haritası, çubuk ve yayın saati grafikleri üretilmiştir.

## Sonuç

Trend videolar arasında en baskın kategori **oyun** (Gaming, 103 video). Oyun videolarında özellikle **Minecraft** öne çıkıyor, onu **GTA, Roblox ve Pokémon** izliyor. Satranç içerikleri de var ama sayıca çok az.

Oyundan sonra **müzik** (55 video) ve **eğlence** (14 video) geliyor. Bu üç kategori izleyiciyi eğlendiren ve uzun süre vakit geçirilebilen içeriklerden oluşuyor.

Ardından **blog / yaşam tarzı** (10 video), **film** (7 video) ve **eğitim** (1 video) geliyor. Bunlar öncekilere göre daha kültürel ve bilgilendirici içeriklere yakın. En sonda **spor** (1 video) var, o da eğlence amaçlı bir kategori.

**Genel çıkarım:** Trend listesi büyük ölçüde oyun ve eğlence içeriklerinden oluşuyor. Eğitim ve bilgi odaklı videolar listede çok az yer tutuyor.

191 videonun izlenme sayısı ortalaması 765.410, ortancası 219.775 ve en yüksek değeri 22.707.778'dir. Ortalama ile ortancanın belirgin farkı, dağılımın birkaç yüksek izlenmeli video tarafından çarpıklaştığını gösteriyor. Beğeni ortalaması yaklaşık 19.368, yorum ortalaması yaklaşık 1.644'tür. Beğeni, yorum ve izlenme arasındaki pozitif korelasyonlar etkileşimin izlenmeyle birlikte arttığını destekliyor. Yayın saati (UTC) ile izlenme sıralaması arasında ise anlamlı ilişki bulunmadı (`r = 0,026`, `p = 0,720`). `dislike_count` alanı tüm kayıtlarda 0 geldiği için değerlendirmeye katılmadı. Örneklem her kanaldan tek videonun bulunduğu 191 ABD trend videosuyla sınırlı olduğundan sonuçlar tüm YouTube evrenine genellenemez.

---

[Ana proje kataloğuna dön](../../../README.md)
