---
title: Agent Smith AI Ajanı
emoji: 🕶️
colorFrom: green
colorTo: gray
sdk: static
app_file: index.html
pinned: false
---

# 🕶️ Agent Smith · Sanal Alem AI Ajanı

Hürriyet Dünyası oyunundaki **Agent Smith** karakterinin Türkçe sohbet ajanı. Kıyafet değiştirir, dans eder, oyuncunun peşinden gelir ve odalar arasında gezer. Hugging Face Space üzerindeki yayın sürümü doğrudan tarayıcıda çalışır. Aynı proje kapsamında çalışan bir Streamlit arayüzü de bulunur.

![Agent Smith arayüzü](preview.jpg)

## Yayın sürümü

Hugging Face ücretsiz planında dinamik Space'ler için ayrılan `cpu-basic` kotası bu hesapta sıfır olduğundan Space, Hugging Face'in ücretsiz planda desteklediği **statik SDK** ile yayınlanır. Yayındaki etkileşimli uygulama `index.html`, `style.css`, `agent_smith.js` ve `app.js` dosyalarından oluşur. Ajan motoru tarayıcıda çalışır. Sunucu, API anahtarı, harici yapay zekâ servisi veya model indirmesi gerektirmez.

Projenin tam Streamlit sürümü `app.py`, `agent_smith.py`, `requirements.txt` ve `.streamlit/config.toml` dosyalarıyla bu depoda korunur. Streamlit uygulaması yerelde doğrudan çalıştırılabilir. Hesapta dinamik CPU kotası bulunduğunda ya da başka bir dinamik barındırma hizmetinde de yayınlanabilir.

## Neler yapabilir?

- **Uyanma ve uyuma.** Başlangıçta pasiftir ve kendisine seslenilmeyen mesajları yok sayar. `Smith`, `Agent` veya `Ajan` yazınca uyanır. `tamam` yazınca tekrar uykuya geçer.
- **Kıyafet değiştirme.** `rockçı ol`, `smokin giy`, `yazlık moda geç`, `pembe giy` gibi komutlarla 10 farklı tarzdan birine geçer.
- **Aksiyonlar.** `dans et`, `el salla`, `beni takip et`, `burada dur` gibi komutlarla hareket eder.
- **Oda değiştirme.** `çarşıya gidelim`, `rock kulübüne git` gibi komutlarla 11 mekândan birine gider.
- **Sohbet.** Selamlaşır, hal hatır sorar, ismini söyler, kıyafetini ve bulunduğu odayı anlatır, saat verir, şaka yapar.
- **İfade ve yapılandırılmış çıktı.** Her yanıtla birlikte duygu ifadesi, aksiyon, kıyafet ve hedef oda bilgisini döndürür. Arayüz bu kararları cevabın altında rozetlerle gösterir.

## Nasıl kullanılır?

1. `Smith` yaz veya kenar çubuğundaki **Smith** hızlı komutuna bas. Ajan "Efendim!" diyerek uyanır.
2. `rockçı ol ve dans et` yaz. Hem kıyafeti hem aksiyonu aynı cevapta değiştirir.
3. `çarşıya gidelim` yaz. Durum panosu ve başlıktaki durum bilgisi güncellenir.
4. `tamam` yaz. Ajan tekrar pasif olur ve sonraki mesajları yok sayar.
5. **Yeni sohbet başlat** düğmesi ajanı başlangıç durumuna döndürür.

Kenar çubuğundaki **Neler söyleyebilirim?** bölümü komut örneklerini listeler. Mobilde sol üstteki menü düğmesi kontrol panelini açar. Tüm örnekler yerel motorla çalışır.

## Mimari

| Dosya | Görev |
| --- | --- |
| `index.html` | Statik web uygulamasının giriş sayfasıdır. Sohbet, durum panosu, hızlı komutlar ve erişilebilir gezinme içerir |
| `style.css` | Koyu Matrix temalı masaüstü ve mobil arayüz, mobil çekmece ve hareket tercihleri |
| `agent_smith.js` | Python ajan motorunun tarayıcıdaki karşılığıdır. Tetikleyicileri, katalogları, Türkçe yerel yanıt motorunu ve `AgentSmith` sınıfını içerir |
| `app.js` | Sohbet akışı, durum güncellemeleri, hızlı komutlar, sıfırlama, metin kutusu ve mobil menü davranışları |
| `app.py` | Streamlit arayüzüdür. Sohbet, durum panosu, hızlı komutlar ve oturum yönetimi içerir |
| `agent_smith.py` | Python ajan motorudur. Tetikleyici sınıflandırma, yerel Türkçe yanıt motoru, `AgentSmith` sınıfı ve isteğe bağlı Gemini istemcisi içerir |
| `requirements.txt` | Streamlit ve isteğe bağlı Gemini bağımlılığı |
| `.streamlit/config.toml` | Streamlit koyu tema ayarları |

Tarayıcı sürümünde ajan durumu (`isAwake`, `scene`, `outfitId`, `behavior`, `history`) sayfa oturumu boyunca bellekte tutulur. Python sürümünde aynı durum Streamlit oturumunda saklanır. İki motor aynı katalogları, tetikleyici kurallarını ve Türkçe yanıt metinlerini kullanır.

Her mesaj `handleChat()` akışından geçer.

1. Mesaj önce tetikleyici kuralıyla sınıflandırılır (`activate`, `deactivate`, `message`, `ignore`).
2. Pasifken kendisine seslenilmeyen mesajlar yok sayılır ve arayüzde "yok sayıldı" notu gösterilir.
3. Yanıttaki duygu, aksiyon, kıyafet ve hedef oda alanları ajanın durumuna uygulanır.
4. Her yanıt hangi motorla üretildiğiyle birlikte kaydedilir.

## Cevap motorları

**Yerel Türkçe motor (varsayılan).** Tamamen kurallı çalışır. Anahtar kelime ve düzenli ifade eşleştirmesiyle kıyafet, aksiyon, oda ve sohbet niyetlerini anlar. Türkçe büyük/küçük harf dönüşümünü (`I/İ`) doğru yapar. Yayınlanan statik Space bu motoru kullanır.

**Gemini API (isteğe bağlı, Streamlit sürümü).** Python sürümünde `GEMINI_API_KEY` ortam değişkeni tanımlanırsa yanıt Gemini API'den istenir. Model geçerli ve doğrulanabilir bir JSON döndürmezse ya da API hatası oluşursa yerel Türkçe motor devreye girer. Anahtar tanımlanmadan da Streamlit uygulamasının tüm özellikleri çalışır.

> Bu proje kural tabanlı bir ajan uygulamasıdır. Eğitilmiş model ağırlığı (`.pkl`, `.h5`, `.pt` vb.) içermez. Yayınlanan artefakt, ajan motorunu çalıştıran etkileşimli uygulamadır. İsteğe bağlı Gemini modu kullanıldığında dil modeli Google tarafında barındırılır ve erişim API anahtarıyla yapılır.

## Yerel çalıştırma

### Tarayıcı sürümü

Proje klasöründe basit bir statik sunucu başlatmak yeterlidir.

```bash
python -m http.server 8000
```

Ardından `http://localhost:8000` adresini aç.

### Streamlit sürümü

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Linux veya macOS'ta sanal ortam etkinleştirme komutu `source .venv/bin/activate` olur. Streamlit uygulaması aynı sohbet, durum panosu, hızlı komut ve sıfırlama özelliklerini sunar.

## Doğrulama

Tarayıcı motoru Python motoruyla 853 doğrudan yanıt, 34 tetikleyici, 27 yardımcı ayrıştırma ve biçimlendirme senaryosu ile 7 durumlu sohbet dizisinde karşılaştırıldı. Sonuçların tamamı eşleşti. Masaüstü ve 430 px mobil görünüm, gerçek sohbet akışı, klavye kullanımı, 500 karakter sınırı, XSS kaçışı, otomatik metin kutusu büyümesi, mobil çekmece, odak yönetimi ve taşma kontrolleri tarayıcı otomasyonuyla doğrulandı.

## Özgün proje

Bu uygulama, **Agent Smith — Sanal Alem AI Ajanı** proje defterindeki ajan kodunun yayınlanabilir hâlidir. Ajanın davranış kuralları, katalog sabitleri (11 oda, 10 kıyafet, 6 aksiyon, 10 emote) ve Türkçe yanıt metinleri proje defteriyle aynıdır.