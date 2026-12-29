# Üretime hazırlık durumu – rev1.2

**Sonuç: ilk prototip siparişi için hazır. Seri üretim için hazır değil.** Fiziksel kart yok; laboratuvar testi yapılmadı.

## Kanıt türleri

| Tür | Durum | Kanıt |
|---|---|---|
| CAD doğrulaması | tamam | `../Validation/checks.json`, `ERC/`, `DRC/` |
| Gerber'in bağımsız okunması | tamam | `../Validation/Mechanical/gerber_audit.txt` |
| Hesap | tamam | `POWER-ANALYSIS.md`, `../Validation/Thermal/calculation_output.txt` |
| Simülasyon | yalnız USB empedansı (2B sonlu fark) | `../tools/usb_z.py`, `source/04_usb.md` |
| Laboratuvar testi | **yapılmadı** | `PROTOTYPE-TEST-PLAN.md` |

## Belgelenmiş istisnalar

| Konu | Neden |
|---|---|
| J3 iç delik–bakır 0,194 mm (genel kural 0,20) | USB4105 üreticisinin kendi pad deseni. Yalnız J3 için `MakerNano32.kicad_dru` kuralı. Kural kaldırılınca DRC tam 4 hata verir, hepsi bu dört pad'dir |
| Geçiş halkası 0,10 mm (rev0.4'te 0,15) | 0,50/0,30 mm geçiş; JLCPCB'nin yayımladığı sınırların içinde. Ada dikişleri için gerekli |
| USB soketi courtyard'ı daraltıldı | Komşu 0402 parçalar pad'lerin 0,3 mm dışındadır |
| GND dolgu boşluğu 0,15 mm (rev0.5: 0,20) | Dar aralara da bakır girsin diye. USB çifti çevresinde 0,20 mm kuralı `MakerNano32.kicad_dru` içindedir |
| KiCad'in yazı kalınlığı kontrolü kapalı (eşik 0) | Yazılar TrueType (Bahnschrift Bold). KiCad, eşik 1 µm olsa bile N ve 8 gibi harflerin köşe birleşimlerini uyarı sayar. Yerine `tools/check_silk_vias.py` gerçek çizgiyi ölçer: en az 0,12 mm |
| KiCad modül courtyard'ı değiştirildi | Standart courtyard 48 × 21 mm anten boşluğunu parça gibi gösterir. Yerine gövde + pad courtyard'ı ve ayrı anten yasak bölgesi kondu |

Ana kartta hiçbir DRC/ERC kuralı "yok say" durumunda değildir; dışlama listesi boştur. Taşıyıcı örnek kartı KiCad varsayılan kural ayarlarını kullanır.

## Sipariş öncesi

1. `../Manufacturing/Fabrication/FAB_NOTES.md` içindeki dört soruyu üreticiye sorun.
2. Stokları yeniden kontrol edin. **Pil soketi L-KLS1-2.50-02-RM-R Özdisan'da stokta yok (5–6 hafta).** Aynı ölçüde Megastar ZX-XH2.54-2PWT LCSC'de var (C7429671, 135 285 adet). Diğer en düşükler: KMC3S110RY 3 370, B3U 4 896, U1 4 944.
3. CPL dönüş açılarını dizgicinin önizlemesinde kontrol edin: U1, U2, U3, Q1, Q2, D1–D8, J3 ve **alt yüzdeki J4**.

## Prototipte kapanması gerekenler

| No | Risk | Neden | Test |
|---|---|---|---|
| R1 | Anten menzili | İlk header pini anten alanına 4,14 mm (hesap); DevKitC-1'den (2,9 mm) uzak, ölçülmedi | T20 |
| R2 | RF basamağında 3V3 çökmesi | MLCC öngerilim eğrileri okunmadı; bulk modülden ≈ 25 mm uzakta | T08 |
| R3 | Buck gürültüsünün alıcı duyarlılığına etkisi | 1 MHz anahtarlama, bobin antenden ≈ 27 mm | T10, T20 |
| R4 | USB-C mekanik dayanımı | 1,0 mm PCB ve 0,60 mm kısa ayak | T23 |
| R5 | Buton erişimi | Header takılıyken pim uçları butonların 3 mm yanında kalır | elle deneme |
| R6 | C4 (0402) J1.01 ile J1.02 arasında | Header elle lehimlenirken dikkat | montaj |
| R7 | Header deliği toleransı | Ø1,00 −0,08 ile pim köşegeni 0,905: pay 0,015 mm | montaj |
| R9 | Pil soketi deseni | JST'nin 3+ pin SMT deseninden 2 pine uyarlandı, Megastar çizimiyle karşılaştırıldı; KLS çizimi açılamadı | parçayı kartta dene |
| R10 | USB gerilim payı | İki diyot nedeniyle USB ≈ 4,3 V altında yetersiz | T11, T27 |
| R11 | Ters pil koruması | yalnız hesap | T26 |
| R8 | EN RC'si modülden ≈ 30 mm iz uzakta | Modül kenarında yer yok | T04, T24 |

## Bilinen sınırlar

- 5V girişinde sigorta ve ters kutup koruması yok.
- 3V3 geri besleme ve güçsüzken GPIO sürme desteklenmez.
- Şarjda güvenlik zamanlayıcısı yoktur, pil sıcaklığı izlenmez; açma/kapama anahtarı ve pil gerilimi ölçümü yoktur.
- İki yüzde SMD vardır: J4 alt yüzdedir, ikinci dizgi ya da elle lehim gerekir. Montaj B'de (taşıyıcıya lehim) J4 takılmaz.
- USB suspend akım sınırına uyumlu değildir (R9 ≈ 2,4 mA).
- J4 ve U3'ün 3B modeli yaklaşık dış ölçüdür.
- 3D görünümdeki USB modeli 0,95 mm ayaklı sürümdür; siparişteki -060'ın ayağı 0,60 mm'dir. F1 modeli gerçek parçadan (≤ 1,4 mm bant cebi) alçaktır. İkisi de toplam yüksekliği değiştirmez.
