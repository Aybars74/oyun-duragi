# OyunDurağı

Farklı oyun türlerini hızlıca keşfetmek, temel özelliklerini ve örnek yapımları tek yerde görmek isteyen oyuncular için geliştirilmiş dinamik web sitesi.

## GitHub Bağlantısı
- https://github.com/Aybars74/oyun-duragi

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