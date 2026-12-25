# OyunDurağı

Farklı oyun türlerini hızlıca keşfetmek, temel özelliklerini ve örnek yapımları tek yerde görmek isteyen oyuncular için geliştirilmiş dinamik web sitesi.

## GitHub Bağlantısı
- [https://github.com/Aybars74/oyun-duragi](https://github.com/Aybars74/oyun-duragi)

## Özellikler
- **Ana Sayfa:** Site tanıtımı, hedef kitle ve veritabanındaki güncel oyun türü sayısı.
- **İçerikler:** SQLite veritabanından API ile çekilen oyun türü kartları, büyük/küçük harf duyarsız anlık başlık araması, sonuç sayacı, boş sonuç mesajı ve Temizle düğmesi.
- **Ekle:** Yeni oyun türü kaydetmek için doğrulamalı form (boş başlık ve açıklama kabul edilmez).
- **Hakkında:** Konu seçme gerekçesi ve kullanılan teknolojiler.

## Veritabanı Durumu
Veritabanı dosyası (`data/site.db`), `seed.py` betiği çalıştırılarak `schema.sql` üzerinden sıfırdan oluşturulur ve başlangıçta 6 özgün oyun türü kaydı eklenir.

### Veritabanı Şeması (`schema.sql`)
```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## API Uçları
- **`GET /api/icerikler`:** Veritabanındaki tüm oyun türü kayıtlarını JSON formatında döndürür (`ORDER BY id DESC`).
- **`POST /api/icerikler`:** Yeni oyun türü kaydı oluşturur. `baslik` veya `aciklama` alanı boş gönderilirse `400 Bad Request` hata kodu ve JSON hata mesajı döndürür. Başarılı kayıtta `201 Created` döndürür.

## Kurulum ve Çalıştırma
Projeyi yerel bilgisayarınızda veya GitHub Codespaces ortamında sıfırdan çalıştırmak için aşağıdaki adımları izleyin:

1. Repoyu klonlayın ve proje klasörüne girin:
   ```bash
   git clone https://github.com/Aybars74/oyun-duragi.git
   cd oyun-duragi
   ```
2. Gerekli Python paketini yükleyin:
   ```bash
   pip install flask
   ```
3. Veritabanını ve başlangıç verilerini oluşturun:
   ```bash
   python seed.py
   ```
4. Uygulamayı başlatın:
   ```bash
   python app.py
   ```
5. Tarayıcıdan `[http://127.0.0.1:5000](http://127.0.0.1:5000)` adresine gidin.