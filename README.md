# Çatı GES Uyum Paneli

Ankara, Mersin ve Zonguldak'ta çatıya kurulan bir güneş enerjisi sisteminin (GES) ortalama bir hanenin elektrik tüketimini aylık, günlük ve saatlik olarak ne kadar karşıladığını gösteren etkileşimli panel. S4IF Yeşil ve Dijital Beceriler Programı bitirme projesi kapsamında hazırlandı (2023 verisi).

## Panelde neler var

- **Seçimler:** sistem gücü (1–5 kWp veya yıllık tüketime eşit güç), zaman aralığı (yıllık ya da bir ay) ve şehir (tek şehir ya da üçü birlikte).
- **Kartlar:** güç (apartman / müstakil ev senaryosu etiketiyle), net karşılama, anlık karşılama ve öz tüketim.
- **Enerji özeti:** GES üretimi, hane tüketimi, şebekeye verilen ve şebekeden çekilen elektrik (kWh).
- **Grafikler:** aylık üretim/tüketim oranı, güce göre uyum ve seçilen ayın günlük analizi. Her grafik PNG olarak indirilebilir.

## Dosyalar

| Dosya | Açıklama |
| --- | --- |
| `index.html` | Panelin kendisi. Veriler, görsel, yazı tipleri ve d3 içinde; tarayıcıda çift tıklayınca internetsiz de açılır. |
| `streamlit_app.py` | Aynı paneli Streamlit içinde gösteren uygulama. |
| `data/aylik_sonuclar.json` | İl, güç ve aya göre üretim, tüketim, karşılama oranları ve şebeke kWh değerleri. Hesap kodu dosyanın `meta` alanında. |
| `data/gunluk_sonuclar.json` | Her gün için 1 kWp başına üretim, günlük tüketim ve her güçte aynı saatte karşılanan tüketim. |

## Veri ve yöntem

- **Üretim:** PVGIS 5.3 (Avrupa Komisyonu JRC), 2023 saatlik verisi, il merkezi koordinatı; 30° eğim, güney yönü, %14 sistem kaybı.
- **Tüketim:** EPİAŞ Şeffaflık Platformu 2023 il bazında aylık mesken tüketimi, TÜİK 2023 hane sayısına bölündü.
- **Saatlik profil:** EPİAŞ mesken (tek zamanlı) çarpan değerleri, 2023 (Ankara ve Zonguldak için Başkent EDAŞ, Mersin için Toroslar EDAŞ).
- **Hesap:** üretim ve tüketim yılın 8.760 saati için karşılaştırıldı, batarya yok.
  - Net karşılama = üretim ÷ tüketim
  - Anlık karşılama = Σ min(üretim, tüketim) ÷ tüketim
  - Öz tüketim = Σ min(üretim, tüketim) ÷ üretim
- **Çatı:** Kutlu vd. (2022) Ankara örnek binalarına göre apartmanda daire başına 0,2–1,9 kWp, müstakil evde 3–13 kWp sığar.

## Çalıştırma

- **Tarayıcıda:** `index.html` dosyasını açmak yeterli.
- **Streamlit ile:**
  ```bash
  pip install -r requirements.txt
  streamlit run streamlit_app.py
  ```

## Yayınlama

- **GitHub Pages:** Depoda Settings → Pages → Branch: `main`, klasör `/ (root)` → Save. Birkaç dakika sonra panel `https://<kullanıcı-adı>.github.io/<depo-adı>/` adresinde açılır.
- **Streamlit Community Cloud:** share.streamlit.io → Create app → bu depoyu, `main` dalını ve `streamlit_app.py` dosyasını seç → Deploy.

## Lisanslar ve araçlar

- Yazı tipleri: Bricolage Grotesque ve IBM Plex Mono (SIL Open Font License 1.1).
- Grafik kütüphanesi: d3.js 7.8.5 (ISC lisansı).
- Panel ve hesaplamalar yapay zekâ (Claude, Anthropic) yardımıyla hazırlandı; ham veriler EPİAŞ ve TÜİK'ten indirildi.
