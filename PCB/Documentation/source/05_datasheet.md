> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# 05 — ESP32-S3-WROOM-1-N16 datasheet doğrulaması (MakerNano32 rev0.4 → rev0.5)

Erişim: 2026-12-28. Proje yalnız okundu, KiCad açılmadı. "s." = belgenin kendi sayfa numarası.

| Kısaltma | Belge | Durum |
|---|---|---|
| MOD | ESP32-S3-WROOM-1/1U Datasheet v1.8 (2026-03-02) | Okundu; s.3, 11, 13, 15, 27, 28, 41, 42, 45 görüntüden de kontrol edildi |
| CHIP | ESP32-S3 Series Datasheet v2.2 | İlgili sayfalar okundu (s.17-19, 30, 65) |
| TRM | ESP32-S3 TRM v1.8 | Yalnız brownout bölümleri okundu (s.574-575, 623) |
| HDG-S / HDG-P | HW Design Guidelines "latest": Schematic Checklist / PCB Layout Design | Okundu; HTML olduğu için sayfa no yok, bölüm adı verildi |
| DK | ESP32-S3-DevKitC-1 v1.1 kılavuzu; şema SCH_…_V1.1_20221130 sayfa 2/2 | Okundu |
| KCFG | ESP-IDF "latest" esp32s3 Kconfig Reference | Yalnız brownout seçenekleri |

## 0. Uyuşmazlıklar ve boşluklar

**Pad → fonksiyon uyuşmazlığı: YOK (41/41). Land pattern sapması: YOK (0,000 mm).**

| # | Bulgu | Kaynak | Tür / rev0.5 için |
|---|---|---|---|
| B1 | USB D+/D- için GND'ye opsiyonel (NC) kondansatör yeri rev0.4 şemasında yok; 22R seri dirençler var | HDG-S "USB"; HDG-P "USB" | Öneri eksik; zorunlu değil. DevKitC-1'de de yok |
| B2 | U0TXD (GPIO43) hattında 499 ohm seri direnç yok | HDG-S "UART" | Öneri eksik; zorunlu değil. DevKitC-1 0 ohm kullanır (R9) |
| B3 | Proje footprint'inde anten keepout zone'u yok; Espressif'in KiCad footprint'inde var (18 x 5,95 mm). Rev0.4 kartında ayrı keepout çizilmiş | Espressif kicad-libraries; MakerNano32.kicad_pcb | Yerleşim sıfırlanırsa keepout'u yeniden koymak ŞART |
| B4 | Modül dar kenarda ORTADA (şekildeki konum 2). Espressif'in ✓ verdiği konumlar 3 ve 4: besleme noktası kart köşesine yakın | HDG-P "Positioning a Module on a Base Board" | Öneriden sapma; 2x18 simetrik başlıkla kaçınılmaz. RF testi gerekir |
| B5 | Modül TEK reflow ile lehimlenmeli | MOD §12.3 s.47 | Tek yüz montajı destekler |
| B6 | PIN_MAP notu "GPIO3 boştadır, çekilmez": iç çekme yok, MOD dış devreyle belirlenmesini ister; ancak varsayılan eFuse'ta (STRAP_JTAG_SEL=0) GPIO3 yok sayılır | MOD §4.4 s.15, Tablo 4-5 s.16 | Varsayılan eFuse ile sorun değil |

## 1. Modül varyantı

| Özellik | Değer | Kaynak |
|---|---|---|
| Parça | ESP32-S3-WROOM-1-N16, PCB anten | MOD Tablo 1-1 s.3; §1.1 s.2 |
| Flash | 16 MB Quad SPI; varsayılan maks. 80 MHz | MOD Tablo 1-1 s.3; not 3 s.4 |
| PSRAM | Yok ("-") | MOD Tablo 1-1 s.3 |
| Ortam sıcaklığı | -40…85 °C | MOD Tablo 1-1 s.3 |
| Boyut | 18,0 x 25,5 x 3,1 mm | MOD Tablo 1-1 s.3 |
| GPIO35/36/37 | N16'da KULLANILABİLİR; yalnız Octal PSRAM'li (R8 / R16V) modüllerde dolu | MOD Tablo 3-1 dipnot b, s.12; DK "Description of Components" notu |
| GPIO47/48 | N16'da 3,3 V; yalnız R16V'de 1,8 V | MOD Tablo 3-1 dipnot c, s.12 |
| GPIO sayısı | Modülde 36; eksi 19/20 (USB) ve 13/14/21 (NC) = 31 | MOD §1.1 s.2; hesap |

## 2. 41 pad'in tamamı

Kaynak: MOD Tablo 3-1, s.11 (pad 1-31) ve s.12 (pad 32-41). Karşılaştırılanlar: `build_sch.py` `m` sözlüğü (31/31), `PIN_MAP.csv` pad + ADC sütunu (31/31), `MakerNano32.kicad_pcb` U1 pad netleri (41/41).

| Pad | Ad | Ana işlevler | rev0.4 neti | Sonuç |
|---|---|---|---|---|
| 1 | GND | GND | GND | DOĞRU |
| 2 | 3V3 | Besleme | +3V3 | DOĞRU |
| 3 | EN | Yüksek = açık; boşta bırakılmaz | EN | DOĞRU |
| 4 | IO4 | GPIO4, TOUCH4, ADC1_CH3 | GPIO4 | DOĞRU |
| 5 | IO5 | GPIO5, TOUCH5, ADC1_CH4 | GPIO5 | DOĞRU |
| 6 | IO6 | GPIO6, TOUCH6, ADC1_CH5 | GPIO6 | DOĞRU |
| 7 | IO7 | GPIO7, TOUCH7, ADC1_CH6 | GPIO7 | DOĞRU |
| 8 | IO15 | GPIO15, U0RTS, ADC2_CH4, XTAL_32K_P | GPIO15 | DOĞRU |
| 9 | IO16 | GPIO16, U0CTS, ADC2_CH5, XTAL_32K_N | GPIO16 | DOĞRU |
| 10 | IO17 | GPIO17, U1TXD, ADC2_CH6 | GPIO17 | DOĞRU |
| 11 | IO18 | GPIO18, U1RXD, ADC2_CH7 | GPIO18 | DOĞRU |
| 12 | IO8 | GPIO8, TOUCH8, ADC1_CH7 | GPIO8 | DOĞRU |
| 13 | IO19 | GPIO19, ADC2_CH8, **USB_D-** (varsayılan) | USB_D_N | DOĞRU |
| 14 | IO20 | GPIO20, ADC2_CH9, **USB_D+** (varsayılan) | USB_D_P | DOĞRU |
| 15 | IO3 | GPIO3, TOUCH3, ADC1_CH2 | GPIO3 | DOĞRU |
| 16 | IO46 | GPIO46 | GPIO46 | DOĞRU |
| 17 | IO9 | GPIO9, TOUCH9, ADC1_CH8, FSPIHD | GPIO9 | DOĞRU |
| 18 | IO10 | GPIO10, TOUCH10, ADC1_CH9, FSPICS0 | GPIO10 | DOĞRU |
| 19 | IO11 | GPIO11, TOUCH11, ADC2_CH0, FSPID | GPIO11 | DOĞRU |
| 20 | IO12 | GPIO12, TOUCH12, ADC2_CH1, FSPICLK | GPIO12 | DOĞRU |
| 21 | IO13 | GPIO13, TOUCH13, ADC2_CH2, FSPIQ | NC | DOĞRU (bilinçli NC) |
| 22 | IO14 | GPIO14, TOUCH14, ADC2_CH3, FSPIWP | NC | DOĞRU (bilinçli NC) |
| 23 | IO21 | GPIO21 | NC | DOĞRU (bilinçli NC) |
| 24 | IO47 | GPIO47, SPICLK_P_DIFF | GPIO47 | DOĞRU |
| 25 | IO48 | GPIO48, SPICLK_N_DIFF | GPIO48 | DOĞRU |
| 26 | IO45 | GPIO45 | GPIO45 | DOĞRU |
| 27 | IO0 | GPIO0 | GPIO0 | DOĞRU |
| 28 | IO35 | GPIO35, SPIIO6, FSPID | GPIO35 | DOĞRU |
| 29 | IO36 | GPIO36, SPIIO7, FSPICLK | GPIO36 | DOĞRU |
| 30 | IO37 | GPIO37, SPIDQS, FSPIQ | GPIO37 | DOĞRU |
| 31 | IO38 | GPIO38, FSPIWP | GPIO38 | DOĞRU |
| 32 | IO39 | MTCK, GPIO39 | GPIO39 | DOĞRU |
| 33 | IO40 | MTDO, GPIO40 | GPIO40 | DOĞRU |
| 34 | IO41 | MTDI, GPIO41 | GPIO41 | DOĞRU |
| 35 | IO42 | MTMS, GPIO42 | GPIO42 | DOĞRU |
| 36 | RXD0 | U0RXD, GPIO44 | GPIO44 | DOĞRU |
| 37 | TXD0 | U0TXD, GPIO43 | GPIO43 | DOĞRU |
| 38 | IO2 | GPIO2, TOUCH2, ADC1_CH1 | GPIO2 | DOĞRU |
| 39 | IO1 | GPIO1, TOUCH1, ADC1_CH0 | GPIO1 | DOĞRU |
| 40 | GND | GND | GND | DOĞRU |
| 41 | EPAD | GND | GND (9 SMD + 12 via) | DOĞRU |

## 3. Besleme ve akım

| Parametre | Min | Tip | Maks | Kaynak |
|---|---|---|---|---|
| VDD33 çalışma | 3,0 V | 3,3 V | 3,6 V | MOD Tablo 6-2 s.27 |
| VDD33 mutlak maks. | -0,3 V | – | 3,6 V | MOD Tablo 6-1 s.27 |
| Harici kaynağın verebileceği akım | 0,5 A | – | – | MOD Tablo 6-2 s.27; HDG-S "Power Supply": ≥ 500 mA |
| Wi-Fi TX tepe, 802.11b 1 Mbps @20,5 dBm | – | – | **355 mA** (Peak) | MOD Tablo 6-4 s.28 |
| Wi-Fi TX tepe, 11g / HT20 / HT40 | – | – | 297 / 286 / 285 mA | MOD Tablo 6-4 s.28 |
| Wi-Fi RX, HT20 / HT40 | – | – | 95 / 97 mA | MOD Tablo 6-4 s.28 |
| BLE TX @20 dBm | – | – | 344 mA | MOD Tablo 6-5 s.28 |
| Çift çekirdek 240 MHz, 128-bit erişim, RF kapalı | – | 91,7 / 107,9 mA (çevre birimi kapalı / açık) | – | MOD Tablo 6-6 s.29 |
| EN düşük (kapalı) | – | 1 µA | – | MOD Tablo 6-7 s.30 |

Koşul: 3,3 V, 25 °C, TX %100 görev (MOD §6.4.1 s.28). 355 mA modülün akımıdır; LED ve 3V3 başlığındaki dış yükler buna eklenir.

- Besleme pad'i 2; GND pad'leri 1, 40, 41 (EPAD). MOD Tablo 3-1.
- EPAD'i lehimlemek zorunlu değil, ısıl performansı iyileştirir; fazla pasta modülü kaldırıp diğer padleri bozabilir. MOD §9 s.41.
- 3,3 V flash, VDD3P3_RTC'den 14 ohm üzerinden beslenir; VDD3P3_RTC 3,0 V üstünde kalmalı. HDG-S "Digital Power Supply".

## 4. Çevre devresi

| Devre | Espressif | rev0.4 | Sonuç | Kaynak |
|---|---|---|---|---|
| 3V3 kapasiteleri | 22 µF + 0,1 µF | C3 22 µF + C4 100 nF (+ C2 22 µF LDO çıkışı) | UYGUN (nominal) | MOD Şekil 9-1 s.41 |
| Güç girişi | ≥ 10 µF + ESD diyotu | C1 10 µF, C6 100 nF, D2 VBUS'ta | Değerce uygun | HDG-S "Power Supply" |
| EN RC | 10k + 1 µF | R5 10k, C5 1 µF | UYGUN | MOD §9 s.41; HDG-S "Chip Power-up and Reset Timing"; DK R5/C6 |
| EN butonu | Şekil 9-1: 0,1 µF + 0 ohm; DK: 0,1 µF NC | Yalnız buton; EN'de C5 var | UYGUN | MOD Şekil 9-1; DK SW2/C14 |
| GPIO0 çekme | Dış pull-up önerilir (değer verilmemiş) | R6 10k | UYGUN | HDG-S "Strapping Pins" |
| GPIO0 kondansatörü | Yüksek değerli kondansatör KOYMA | Yok | UYGUN | HDG-S "Strapping Pins"; DK C13 NC |
| USB seri R | Yer ayır, başlangıç 22/33 ohm, çipe yakın | R3/R4 22R | UYGUN. MOD Şekil 9-1'de 0 ohm, DK'de yok | HDG-S "USB" |
| USB C | GND'ye, başlangıçta takılmaz (dirençle konnektör arasında) | Yok | B1 | HDG-S "USB" şekli |
| U0TXD seri R | 499 ohm | Yok | B2 | HDG-S "UART" |
| ADC girişi | GND'ye 0,1 µF | Yok (kullanıcıya bırakılır) | Bilgi | HDG-S "ADC" |

Kararsız ya da yavaş yükselen beslemede RC yetmeyebilir; yaklaşık 3,0 V eşikli gerilim denetleyicisi önerilir (HDG-S "Chip Power-up and Reset Timing"). Kartta yok.

## 5. EN (CHIP_PU) zamanlaması

| Parametre | Değer | Kaynak |
|---|---|---|
| tSTBL (raylar kararlı → EN yüksek) | min 50 µs | MOD Tablo 4-6 s.16; HDG-S |
| tRST (EN < VIL_nRST) | min 50 µs | MOD Tablo 4-6 s.16; HDG-S |
| VIL_nRST | -0,3 V … 0,25 x VDD (3,3 V'ta 0,825 V) | MOD Tablo 6-3 s.28 |
| VIH_nRST | 0,75 x VDD (3,3 V'ta 2,475 V) … VDD + 0,3 V | MOD Tablo 6-3 s.28 |
| Zamanlama şeklindeki ray eşiği | 2,8 V | MOD Şekil 4-2 s.16 |
| Strapping kurulum tSU / tutma tH | min 0 ms / 3 ms | MOD Tablo 4-2 s.14 |

Hesap (nominal, ideal basamak): tau = 10 ms; EN 0,25 x VDD'ye 2,9 ms'de, 0,75 x VDD'ye 13,9 ms'de ulaşır. 50 µs koşuluna göre büyük pay. LDO'nun gerçek yükselişi ölçülmedi. EN izi kısa tutulmalı (HDG-S).

## 6. Strapping ve boot

| Pin | Varsayılan | Bit | Etki | Kart kuralı |
|---|---|---|---|---|
| GPIO0 | Zayıf pull-up | 1 | Boot modu | 10k + BOOT butonu |
| GPIO3 | Boşta | – | JTAG kaynağı (varsayılan eFuse'ta yok sayılır) | Çekme gerekmez |
| GPIO45 | Zayıf pull-down | 0 | VDD_SPI: 0 → 3,3 V, 1 → **1,8 V** (VDD_SPI_FORCE=0 iken) | Açılışta dışarıdan YÜKSEK sürme; N16'nın 3,3 V flash'ı çalışmayabilir |
| GPIO46 | Zayıf pull-down | 0 | Boot modu, ROM mesajı | İndirme için düşük olmalı |

Kaynak: MOD Tablo 4-1 s.13, Tablo 4-4 s.15, Tablo 4-5 s.16. İç çekme tipik 45 kohm (MOD Tablo 6-3 s.27).

| Boot modu | GPIO0 | GPIO46 |
|---|---|---|
| SPI Boot (varsayılan) | 1 | Fark etmez |
| Joint Download (USB-Serial-JTAG, USB-OTG, UART) | 0 | 0 |

Kaynak: MOD Tablo 4-3 s.14; HDG-S "Strapping Pins". USB CDC-ACM üzerinden reset ve indirme moduna giriş desteklenir (MOD §5.2.1.8 s.23).

## 7. USB, UART0, JTAG

| İşlev | GPIO → pad | Kaynak |
|---|---|---|
| USB_D- | GPIO19 → 13 | MOD Tablo 3-1 s.11; HDG-S "USB" |
| USB_D+ | GPIO20 → 14 | aynı |
| U0TXD / U0RXD | GPIO43 → 37 / GPIO44 → 36 | MOD Tablo 3-1 s.12; HDG-S "UART" |
| MTCK / MTDO / MTDI / MTMS | GPIO39 → 32 / 40 → 33 / 41 → 34 / 42 → 35 | MOD Tablo 3-1 s.12 |

- USB yerleşimi: 90 ohm ±%10 diferansiyel, eşit boy, paralel, az via, kesintisiz GND referansı, R/C çipe yakın (HDG-P "USB").
- USB-OTG indirme modunda GPIO39 ve 38 DÜŞÜK, GPIO40 YÜKSEK çıkış olur (HDG-S "USB" tablosu).

## 8. Land pattern: datasheet ve proje footprint'i

Kaynak: MOD Şekil 11-1 s.45, modül gövdesi Şekil 10-1 s.42. Orijin gövde merkezi (18 x 25,5).

| Boyut (mm) | Datasheet | Footprint | Fark |
|---|---|---|---|
| Çevre pad | 40 adet 1,5 x 0,9 | 40 adet 1,5 x 0,9 | 0 |
| Hatve | 1,27 | 1,27 | 0 |
| Sol–sağ pad merkezleri | 17,5 | ±8,75 = 17,5 | 0 |
| Pad 1 merkezi, üst kenardan | 7,49 | -5,26 → 7,49 | 0 |
| Pad 1–14 açıklığı | 16,51 | 16,51 | 0 |
| Pad 14 merkezi, alt kenardan | 1,5 | 11,25 → 1,5 | 0 |
| Pad 15 / 26 merkezi, yan kenardan | 2,015 | ±6,985 → 2,015 | 0 |
| Pad'in gövde dışına taşması | 0,5 | 0,5 | 0 |
| EPAD | 3x3 adet 0,9 x 0,9, aralık 0,5, toplam 3,7 x 3,7 | aynı | 0 |
| EPAD merkezi | soldan 7,5; alttan 10,29 | (-1,50; 2,46) → 7,5; 10,29 | 0 |
| EPAD via | 12 adet; çap VERİLMEMİŞ | 12 adet, 0,6 / delik 0,3 | Adet uyumlu, çap karşılaştırılamadı |
| Anten alanı | 6 | Fab çizgisi -6,75 → 6 | 0 |

40 pad'in betikle hesaplanan en büyük konum sapması: 0,0000 mm. Espressif'in kicad-libraries footprint'i de aynı geometri; orijini Y'de 3 mm kaymış.

Modül toleransları (Şekil 10-1 s.42): 18 ±0,2; 25,5 ±0,2; yükseklik 3,1 ±0,15; modül PCB'si 0,8. Toplam yükseklik hesabında en kötü durum 3,25 mm.

## 9. Anten yerleşimi (HDG-P "Positioning a Module on a Base Board")

| Kural | rev0.4 |
|---|---|
| Anten kart dışına taşmalı, besleme noktası kenara yakın | Gövde üstü y=73,0; kart kenarı y=79,0 → 6,0 mm taşma. UYGUN |
| Tercih edilen konum köşe (3, 4) | Ortada (B4) |
| Taşamıyorsa: şekilde min 15 mm yan açıklık, besleme tarafında maks 2 mm, üstte maks 1 mm | Taşma olduğu için bu şekil doğrudan uygulanmaz |
| Kutuda her yönde ≥ 15 mm açıklık | Son ürün konusu |
| Anten yakınında yeterli GND ve sık via; USB, UART izleri ve pinler antenden uzak | Yerleşimde gözetilmeli |

Ana güç izi ≥ 25 mil (0,635 mm); katman geçişinde en az iki via (HDG-P "Four-Layer PCB Design"; çip tasarımı için yazılmış).

## 10. Brownout

| Bilgi | Değer | Kaynak |
|---|---|---|
| MOD ve CHIP datasheet | Eşik YOK ("brown" araması sonuçsuz) | – |
| Donanım varsayılanı | **2,7 V**; VDD3P3, VDD3P3_RTC, VDD3P3_CPU izlenir | TRM §10.3.4.4 s.574 |
| ESP-IDF seçenekleri | 2,44 / 2,56 / 2,67 / 2,84 / 2,98 / 3,19 / 3,30 V; belge "tahmini" der | KCFG "Brownout voltage level" |
| ESP-IDF varsayılan seviyesi | Sayfada belirtilmemiş, DOĞRULANAMADI | – |

Eşik toleransı verilmemiş. Tasarım ölçütü brownout değil, modülde ≥ 3,0 V olmalı.

## 11. Açılış glitch'leri

Kaynak: CHIP Tablo 2-2 s.18-19; HDG-S "GPIO" tablosu. Her biri tipik 60 µs.

| Pin | Glitch |
|---|---|
| GPIO1–14, 15 (XTAL_32K_P), 16 (XTAL_32K_N), 17 | Düşük |
| GPIO18 | Düşük ve yüksek |
| GPIO19 | Düşük + iki kez yüksek; toplam yaklaşık 3,2 ms |
| GPIO20 | Pull-down + iki kez yüksek; toplam yaklaşık 2 ms |
| GPIO0, 21, 35–48 | Tabloda yok |

- D4 aktif yüksek ve GPIO4 glitch'i düşük: LED bu yüzden yanmaz.
- ADC pinleri (GPIO1–20): EN 0,75 x VDD'ye çıktıktan sonraki ilk 5 ms boyunca gerilim ≤ 1,4 V veya ≥ 2,0 V olmalı; aksi hâlde açılış etkilenebilir (HDG-S "ADC"). Kullanım kılavuzuna yazılmalı.

## 12. Montaj

| Kural | Kaynak |
|---|---|
| Tek reflow; tepe 235–250 °C, 217 °C üstü 60–90 s, SAC | MOD §12.3 s.47 |
| MSL 3; açıldıktan sonra 168 saat | MOD §12.1 s.47 |
| Ultrasonik temizlik / kaynak YOK (kristal hasarı) | MOD §12.4 s.48 |
| ESD: HBM ±2000 V, CDM ±500 V | MOD §12.2 s.47 |

## 13. Açılamayan / doğrulanamayan

- İstenen beş belgenin tümü açıldı. Çip datasheet'i, TRM ve Kconfig sayfası ek olarak kullanıldı.
- ESP-IDF kaynak Kconfig dosyası 404 verdi; varsayılan brownout seviyesi doğrulanamadı.
- Espressif'in land pattern DXF kaynağı açılmadı; via çapı bilinmiyor.
- N16 modülünde fabrikada VDD_SPI eFuse yakılıp yakılmadığı MOD'da yazmıyor; GPIO45 kuralı varsayılan eFuse kabulüne dayanır.
- C2/C3'ün DC gerilim altındaki etkin kapasitesi bu çalışmada incelenmedi.
- RF, besleme çökmesi ve EN dalga şekli fiziksel ölçüm gerektirir.
