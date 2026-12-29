> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# 06 — RF ve anten (MakerNano32 rev0.5)

Etiketler: **[ÖLÇÜM]** dosyadan okundu veya koordinattan hesaplandı · **[ALINTI]** Espressif belgesinde yazılı/çizili · **[YARGI]** mühendislik değerlendirmesi. Simülasyon ve RF ölçümü yapılmadı; dB değeri verilmiyor.

Eksen: x=0 kart ekseni, y=0 kart üst kenarı, y+ USB yönü, mm.

## Sonuç

- **B önerilir**; ilk pin y=1,41 yerine **1,57** ve modül **0,25–0,30 mm dışarı** kaydırılırsa DevKitC-1 geometrisiyle eşitlenir.
- A, C ve D de RF açısından kabul edilebilir. A en az paylı olandır; C ve D ölçülebilir biçimde daha uzaktır.
- Hiçbiri Espressif'in "kuvvetle önerilen" köşe yerleşimi değildir; DevKitC-1 de değildir. Kabul gerekçesi DevKitC-1 ile benzerliktir, RF ölçümü değildir.

## 1. Espressif kuralları

Kaynaklar: **HDG** = ESP32-S3 Hardware Design Guidelines, "PCB Layout Design" (çevrimiçi "latest"); **DS** = ESP32-S3-WROOM-1/1U Datasheet v1.8.

| Konu | Kural | Yer |
|---|---|---|
| Taşma | [ALINTI] Modül anteninin taban kartın dışında olması önerilir | HDG, "General Principles of PCB Layout for Modules" |
| Besleme noktası | [ALINTI] Kart kenarına yakın olmalı. Üstten bakışta besleme sağdadır (pin 40 tarafı) | Aynı bölüm; şekil "Placement of ESP32-S3 Modules on Base Board (antenna feed point on the right)" |
| Konum | [ALINTI] Şekilde yalnız 3 ve 4 (besleme tarafı kart köşesinde) işaretlidir. Üst kenar ortası (2) işaretsizdir; işaretsizler önerilmez | Aynı şekil |
| Anten taşamıyorsa | [ALINTI] Taban kart antenin iki yanında ve altında kesilir; modül dört yanı oyulmuş delik ortasına konmaz | Aynı bölüm |
| Açıklık alanı | [ALINTI] Anten 6 mm; besleme karşısı tarafta **min 15**, besleme tarafında kart kenarına **max 2**, modül ucundan öteye **max 1**. Alanın alt sınırı anten/modül sınırıdır | Şekil "Keepout Zone for ESP32-S3 Module's Antenna" |
| Bakır | [ALINTI] Anten yakınında taban kartta yeterli GND bakırı ve sık GND via bulunmalı | Aynı bölüm |
| Kutu | [ALINTI] Kutu içinde her yönde en az 15 mm açıklık | Aynı bölüm, son paragraf |
| Gürültü | [ALINTI] Yüksek frekanslı parçalar, USB ve UART hatları (header pinleri dahil) antenden mümkün olduğunca uzak | HDG, "RF" |
| Anten ölçüsü | [ALINTI] 18 × 6 mm; pin 1 merkezi modül ucundan 7,49 mm | DS Şekil 11-1; ayrıca Şekil 3-1 (Keepout Zone) ve Bölüm 11.2 (HDG'ye yönlendirir) |

**15 mm'nin anlamı.** Şekildeki yasak alan y = −7…0 bandıdır. y > 0'daki header pinleri bu alanda değildir, dolayısıyla şekli ihlal etmez. "Her yönde 15 mm" cümlesi kutu/son ürün içindir. rev0.4 `KALAN_KRITIK_KONULAR.md` K5'teki "Espressif 15 mm önerir" ifadesi pinler için fazla geniş yorumdur. Bu, yakın metalin etkisiz olduğu anlamına gelmez.

**"Max 2 mm" uyumsuzluğu.** Modül yanından kart kenarına A'da 3,7, B/C'de 4,0, D'de 5,27, rev0.4'te 8,15 mm vardır. DevKitC-1'de de 3,65–3,75 mm'dir [ÖLÇÜM].

## 2. Resmî kart ölçümleri

[ÖLÇÜM] DevKitC-1 v1.1 (`DXF_…20220429.dxf`): kart üst kenarı 62,865; J1/J3 pin 1 y=61,300, x=1,27 / 24,13; modül x=3,75…21,75, modül ucu 69,14.
[ÖLÇÜM] DevKitM-1 v1 (`DXF_…20210310AC.dxf`): üst kenar 62,865; pin 1 ≈ 61,29; modül x=4,978…20,378.

| | DevKitC-1 (WROOM-1) | DevKitM-1 (MINI-1, farklı anten) |
|---|---|---|
| Sıra aralığı / kart eni | 22,86 / 25,40 | 22,86 / 25,40 |
| İlk pin → kart üst kenarı | **1,565** | 1,575 |
| İlk pin → modül yan kenarı | 2,48 sol / 2,38 sağ | 3,71 / 3,75 |
| Pin merkezi → anten köşesi (kart kenarı esas) | 2,93 / 2,85 | 4,03 / 4,07 |
| Pin merkezi → anten köşesi (DS 6,0 mm esas) | 3,09 / 3,01 | hesaplanmadı |
| Pad metali → anten (kart kenarı / DS esas) | **1,95–2,03 / 2,13–2,20** | hesaplanmadı |
| İlk pad | 1,27 × 1,905 oval, matkap 1,016 | ölçülmedi |

- [ÖLÇÜM] DevKitC-1'de kart kenarı modül ucundan 6,275 mm içeridedir; 6,0 mm'lik anten sınırı kart kenarının 0,275 mm dışında kalır.
- [ÖLÇÜM] Resmî KiCad footprint'i `ESP32-S3-DevKitC.kicad_mod` sıra aralığını 22,86 ile doğrular (pad 1,2 × 2,0). `ESP32-S3-WROOM-1.kicad_mod` yasak alanı tüm bakır katmanlarında 18 × 5,95 mm'dir.
- [ÖLÇÜM, 400 dpi görüntüden ±0,05] DevKitC-1 PCB PDF'i: ön ve arka GND dolgusu üst kenara ≈0,20 mm; kenar via sırası y≈0,74, aralık 2,1–3,3 mm, modülün altında 6 via.

Karşılaştırma sınırı: DevKitC-1 62,9 mm uzunluktadır, adaylar 46–48 mm. GND düzlemi boyu farklı olduğundan yakınlık eşitliği eşit RF performansı kanıtlamaz.

## 3. Adayların hesabı

[ÖLÇÜM = verilen geometriden hesap] Anten dikdörtgeni x ±9, y −6…0. Varsayım: rev0.4 padleri (header Ø1,7; pin 1 kare 1,7; yarım delik bakırı kenardan 0,9 içeri, 1,5 yüksek). Pin 0,64 kare.

| Aday | Pin merkezi | 0,64 pin metali | Yuvarlak pad | Kare pad | Yarım delik bakırı | Pin → besleme* | DevKitC-1'e göre (pin merkezi 2,85–2,93) |
|---|---|---|---|---|---|---|---|
| A | 2,74 | 2,31 | 1,89 | 1,63 | 2,85 | 7,2 | 0,1–0,2 daha yakın |
| B | 2,81 | 2,37 | 1,96 | 1,68 | 3,17 | 7,3 | 0,05–0,1 daha yakın |
| C | 4,18 | 3,73 | 3,33 | 3,00 | 4,08 | 7,9 | ≈1,3 daha uzak |
| D | 3,96 | 3,55 | 3,11 | 2,90 | 4,42 | 8,5 | ≈1,1 daha uzak |
| rev0.4 | 7,58 | 7,13 | 6,73 | 6,40 | 8,07 | 11,8 | ≈4,7 daha uzak |
| **B, y=1,57, modül 0,275 dışarı** | **3,05** | 2,60 | 2,20 | 1,87 | 3,29 | – | eşit (DS esas 3,01–3,09) |

\* Besleme noktası x≈+4,3, HDG şeklinden oranlandı; yaklaşık. DevKitC-1 için aynı hesap 7,25 verir.

DS esasıyla A, DevKitC-1'den ≈0,3 mm daha yakındır.

### Risk [YARGI]

| Aday | Risk | Gerekçe |
|---|---|---|
| A | Orta | DevKitC-1'e çok yakın ama ondan biraz kötü; pay yok |
| B | Orta; düzeltmeyle DevKitC-1 düzeyi | Aynı sıra aralığı, küçük kaydırmayla eşit |
| C | Orta-düşük | Pinler daha uzak; 2 mm uzunluk maliyeti |
| D | Orta-düşük | Pinler daha uzak; 2,5 mm en maliyeti |
| rev0.4 | Bunların en düşüğü | Pinler en uzakta; küçültme bu payı harcar |

- Pinler takılıyken risk, yalnız padli karttan yüksektir: pin ve soket metali düşey yönde uzanır.
- Breadboard'da anten altına uzanan metal şeritler ayrı bir etkidir. Kart, anteni breadboard ucundan taşacak şekilde takılmalıdır.
- Antene en yakın header sinyalleri (rev0.4 sırası): J1.01 3V3, J2.01 5V, J2.02 GND, J2.03/04 IO43/IO44 = UART0. UART HDG'nin "uzak tut" maddesine girer. DevKitC-1'de de TX/RX sağ sıranın 2. ve 3. pinidir. Pin sırası korunur; hatlar GND ile çevrelenmeli.

## 4. Yerleşim önerileri

1. **Modül [YARGI]:** 0,25–0,30 mm dışarı kaydır (gövde ucu y≈−6,27). DS gövde toleransı ±0,2 mm'dir; kayma, antenin taban kart üstüne gelme olasılığını azaltır.
2. **İlk pad [YARGI]:** Pin 1 kare yerine yuvarlak/oval olsun; kare köşe antene 0,2–0,33 mm yaklaşır. Pin 1 serigrafiyle işaretlenir.
3. **Anten bandı:** y<0'da kart ve bakır yok.
4. **GND geri çekme [YARGI, DevKitC-1 örneğiyle]:** Tüm katmanlarda y=0,25–0,30'dan başlasın (üretici kenar kuralı daha büyükse o). Daha fazla geri çekme; Espressif burada GND bakırı ister.
5. **Via sırası [YARGI]:** y≈0,75, x=−8…+8, aralık ≤2,5 mm (en az 7 via). Modül pad 1 ve 40 (GND) yakınına birer via. Üst 2 mm'de kesintisiz L2 GND; bu bantta sinyal veya güç adası yok.
6. **Buck, 1,5 MHz [YARGI]:** Espressif sayısal mesafe vermez. Bobin ve SW düğümü y ≥ 21 (modülün altında, antene ≥ 20 mm); USB'ye doğru daha uzağı yeğlenir. Ekranlı bobin, en küçük SW bakırı, giriş kondansatörü bitişik, altında kesintisiz GND, SW yalnız üst katmanda. Modül yanına veya üst banda konmaz.
7. **USB:** Alt kenarda kalsın; en uzak konumdur.
8. **A için uyarı (RF dışı):** rev0.4 matkaplarıyla (1,05 ve 0,8) header deliği ile yarım delik arasında 0,345 mm kalır; B'de 0,645 mm. DFM ajanı doğrulamalı.

## 5. Taşıyıcı kart footprint'i (kart yarım deliklerden düz lehimli)

Anten taşıyıcıdan yalnız bir kart kalınlığı yukarıda kalır; taşıyıcı bakırı ve FR-4'ü doğrudan altına gelir.

| Öncelik | Uygulama | Sınırlar |
|---|---|---|
| 1 (öneri) | Taşıyıcı kenarı MakerNano32 üst kenarıyla aynı hizada; anten boşta | Taşıyıcı y ≥ 0 |
| 2 | Dış kenara **açık** çentik (FR-4 yok) | x −24…+24, y ≤ −7…0. 24 = 9 + 15 |
| 3 (zayıf) | FR-4 kalır, tüm katmanlarda bakırsız | x −24…+24, y −21…0 |

- Seçenek 2'nin yan ölçüsü [ALINTI] min 15 mm'den gelir; simetrik uygulanması ihtiyatlı seçimdir [YARGI].
- Seçenek 3'teki −21 (uçtan 15 mm) kutu kuralının taşıyıcıya uyarlanmasıdır [YARGI]; Espressif bunu eşdeğer çözüm olarak vermez.
- Dört yanı kapalı pencere kullanılmaz [ALINTI].
- KiCad: rule area, **bütün bakır katmanları** (`*.Cu`), x −24…+24, y −21…0; iz, via, pad, dolgu ve footprint yasak. rev0.4 footprint'i yalnız `F&B.Cu` kullanıyor; 4 katmanlı taşıyıcıda iç katmanlar açık kalır, **düzeltilmeli**. Alt sınırı şu an y=+0,30; A/B'de yarım delik padiyle çakışma denetlenmeli.
- Çentik çizgisi `Dwgs.User`'da ve "ANTEN: kart kenarı veya açık çentik" notuyla; `Edge.Cuts`'a konmaz.
- Taşıyıcıda y>0 tarafında GND dolgu ve kenar via sırası. Vida, pil, ekran, kablo ve metal kutu antenden her yönde ≥15 mm.

## 6. Anten test planı (kısa)

İletimli ölçüm yapılamaz: WROOM-1'de RF konnektörü yoktur. Yöntem göreli A/B karşılaştırmasıdır.

1. **Örnekler:** DevKitC-1 (N16 veya eşdeğeri) referans; rev0.5 pinsiz; rev0.5 pinli; rev0.5 breadboard'da; rev0.5 taşıyıcıda. Mümkünse her birinden 3 adet; rev0.4 varsa eklenir.
2. **Ortam:** Sabit AP, 20 MHz, kanal 1/6/11 ayrı; açık alan; 3 m ve 10 m; yükseklik ≥1 m; ahşap/plastik stand; aynı USB kablosu veya pil.
3. **RSSI:** Her konumda 8 yön (45°), yön başına ≥200 örnek; medyan ve %10 değeri. Sıra A-B-B-A; önce aynı kartı söküp takarak tekrarlanabilirlik bulunur.
4. **İki yön:** Kartın gördüğü AP RSSI (RX) ve AP'nin/ikinci ESP32'nin gördüğü kart RSSI (TX), aynı TX gücü ayarıyla.
5. **BLE:** 1M PHY yayın, aynı düzen, paket alma oranı.
6. **Buck etkisi:** Aynı konumda düşük ve yüksek 3V3 yükü; ayrıca harici 3V3 ile. RSSI sabitken paket kaybı artarsa gürültü şüphesi.
7. **Verim:** iperf TCP/UDP 3 m, 10 m ve bir duvar arkası.
8. **Kabul (proje önerisi, standart değil):** Mevcut T15'in ≤6 dB sınırı gevşektir; medyan fark ≤3 dB hedef, 3–6 dB inceleme, >6 dB ret. Fark tekrarlanabilirlikten küçükse "fark yok" yazılır.

Uyumluluk (CE-RED/FCC) bu testle gösterilemez.

## Dosyalar

İndirilenler: `rf`
Hesap betikleri: `rf06` (`calc.js`, `dxf.js`, `q.js`)
Kaynaklar: docs.espressif.com HDG ve DevKitC-1/M-1 kılavuzları; dl.espressif.com DXF/PCB dosyaları; github.com/espressif/kicad-libraries.
