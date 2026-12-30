# ChatGPT Yorumlarında Duygu Analizi

**Alan:** Doğal Dil İşleme · Duygu Analizi  
**Not defteri:** [`chatgpt-review-sentiment-analysis.ipynb`](chatgpt-review-sentiment-analysis.ipynb)

## Amaç

Bu çalışmanın amacı, ChatGPT mobil uygulamasına ait 196.727 yorumu duygu yönü ve içerik bakımından incelemektir. Boş yorumlar temizlenmiş, TextBlob polarite skoruyla yorumlar olumlu, olumsuz ve nötr olarak etiketlenmiş, kelime bulutu ve CountVectorizer ikili kelime gruplarıyla kullanıcıların öne çıkan memnuniyet ve şikâyet temaları çıkarılmıştır.

## Sonuç

Temizlikten sonra kalan 196.721 yorumun 148.866'sı olumlu, 40.603'ü nötr ve 7.252'si olumsuz sınıflandırıldı. Olumsuz yorumlarda öne çıkan ifadeler `not working` (515), `doesn work` (319), `try later` (236), `wrong answer` (96) ve `network error` (89) gibi teknik arızaları, tekrar denemeleri ve yanlış yanıtları işaret ediyor. Olumlu yorumlarda ise `really good` (1.131), `easy use` (1.124), `really helpful` (990), `user friendly` (532) ve `highly recommend` (460) ifadeleri kullanım kolaylığı ile yardımcı olma algısını öne çıkarıyor. Yorumların yaklaşık dörtte üçü olumlu, olumsuz geri bildirimin odağı ise hata mesajları, erişim sorunları ve yanıt kalitesidir. TextBlob'un sözlük tabanlı bir yöntem olduğu ve alaycı ya da bağlama duyarlı ifadeleri sınırlı yakalayabileceği göz önünde tutulmalıdır.

---

[Ana proje kataloğuna dön](../../../README.md)
