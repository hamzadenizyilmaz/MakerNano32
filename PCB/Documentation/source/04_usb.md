> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# AGENT 04 — USB Type-C ve ESD (MakerNano32 rev0.5)

Tarih: 2026-12-28. İndirilen belgeler: `...\scratchpad\ds\usb`. Çözücü: `...\scratchpad\research\usb_z.py`.
İşaretler: **[B]** açılan belgeden okundu, **[H]** burada hesaplandı, **[Ö]** mühendislik önerisi.

## 0. Uyumsuzluklar ve değişmesi gerekenler

| # | Bulgu | Etki | Eylem |
|---|---|---|---|
| U1 | BOM'daki `USB4105-GF-A` gövde ayağı 0.95 ±0.15 mm, yani en fazla 1.10 mm. 1.0 mm kart ±%10 toleransla 0.90 mm'ye inebilir | Alttan 0.20 mm'ye kadar çıkıntı; düz lehimlenen kart oturmaz | `USB4105-GF-A-060` (0.60 ±0.15, en fazla 0.75 mm) |
| U2 | rev0.4 PCB kalınlığı 1.6 mm; U1 orada sorun değildi | rev0.5'te yeni ortaya çıkıyor | BOM, şema MPN ve alternatif listesi güncellenmeli |
| U3 | `bom/ALTERNATIFLER.csv` aynı MPN'i (GF-A) ikinci kaynak gösteriyor | Aynı sorun tekrarlanır | -060 ile değiştir |
| U4 | JLC iz genişliği toleransı ±%20; tek başına Zdiff'i yaklaşık 75–104 ohm'a taşıyabilir | Nominal 90 ohm, ±%10'u garanti etmez | Garanti isteniyorsa empedans kontrollü sipariş |

Uyumlu bulunanlar: soket footprint'i (tüm ölçülerde fark 0.00), RCLAMP0504S ve USBLC6-2SC6 pinleri, CC dirençleri (2 × 5.1k), seri dirençler (22R).

## 1. GCT USB4105

Kaynak: çizim rev B4, 18.12.2023 [B], görüntüden okundu; ürün şartnamesi rev A3 [B].

### Kontak haritası (üstten, kart kenarı altta, soldan sağa)
A1/B12 GND · A4/B9 VBUS · B8 SBU2 · A5 CC1 · B7 Dn2 · A6 Dp1 · A7 Dn1 · B6 Dp2 · A8 SBU1 · B5 CC2 · B4/A9 VBUS · B1/A12 GND. Gövde GND.
D hatları B7–A6–A7–B6 = D−, D+, D−, D+ sırasında; A6–B6 ve A7–B7 birleşimlerinden biri diğerinin üzerinden geçmek zorunda.

### Mekanik
- Port ağzı PCB kenarıyla aynı hizada: ön ayak merkezi hem gövde ağzından hem PCB kenarından 2.60 mm. Çizimde taşma yok (0 mm).
- Gövde 8.94 × 7.35 mm; PCB üstünden yükseklik 3.31 mm; port ekseni PCB üstünden 1.73 mm.
- Plastik konum pimi 0.60 mm, 1.0 mm karttan çıkmaz.
- Fiş kılıfı en fazla 6.5 mm, soket ağzına en az 1.85 mm uzak kalıyor [B]. [H] Kılıf alt kenarı 1.0 mm kartın altından 0.52 mm aşağıda (3.25 − 1.73 − 1.0). **Taşıyıcı kart modülün USB kenarından 1.85 mm'den fazla taşmamalı**, yoksa fiş kılıfı çarpar.

### Ayak uzunluğu "S" (tolerans ±0.15)
| Parça | S nominal [B] | S en fazla [H] | 1.00 mm kart | 0.90 mm kart (−%10) | Sonuç |
|---|---|---|---|---|---|
| USB4105-GF-A | 0.95 | 1.10 | +0.10 çıkabilir | +0.20 çıkabilir | Uygun değil |
| **USB4105-GF-A-060** | 0.60 | 0.75 | 0.25 içeride | 0.15 içeride | **Uygun** |
| USB4105-GF-A-120 | 1.20 | 1.35 | çıkar | çıkar | Uygun değil |

- Kart kalınlık toleransı ±%10 (≥1.0 mm) JLCPCB yetenek sayfasından [B].
- Tedarik: E-KOM **T31119**, USB4105-GF-A-060, 31 893 adet yurt dışı stok (Digi-Key kanalı), 7–10 iş günü, 58.01 TL KDV dahil, 28.12.2026 [B]. Özdisan'da doğrulanamadı.
- [Ö] Ayak çıkmasa da plakalı yuvadan alt yüze lehim kabarabilir. Taşıyıcıda dört yuvanın altına bakır/pasta koyma; mümkünse J3 altını kes. Prototipte ölçülmeli.
- [Ö] Kısa ayağın tutma kuvveti GCT belgelerinde ayrı verilmemiş; fiş çekme/yanal yük prototipte denenmeli.

### Land pattern karşılaştırması (footprint'te PCB kenarı y = 3.675)
| Ölçü | Çizim | Footprint | Fark |
|---|---|---|---|
| Ayak x aralığı | 8.64 | ±4.32 | 0.00 |
| A1–A12 / A4–A9 / B8–B5 | 6.40 / 4.80 / 3.50 | ±3.20 / ±2.40 / ±1.75 | 0.00 |
| Sinyal adımı | 0.50 | 0.50 | 0.00 |
| Pad boyu; güç / sinyal genişliği | 1.15; 0.60 / 0.30 | aynı | 0.00 |
| Ön ayak – PCB kenarı | 2.60 | 3.675 − 1.075 | 0.00 |
| Ön ayak – pad iç kenarı | 4.18 | 1.075 + 3.105 | 0.00 |
| Ön ayak – arka ayak merkezi (yan görünüş) | 4.18 | 1.075 + 3.105 | 0.00 |
| Ön ayak – konum deliği | 3.68 | 1.075 + 2.605 | 0.00 |
| Konum deliği | 2 × Ø0.65, 5.78 | aynı | 0.00 |
| Arka yuva pad / delik | 1.00×2.10 / 0.60×1.70 | aynı | 0.00 |
| Ön yuva pad / delik | 1.00×1.80 / 0.60×1.40 | aynı | 0.00 |

Tek fark biçimsel: çizim dikdörtgen pad, footprint köşesi yuvarlatılmış pad kullanıyor (oran 0.25). Footprint değiştirilmeden kullanılabilir; -060 için de aynı land pattern geçerli. Yuva halkası 0.20 mm, JLC alt sınırı da 0.20 mm: küçültme.

## 2. ESD

| | USBLC6-2SC6 [B] (ST DS4260 Rev 7) | RCLAMP0504S [B] (2008, dağıtıcı kopyası) |
|---|---|---|
| Pin 1 / 6 | I/O1 / I/O1 | I/O / I/O (ayrı kanallar) |
| Pin 3 / 4 | I/O2 / I/O2 | I/O / I/O (ayrı kanallar) |
| Pin 2 / 5 | GND / VBUS | GND / VCC |
| I/O–GND kapasite | 2.5 tip., 3.5 pF maks. (1.65 V) | 3 pF maks. kanal başına (0 V) |
| Bu bağlantıda hat başına | 3.5 pF maks. | [H] iki kanal paralel, ≤6 pF |
| Kenetleme 1 A, 8/20 µs | 12 V maks. | 15 V maks. |
| Kenetleme yüksek akım | 17 V maks. (5 A) | 25 V maks. (6 A) |
| VBR pin 5–2 | 6 V min. | 6 V min. |
| Kaçak | 150 nA maks. (5.25 V) | 3 µA maks. (5 V) |
| IEC 61000-4-2 hava / temas | 15 / 15 kV (Tablo 1) | 15 / 8 kV |

- rev0.4 bağlantısı (1+6 = D−, 3+4 = D+, 2 = GND, 5 = VBUS) PCB'den doğrulandı ve **iki parça için de doğru**. USBLC6'da 1–6 ve 3–4 içeride aynı hat; ayrı ağlara bağlanamaz.
- [Ö] Elektriksel olarak USBLC6-2SC6 daha iyi (kenetleme, kapasite, kaçak, güncel belge). RCLAMP0504S 12 Mbit/s için yeterli. 5 A ve 6 A değerleri aynı akımda ölçülmemiş.
- ST yerleşim önerisi [B]: konnektöre en yakın yer; veri, VBUS ve GND bağlantıları olabildiğince kısa; hat dalla değil pad üzerinden geçmeli. ST örneğinde 10 mm hat ≈ 6 nH, 24 A/ns'de 144 V ek gerilim. VBUS pinine 100 nF (Şekil 17).

## 3. CC dirençleri

Kaynak: USB Type-C R2.0, Ağustos 2019, Tablo 4-25 [B].
| Rd | Güç yeteneği algılama | Pin üst gerilimi |
|---|---|---|
| 5.1k ±%20 | Hayır | 2.18 V |
| 5.1k ±%10 | Evet | 2.04 V |

Yalnız varsayılan USB gücü kullanan sink için ±%20 yeterli; 1.5 A / 3 A ilanı okunacaksa ±%10 gerekir. **%1 iki ayrı 5.1k (CC1 ve CC2) her iki şartı da sağlar.** Tek ortak direnç kullanma.

## 4. Seri dirençler (Espressif) [B]

- "22/33 Ω" başlangıç değeri; toprağa kondansatör yeri ayrılmalı, başta takılmamalı; hepsi **çipe yakın**. Şekilde kondansatör direncin konnektör tarafında.
- PCB: paralel ve eşit uzunluk, 90 Ω ±%10, az via, zorunluysa her geçişte bir çift GND dönüş viası, altta kesintisiz GND, çevrede GND.
- USB 2.0 Tablo 7-9: full-speed sürücü direnci seri dirençle birlikte 28–44 Ω. ESP32-S3'ün iç sürücü direnci bulunmadığından 22 ile 33 arasında hesapla seçim yapılamadı. [Ö] 22R korunabilir; göz diyagramı/ölçümle kesinleşir.
- GPIO19 = D−, GPIO20 = D+. Espressif açılışta D+ dalgalanmasına dikkat çekiyor.
- Sıra: **J3 → D2 → (C, boş) → R → U1**.

## 5. 90 Ω çift

### JLCPCB 1.0 mm, 4 katman (1 oz dış, 0.5 oz iç) [B]
Dk: 7628 4.4, 3313 4.1, 1080 3.91, 2116 4.16, çekirdek 4.6. Maske 1.2/0.6/1.2 mil, Dk 3.8. Dış bakır 0.035, iç 0.0152 mm.

| Yığın | Prepreg L1–L2 | Çekirdek | Bitmiş kalınlık |
|---|---|---|---|
| JLC04101H-7628 ("Standard") | 0.2104 | 0.50 | 1.02 ±%10 |
| JLC04101H-3313 | 0.0994 | 0.70 | 1.00 ±%10 |
| JLC04101H-2116C ("özel") | 0.1164 | 0.665 | 1.0 ±%10 |
| JLC04101H-1080 | 0.0764 | 0.70 | 0.95 ±0.10 |

Diğerleri (3313A, 2116, 2116A, 2116B, 7628A/B/C, 1080A/B) hesaplayıcıda "özel" olarak işaretli.

### Çözücü doğrulaması [H]
| Durum | Çözücü | Referans | Fark |
|---|---|---|---|
| Mikroşerit w .40, h .2104, Dk 4.4, t=0 | 50.13 | 50.20 (Hammerstad-Jensen) | −%0.1 |
| Mikroşerit w .19, h .0994, Dk 4.1, t=0 | 51.33 | 51.65 | −%0.6 |
| Aynı iki durum, t=35 µm (w .38 / .17) | 49.47 / 50.67 | 49.42 / 50.74 | ±%0.1 |
| Kuplajlı şerit hat (2 durum), Zdiff | 98.96 / 85.18 | 99.97 / 86.09 (Cohn) | −%1.0 |

Bağımsız kontrol, JLCPCB hesaplayıcısı (eş düzlemli çift, 90 Ω, s 0.150, g 0.200 mm):
| Yığın | JLC genişliği | Bu çözücü |
|---|---|---|
| 3313 | 5.31 mil (0.135) | 5.25 mil (0.133) |
| 2116C | 6.02 mil (0.153) | 5.92 mil (0.150) |
| 7628 | 8.96 mil (0.228) | 8.42 mil (0.214) |
| 1080 | 4.19 mil (0.106) | 4.27 mil (0.108) |

7628'deki %6 genişlik farkının nedeni incelenmedi (kesit ve yan toprak modeli bilinmiyor); Zdiff karşılığı birkaç ohm.

### Sonuç: Zdiff = 90 Ω için iz genişliği (mm); parantez 99–81 Ω sınırları
| s | g | h 0.10 (Dk 4.1) | h 0.12 (Dk 4.16) | h 0.21 (Dk 4.4) |
|---|---|---|---|---|
| 0.127 | yok | 0.124 (.094–.161) | 0.143 (.108–.187) | 0.201 (.147–.272) |
| 0.127 | 0.20 | 0.121 (.092–.158) | 0.138 (.104–.182) | 0.185 (.134–.252) |
| 0.127 | 0.15 | 0.118 (.089–.155) | 0.133 (.100–.177) | 0.172 (.124–.238) |
| 0.150 | yok | 0.136 (.106–.175) | 0.159 (.123–.203) | 0.231 (.175–.304) |
| 0.150 | 0.20 | 0.133 (.104–.172) | 0.154 (.119–.198) | 0.213 (.159–.283) |
| 0.150 | 0.15 | 0.130 (.100–.168) | 0.149 (.114–.192) | 0.200 (.147–.268) |
| 0.200 | yok | 0.154 (.122–.193) | 0.181 (.144–.227) | 0.277 (.218–.353) |
| 0.200 | 0.20 | 0.150 (.119–.189) | 0.176 (.140–.221) | 0.257 (.199–.331) |
| 0.200 | 0.15 | 0.147 (.116–.185) | 0.170 (.134–.215) | 0.242 (.186–.315) |

s: iz arası, g: iz–yan GND. "yok" = mikroşerit. Tüm tarama için: `usb_z.py sweep 0.10|0.12|0.21`.

### Önerilen değerler [Ö]
| Yığın | w / s / g | Nominal [H] | w ±%20 | Birleşik köşeler |
|---|---|---|---|---|
| **JLC04101H-3313** | 0.135 / 0.150 / 0.200 | 89.6 | 101.0 / 79.6 | 77.8–102.5 |
| JLC04101H-2116C | 0.150 / 0.150 / 0.200 | 90.2 | 102.2 / 79.4 | 78.0–103.4 |
| JLC04101H-7628 | 0.220 / 0.150 / 0.200 | 89.2 | 103.6 / 75.4 | 75.0–103.8 |

Köşe: w ±%20, h ±%10, Dk ±0.2 (h ve Dk payları varsayım). Küçük kart için 3313 dar izle daha az yer kaplar; 7628 standart yığındır. Yan GND viasız bırakılırsa g değeri geçersizdir.
Model sınırları: dikdörtgen kesit, kayıpsız, düz GND; soket ve ESD padleri dahil değil.

## 6. Uzunluk farkı

- Yayılma gecikmesi 5.8 ps/mm [H].
- USB 2.0 §7.1.3: kabloda D+/D− kayması < 100 ps [B]. Karşılığı ≈17 mm [H]. Bu kablo sınırıdır; kart için ayrı bir sayı bulunmadı.
- Full-speed yükselme/düşme 4–20 ns [B], bit süresi 83.3 ns. 30 mm iz ≈174 ps: 4 ns kenarın yanında elektriksel olarak kısa. 90 Ω burada işlevsel zorunluluktan çok Espressif kuralına uyumdur.
- TI SPRAAR7J: USB 2.0 çifti için en fazla 50 mil = 1.27 mm (81/90/99 Ω ile birlikte) [B]. High-speed sınıfı kural.
- **[Ö] Hedef ≤0.5 mm, kabul sınırı 1.27 mm (≈7 ps).** Bunun için yılan iz ekleme.
- USB Type-C R2.0: A6–B6 ve A7–B7 birleştirme izleri **en fazla 3.5 mm** [B].

## 7. Açılamayan / doğrulanamayan

- semtech.com (TLS hatası): güncel RClamp0504S belgesi yok; 2008 tarihli chipsmall kopyası kullanıldı.
- gct.co ürün sayfası (403); çizim ve şartname açıldı.
- Özdisan'da USB4105-GF-A-060 (arama adresi 404).
- USB Type-C'nin R2.0'dan sonraki sürümleri açılmadı.
- ESP32-S3 iç sürücü direnci; -060 ayağın tutma kuvveti; gerçek empedans, ESD ve göz diyagramı: prototip ölçümü gerekir.

## Kaynaklar
- https://gct.co/files/drawings/usb4105.pdf , https://gct.co/files/specs/usb4105-spec.pdf
- https://www.st.com/resource/en/datasheet/usblc6-2.pdf
- https://datasheet.chipsmall.com/RCLAMP0504S-TCT_SEMTECH/623960.pdf
- https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf
- https://www.usb.org/sites/default/files/usb_20_20240604.zip
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html
- https://jlcpcb.com/impedance , https://jlcpcb.com/pcb-impedance-calculator , https://jlcpcb.com/capabilities/pcb-capabilities
- https://www.ti.com/lit/an/spraar7j/spraar7j.pdf
- https://www.e-komponent.com/usb4105-gf-a-060-gct-usb-type-c-konnektor
