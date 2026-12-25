# Yapay Zekâ Kullanım Kaydı (AI_NOTLARI)

Bu proje geliştirilirken planlama, veritabanı, backend, frontend ve hata ayıklama aşamalarında yapay zekâ (Gemini) desteğinden yararlanılmıştır.

## Prompt Kayıtları

### Prompt 1 — Planlama ve Klasör Yapısı
- **Tarih:** 18.12.2026
- **Araç:** Gemini
- **Amaç:** BPR201 Final Projesi şartnamesine uygun klasör yapısını ve geliştirme adımlarını planlamak.
- **Prompt (Tam Metin):** "kanka yine internet tabanlı programlama projem var teker teker ilerleyelim birlikte yapalım" (BPR201_Final_Projesi_Sartname.pdf ekli)
- **Yanıt Özeti:** Proje 5 aşamaya (planlama, veritabanı/backend, frontend, test/dokümantasyon, ekran görüntüleri/teslim) ayrıldı ve önerilen klasör ağacı çıkarıldı.
- **Karar ve Gerekçe:** Kabul edildi; konu olarak kişisel ilgi alanım olan oyun türleri ("OyunDurağı") seçildi.

### Prompt 2 — Veritabanı ve Flask API
- **Tarih:** 18.12.2026
- **Araç:** Gemini
- **Amaç:** SQLite şeması, örnek verileri ekleyen seed.py ve Flask API uçlarını oluşturmak.
- **Prompt (Tam Metin):** "yok oyun türlerinden devam edelim"
- **Yanıt Özeti:** Oyun türlerine yönelik 6 özgün kayıt içeren `seed.py`, `schema.sql` ve `GET/POST /api/icerikler` uçlarına sahip `app.py` kodları verildi.
- **Karar ve Gerekçe:** Kabul edildi; ana klasör adı `oyun-duragi` olarak güncellendi.

### Prompt 3 — HTML Şablonları ve Ortak Menü
- **Tarih:** 18.12.2026
- **Araç:** Gemini
- **Amaç:** Ortak menülü 4 sayfalık (Ana Sayfa, İçerikler, Ekle, Hakkında) Jinja2 şablonlarını oluşturmak.
- **Prompt (Tam Metin):** "ya kral sen bana bunların içeriğini vermedin ki"
- **Yanıt Özeti:** `base.html`, `index.html`, `icerikler.html`, `ekle.html` ve `hakkinda.html` dosyalarının eksiksiz HTML kodları verildi.
- **Karar ve Gerekçe:** Kabul edildi; tüm sayfalarda ortak menü ve label'lı form elemanları sağlandı.

### Prompt 4 — CSS ve Mobil Uyumluluk
- **Tarih:** 18.12.2026
- **Araç:** Gemini
- **Amaç:** Ortak `style.css`, 390 px mobil görünüm ve klavye odak (`focus-visible`) stillerini hazırlamak.
- **Prompt (Tam Metin):** "yanlışlıkla static içindekileri komple sildim"
- **Yanıt Özeti:** 390 px mobil kırılımına sahip `style.css` ve arama/form işlemlerini yöneten `script.js` kodları yeniden sağlandı.
- **Karar ve Gerekçe:** Kabul edildi; yatay taşma olmaması için `flex-wrap` ve medya sorguları kullanıldı.

### Prompt 5 — Hata Ayıklama (TemplateNotFound & CSS MIME Type)
- **Tarih:** 18.12.2026
- **Araç:** Gemini
- **Amaç:** `TemplateNotFound` ve `MIME type ('text/html')` hatalarını çözmek.
- **Prompt (Tam Metin):** "Terminalde TemplateNotFound: index.html hatası alıyorum ve tarayıcı konsolunda CSS dosyası için MIME type ('text/html') hatası görünüyor. Nasıl çözerim?"
- **Yanıt Özeti:** Flask'ın `templates/` ve `static/` klasörlerini `app.py` ile aynı dizinde aradığı açıklandı; dosya yolları kontrol edilip eksik `static/` dosyaları doğru konuma yerleştirildi ve HTML şablonlarındaki `url_for('static', ...)` bağlantıları doğrulandı.
- **Karar ve Gerekçe:** Kabul edildi; sayfa ve stiller sorunsuz yüklendi, tarayıcı konsolundaki hatalar tamamen giderildi.

## Kod Açıklamaları

### 1. Event Listener Açıklaması (`static/script.js`)
```javascript
aramaKutusu.addEventListener("input", () => {
    filtreleVeGoster();
});
```
Bu kod, İçerikler sayfasındaki arama kutusunu (`aramaKutusu`) dinler. Kullanıcı kutuya her harf yazdığında veya sildiğinde `"input"` olayı tetiklenir ve `filtreleVeGoster()` fonksiyonu otomatik olarak çağrılır. Böylece ayrıca bir "Ara" düğmesine basmaya gerek kalmadan, kullanıcı yazdıkça kartlar anlık olarak filtrelenir.

### 2. Arama Filtreleme Koşulu Açıklaması (`static/script.js`)
```javascript
const aranan = aramaKutusu.value.trim().toLowerCase();
const eslesenler = tumIcerikler.filter((item) =>
    item.baslik.toLowerCase().includes(aranan)
);
```
Burada önce arama kutusuna girilen metnin başındaki ve sonundaki boşluklar `trim()` ile temizlenir, ardından `toLowerCase()` ile tüm harfler küçük harfe çevrilir. `filter()` koşulunda ise her bir kartın başlığı (`item.baslik`) da küçük harfe çevrilerek `includes(aranan)` ile içinde aranan ifadenin geçip geçmediği kontrol edilir. Bu sayede arama yalnızca başlıklar üzerinde yapılır; büyük/küçük harf farkı ve kenardaki boşluklar sonucu etkilemez. Kutu boş olduğunda veya yalnızca boşluk yazıldığında `aranan` boş metin (`""`) olacağı için tüm kartlar eşleşir ve listelenir.