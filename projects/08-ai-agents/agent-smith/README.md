# Agent Smith Sanal Karakter Ajanı

**Alan:** Yapay Zekâ Ajanları  
**Not defteri:** [`agent-smith.ipynb`](agent-smith.ipynb)

## Amaç

Bu çalışmanın amacı, Türkçe komutlarla etkileşen kural tabanlı bir sanal karakter ajanı olan Agent Smith'in çalışma akışını tek bir defterde kurmaktır. Ajan başlangıçta pasif beklemekte, `Smith`, `Agent` veya `Ajan` tetikleyicileriyle uyanmakta, kıyafet değiştirme, dans etme, el sallama, takip etme, mekân değiştirme ve sohbet komutlarını yanıtlamakta, `tamam` komutuyla yeniden pasifleşmektedir. `GEMINI_API_KEY` bulunduğunda Google Gemini, bulunmadığında yerel Türkçe anahtar kelime motoru kullanılacak biçimde iki aşamalı bir yanıt mekanizması tanımlanmıştır.

## Sonuç

Defterde ajan sınıfı, 10 kıyafet stili, 11 mekân ve aksiyon komutları yerel anahtar kelime eşleştirmesiyle çalışacak biçimde tanımlanmıştır. Gemini yalnızca ortam değişkeni sağlandığında devreye girer. Böylece API anahtarı olmadan temel uyanma, komut yönlendirme ve sohbet akışı çalışabilir. Ancak örnek test hücresi dahil defterde kayıtlı çıktı bulunmadığından etkileşimlerin bu defter üzerinden ölçülebilir bir başarı sonucu yoktur. Proje kapsamında aynı akış ayrıca Streamlit ve Hugging Face statik uygulamasına aktarılmıştır.

---

[Ana proje kataloğuna dön](../../../README.md)
