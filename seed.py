import os
import sqlite3

DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "site.db")

def init_db():
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open("schema.sql", "r", encoding="utf-8") as f:
        cursor.executescript(f.read())

    # Eğer tablo boşsa başlangıç verilerini ekle
    cursor.execute("SELECT COUNT(*) FROM icerik")
    if cursor.fetchone()[0] == 0:
        ornek_veriler = [
            (
                "Taktiksel FPS",
                "Refleks, nişan alma yeteneği, harita kontrolü ve takım iletişiminin ön planda olduğu rekabetçi birinci şahıs nişancı oyunlarıdır.",
                "Örnekler: Counter-Strike 2, Valorant, Rainbow Six Siege"
            ),
            (
                "Aksiyon RPG (ARPG)",
                "Karakter geliştirme, ekipman toplama ve gerçek zamanlı hızlı dövüş mekaniklerini birleştiren hikâye odaklı rol yapma oyunlarıdır.",
                "Örnekler: Elden Ring, The Witcher 3, Diablo IV"
            ),
            (
                "Gerçek Zamanlı Strateji (RTS)",
                "Kaynak yönetimi, üs kurma ve ordu kontrolünün eşzamanlı yapıldığı, hızlı karar alma gerektiren taktiksel oyun türüdür.",
                "Örnekler: Age of Empires IV, StarCraft II"
            ),
            (
                "Hayatta Kalma (Survival)",
                "Oyuncunun sınırlı kaynaklarla çevreyi keşfederek barınak kurduğu, üretim yaptığı ve zorlu doğa ya da düşman koşullarına direndiği türdür.",
                "Örnekler: Rust, Subnautica, The Forest"
            ),
            (
                "Simülasyon ve Yönetim",
                "Gerçek dünyadaki işletme, şehir kurma veya günlük yaşam dinamiklerini detaylı mekaniklerle modelleyen rahatlatıcı ama stratejik oyunlardır.",
                "Örnekler: Cities: Skylines II, Euro Truck Simulator 2, Stardew Valley"
            ),
            (
                "Roguelike / Roguelite",
                "Rastgele oluşturulan bölümler, kalıcı ölüm mekaniği ve her denemede yeni yetenek kombinasyonları sunan yüksek tekrar oynanabilirlikli türdür.",
                "Örnekler: Hades, Dead Cells, Slay the Spire"
            )
        ]
        cursor.executemany(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            ornek_veriler
        )
        conn.commit()
        print("Veritabanı oluşturuldu ve 6 oyun türü eklendi.")
    else:
        print("Veritabanında zaten kayıtlar mevcut.")

    conn.close()

if __name__ == "__main__":
    init_db()