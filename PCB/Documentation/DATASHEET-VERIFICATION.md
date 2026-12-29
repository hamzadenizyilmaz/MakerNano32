# Datasheet doğrulaması – rev1.2

Belgeler 28.12.2026'da, U3 ve Q1 belgeleri 29.12.2026'da açılıp okundu. Ayrıntılı tablo: `source/05_datasheet.md` (Espressif), `source/04_usb.md` (USB), `../Validation/Thermal/POWER_RESEARCH_preliminary.md` (güç, ön çalışma).

| Konu | Belge değeri | Karttaki uygulama | Kaynak | Sonuç |
|---|---|---|---|---|
| Modül varyantı | N16: 16 MB Quad flash, PSRAM yok, −40…85 °C | ESP32-S3-WROOM-1-N16 | WROOM-1 DS v1.8 Tablo 1-1 | uygun |
| 41 pad eşlemesi | Tablo 3-1 | 41/41 net | DS Tablo 3-1, s.11–12 | uygun |
| GPIO35/36/37 | Quad flash modüllerinde serbest | J2.14/13/12 | DS Tablo 3-1 notu | uygun |
| VDD33 | 3,0 / 3,3 / 3,6 V; kaynak ≥ 0,5 A | en kötü 3,247 V (VBUS 4,4 V, 500 mA, hesap); 1 A sınıfı U2 | DS Tablo 6-2 | uygun |
| Tepe akım | 355 mA (802.11b TX) | – | DS Tablo 6-4 | bütçede |
| EN | 10 kΩ + 1 µF; tSTBL ≥ 50 µs; VIL ≤ 0,25·VDD | R5 10 k, C5 1 µF, ≈ 13,9 ms | DS bölüm 9, HDG "Chip Power-up" | uygun |
| GPIO0 | dahili + harici çekme, büyük C yok | R6 10 k, C yok | HDG "Strapping Pins" | uygun |
| GPIO3/45/46 | açılış ayarı | karta yük bağlı değil, başlığa çıkar | DS bölüm 4 | uygun; kullanıcı uyarısı PINOUT.pdf'te |
| USB | D− = GPIO19 (pad 13), D+ = GPIO20 (pad 14), 22/33 Ω, yonga yanında | R3/R4 22 Ω, pad 13/14'e ≤ 6,8 mm | HDG "USB"; DS Tablo 3-1 | uygun |
| Modül beslemesi | 22 µF + 0,1 µF | C2+C3 44 µF düzlemde, C4 **10 µF** pad yanında | DS Şekil 9-1 | **bilinçli sapma**, bkz. POWER-ANALYSIS |
| Anten | taban kartın dışında, besleme noktası kenara yakın | anten tamamen dışarıda, 0,25 mm pay | HDG "PCB Layout for Modules" | uygun; köşe yerleşimi değil (DevKitC-1 gibi) |
| Pad deseni | Şekil 11-1 | 40 çevre pad'de 0,000 mm sapma | DS s.45 | uygun |
| U2 yapılandırma | VSET açık = 3,3 V; 100 kΩ = 1 MHz, otomatik PFM/PWM | pin 1 boş, R10 100 k %1 | TI SLVSGE0B Tablo 8-1, 8-2 | uygun |
| U2 dış parçalar | L 1–4,7 µH (1 µH 1 MHz'te önerilmez), C_IN etkin ≥ 3 µF, C_OUT 10–100 µF | 2,2 µH, 10 µF + 100 nF, 2 × 22 µF + 10 µF | SLVSGE0B s.4 | uygun |
| U3 bacakları | 1 TEMP, 2 PROG, 3 GND, 4 VCC, 5 BAT, 6 STDBY, 7 CHRG, 8 CE | bağımsız tabloyla karşılaştırıldı | Top Power TP4056 s.2 | uygun |
| U3 besleme | 4,0–8,0 V | VBUS_F ≈ 4,4–5,2 V | s.2 | uygun; sıcak takma tepesi ölçülmeli |
| U3 akımı | 1200 / RPROG (tablo: 4 k → 300 mA) | 3,9 k → 308 mA | s.3 | uygun |
| D8 bacakları | 1 VDD, 2 DOUT, 3 VSS, 4 DIN | aynı | Inolux v1.1 s.2, WS2812B s.2 | uygun |
| D8 giriş eşiği | 3,4 V @ VDD 5,0 V | VSYS 4,1 V'ta ≈ 2,8 V | Inolux s.4 | uygun; harici giriş > 5,2 V'ta sınırda |
| J4 pad deseni | pin 1,3 × 4,5; tutucu 1,8 × 3,9; toplam 11,0 mm | aynı, 2 devreye uyarlandı | JST eXH s.3; Megastar çizimi | uygun |
| Q1, Q2 | VGS ±12 V, 85 mΩ @−2,5 V, 1 G 2 S 3 D | geçit GND, en çok 4,2 V | AOS AO3401A | uygun |
| L1 | Isat 2,8 A, Irms 2,2 A, DCR 84 mΩ (maks sütunu) | U2 akım sınırı ≤ 2,1 A | Murata J(E)TE243A-9102J s.2 | uygun |
| D4 | VF ≤ 0,45 V @1 A, 40 V | ters akım engeli | Diodes DS30516 s.2 | uygun |
| J3 | ayak 0,60 ±0,15 mm (-060) | 1,0 mm PCB'den taşmaz | GCT USB4105 rev B4 | uygun; **-GF-A (0,95 mm) uygun değil** |
| CC | her biri ayrı Rd | R1, R2 5,1 k %1 | USB Type-C R2.0 | uygun |
| D1 | 1/6 = hat 1, 3/4 = hat 2, 2 = GND, 5 = ray | D− = 1/6, D+ = 3/4, 5 = SYS_5V (bkz. POWER-ANALYSIS) | ST USBLC6-2 | uygun |
| Yarım delik | delik ≥ 0,5–0,6; delik–delik ≥ 0,5; köşe–bakır ≥ 1,0 | 0,60; 0,77; 1,05 mm (değişmedi) | JLCPCB yardım ve kabiliyet sayfaları | uygun |

## Doğrulanamayanlar

- KLS L-KLS1-2.50-02-RM-R çizimi açılamadı.
- TP4056 ESOP8 alt pad ölçüsü üretici çiziminden değil, KiCad'in bu parça için önerdiği footprint'tendir.
- B3U-1000P pad deseni KiCad kütüphanesinden alındı; Omron çizimiyle ayrıca karşılaştırılmadı.
- MLCC DC öngerilim eğrileri okunmadı; etkin değerler varsayımdır.
- IPC-2152 tablolarına erişilemedi, IPC-2221 kullanıldı.
- N16 modüllerinde VDD_SPI eFuse durumunun fabrikada yakılıp yakılmadığı belgede bulunamadı; GPIO45 bu yüzden açılışta yüksek sürülmemelidir.
- Brownout: modül veri sayfasında eşik yok; TRM'de donanım varsayılanı 2,7 V.
