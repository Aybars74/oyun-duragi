document.addEventListener("DOMContentLoaded", () => {
    const kartListesi = document.getElementById("kartListesi");
    const aramaInput = document.getElementById("aramaInput");
    const temizleBtn = document.getElementById("temizleBtn");
    const sonucSayaci = document.getElementById("sonucSayaci");
    const bosMesaj = document.getElementById("bosMesaj");
    const ekleForm = document.getElementById("ekleForm");
    const formMesaj = document.getElementById("formMesaj");

    let tumIcerikler = [];

    // 1. İçerikler sayfası: API'den verileri bir kez çek ve listele
    if (kartListesi) {
        fetch("/api/icerikler")
            .then((response) => {
                if (!response.ok) {
                    throw new Error("Veriler alınamadı.");
                }
                return response.json();
            })
            .then((data) => {
                tumIcerikler = data;
                kartlariGoster(tumIcerikler);
            })
            .catch(() => {
                sonucSayaci.textContent = "Veriler yüklenirken bir hata oluştu.";
            });

        // Yazdıkça başlığa göre filtrele
        aramaInput.addEventListener("input", () => {
            filtreleVeGoster();
        });

        // Temizle düğmesi
        temizleBtn.addEventListener("click", () => {
            aramaInput.value = "";
            filtreleVeGoster();
            aramaInput.focus();
        });
    }

    function filtreleVeGoster() {
        const aranan = aramaInput.value.trim().toLocaleLowerCase("tr-TR");

        const filtrelenen = tumIcerikler.filter((item) => {
            const baslik = item.baslik.toLocaleLowerCase("tr-TR");
            return baslik.includes(aranan);
        });

        kartlariGoster(filtrelenen);
    }

    function kartlariGoster(liste) {
        kartListesi.innerHTML = "";
        sonucSayaci.textContent = `${liste.length} sonuç bulundu.`;

        if (liste.length === 0) {
            bosMesaj.classList.remove("hidden");
            return;
        }

        bosMesaj.classList.add("hidden");

        liste.forEach((item) => {
            const card = document.createElement("article");
            card.className = "card";

            const baslikEl = document.createElement("h2");
            baslikEl.textContent = item.baslik;

            const aciklamaEl = document.createElement("p");
            aciklamaEl.textContent = item.aciklama;

            card.appendChild(baslikEl);
            card.appendChild(aciklamaEl);

            if (item.bilgi) {
                const bilgiEl = document.createElement("div");
                bilgiEl.className = "card-meta";
                bilgiEl.textContent = item.bilgi;
                card.appendChild(bilgiEl);
            }

            kartListesi.appendChild(card);
        });
    }

    // 2. Ekle sayfası: Form gönderimini yönet
    if (ekleForm) {
        ekleForm.addEventListener("submit", async (e) => {
            e.preventDefault();

            const baslik = document.getElementById("baslik").value.trim();
            const aciklama = document.getElementById("aciklama").value.trim();
            const bilgi = document.getElementById("bilgi").value.trim();

            if (!baslik) {
                mesajGoster("Başlık alanı boş bırakılamaz.", "error");
                return;
            }
            if (!aciklama) {
                mesajGoster("Açıklama alanı boş bırakılamaz.", "error");
                return;
            }

            try {
                const response = await fetch("/api/icerikler", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ baslik, aciklama, bilgi }),
                });

                const sonuc = await response.json();

                if (!response.ok) {
                    mesajGoster(sonuc.hata || "Kayıt eklenemedi.", "error");
                    return;
                }

                mesajGoster(
                    `"${sonuc.baslik}" başarıyla veritabanına eklendi!`,
                    "success"
                );
                ekleForm.reset();
            } catch {
                mesajGoster("Sunucuya bağlanırken bir hata oluştu.", "error");
            }
        });
    }

    function mesajGoster(metin, tip) {
        formMesaj.textContent = metin;
        formMesaj.className = `form-message ${tip}`;
        formMesaj.classList.remove("hidden");
    }
});