# Test Notları (TEST_NOTLARI)

| No | Test Girdisi | Beklenen Sonuç | Gerçekleşen Sonuç | Karar | Ekran Görüntüsü |
| --- | --- | --- | --- | --- | --- |
| T1 | Arama kutusuna `FPS` yazın | Yalnızca "Taktiksel FPS" kartı görünür; sayaç 1 olur | Sadece eşleşen kart listelendi, sayaç "1 sonuç bulundu." gösterdi | Geçti | `screenshots/02_arama.png` |
| T2 | Arama kutusuna `  fps  ` yazın | Harf büyüklüğü ve boşluklar yok sayılıp aynı kart eşleşir | "Taktiksel FPS" kartı listelendi, sayaç 1 oldu | Geçti | `screenshots/02_arama.png` |
| T3 | Arama kutusuna `olmayantur123` yazın | Sayaç 0 olur ve boş sonuç mesajı görünür | "0 sonuç bulundu." yazdı ve uyarı mesajı göründü | Geçti | `screenshots/03_bos_sonuc.png` |
| T4 | Temizle'ye basın; sonra yalnızca boşluk yazın | Her iki durumda da tüm kartlar görünür | 6 kartın tamamı listelendi | Geçti | — |
| T5 | Her sayfadaki menü bağlantılarını açın | Bağlantılar doğru sayfalara gider | Ana Sayfa, İçerikler, Ekle, Hakkında sorunsuz açıldı | Geçti | `screenshots/01_ana_sayfa.png` |
| T6 | Ekranı 390 px genişliğe getirin; Tab ile gezinin | Yatay taşma olmaz; input ve düğmeye klavyeyle ulaşılır | Taşma olmadı, odak çerçevesi net göründü | Geçti | `screenshots/05_mobil_390px.png` |
| T7 | Ekle formundan yeni kart kaydedin, sayfayı yenileyin | Kart listede kalıcı olarak görünür | Yeni eklenen kart yenileme sonrası da göründü | Geçti | `screenshots/04_ekle_formu.png` |
| T8 | Sunucuyu durdurup yeniden başlatın | Önceki tüm kayıtlar SQLite'tan yeniden gelir | Sunucu açıldığında eklenen kart dahil tüm kayıtlar geldi | Geçti | — |
| T9 | Başlığı boş bırakıp gönderin | Kayıt oluşmaz; hata mesajı görünür | "Başlık alanı boş bırakılamaz." hatası çıktı, kayıt eklenmedi | Geçti | — |