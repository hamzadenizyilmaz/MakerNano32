> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# 03 – Güç bütünlüğü ve termal (MakerNano32 rev0.5)

Durum: **HESAP, ÖLÇÜM DEĞİL.** "DS" datasheet'ten okundu; "[V]" doğrulanmamış varsayımdır. Hesap: `guc_hesap.py` (KiCad'in python.exe'si ile, `-I` parametresiyle çalışır).

## 0. Sonuç

| Karar | Öneri | Gerekçe |
|---|---|---|
| LDO / buck | **Buck** | AP7361C 5 V harici girişte 500 mA'de 0,85 W, 40 °C'de Tj ≈ 134 °C (θJA 110). Buck'ta kayıp 0,07–0,08 W |
| Ters akım engeli | **DFLS240L-7 kalsın.** LM66100 (CE=VOUT) bu ortak 5V rayı için **çürütüldü** | LM66100 küçük ters akımı engellemez (Bölüm 3) |
| Buck seçimi | **1. AP63203WU-7**, 2. TLV62569DBVR | VIN mutlak sınırı 35 V'a karşı 6 V; ±%1 sabit çıkış; hiccup; yayılı spektrum |
| AP63203'ün bedeli | VIN en az 3,8 V; UVLO yükselen eşik en çok 3,70 V | VBUS 4,4 V'ta ≤ 750 mA uygun; VBUS 4,0 V'ta DS dışı |
| TLV62569 seçilirse | SYS_5V'ta RC sönümleyici ve "5V pinine enerjili kablo takma" uyarısı gerekir | Sönümleyici riski azaltır, sıfırlamaz (Bölüm 7) |

## 1. TLV62569DBV (SLVSDG1C)

| Konu | Değer | Yer |
|---|---|---|
| **Bacaklar SOT-23-5** | **1 EN, 2 GND, 3 SW, 4 VIN, 5 FB** | s.3 |
| VIN / IOUT | 2,5–5,5 V / 0–2 A | s.4, 6.3 |
| Mutlak azami | VIN, EN −0,3…**6 V**; SW DC VIN+0,3 V, <10 ns −3…9 V; FB 5,5 V; TJ 150 °C | s.3, 6.1 |
| VFB | 0,588 / 0,600 / 0,612 V (TJ = 25 °C) | s.4, 6.5 |
| EN | VIH: tip 0,95, maks 1,2 V; VIL: min 0,4, tip 0,85 V. Boşta bırakılmaz; VIN'e bağla | s.3–4 |
| UVLO | VIN düşerken tip 2,3, maks 2,45 V; histerezis 100 mV | s.4 |
| RDS(on) | üst 100, alt 60 mΩ, **yalnız tipik** | s.5 |
| Akım sınırı | DBV: üst anahtar 3 A, **yalnız tipik** | s.5 |
| Frekans | 1,5 MHz tip. 3,3 V çıkışta VIN ≈ 3,6 V iken ≈ 0,4–0,5 MHz (grafik) | s.5; Şekil 13, s.11 |
| Yumuşak kalkış | DBV 800 µs | s.4 |
| Kısa devre | Tepe akım sınırı + uyarlamalı kapalı süre. **Hiccup tarif edilmiyor.** Termal kapanma 150/130 °C | s.4, 7 |
| %100 görev | Üst FET sürekli açık; VIN(min) = VOUT + IOUT·(RDS + RL) | 7.3.2, s.6 |
| θJA / θJB (DBV) | 188,2 / 41,2 °C/W | s.4, 6.4 |
| L ve COUT (VOUT ≥ 1,8 V) | 2,2 µH: 10 µF standart, 22 ve 2×22 µF kanıtlı; **100 µF sütunu boş**. Tasarım aralığı 10–47 µF. Etkin C +%20/−%50, etkin L +%20/−%30 | Tablo 4, s.9; s.10 |
| CIN | 4,7 µF çoğu uygulamaya yeter | 8.2.2.5, s.10 |
| Bölücü / Cff | R2 ≤ 200 kΩ; Cff **isteğe bağlı**, R2 = 100 kΩ için 6,8 pF | 8.2.2.2, s.9 |
| Hafif yük (PSM) | Çıkış nominalin biraz üstüne çıkar. 3,3 V'ta ≈ +%1–2; 1,8 V/0,1 A'da ≈ 0,1 Vpp (grafik okuması) | 7.3.1; Şekil 10 ve 15 |
| Yerleşim | CIN, COUT, L IC'ye bitişik; FB izi SW'den uzak ve ayrı katmandan COUT'a | 10.1, Şekil 20, s.13 |

## 2. LM66100DCK (SLVSEZ8A)

| Konu | Değer | Yer |
|---|---|---|
| **Bacaklar SC-70-6** | **1 VIN, 2 GND, 3 CE (aktif düşük), 4 N/C, 5 ST, 6 VOUT** | s.3 |
| VIN | 1,5–5,5 V; mutlak −6…6 V (VOUT, CE, ST −0,3…6 V) | s.4 |
| Akım | Sürekli 1,5 A; darbe 2,5 A (120 ms, %2); gövde diyodu darbe 2,5 A (**0,1 ms**, %0,2) | s.4 |
| RON @5 V | 79 tip / 95 (25 °C) / 110 (85 °C) / 120 mΩ (125 °C) maks | s.5 |
| Ters engel bağlantısı | **Bölüm 8.3.2, Şekil 13**: CE → VOUT. TI: "the channel will switch off to stop the reverse current IRCB within tOFF" | s.9 |
| VOFF (kapanma, VCE−VIN) | min 0, tip 35, maks 80 mV | s.5 |
| VON (açılma) | −250 / −150 / −80 mV | s.5 |
| **IRCB** | **tip 0,5 A, maks 1 A** | s.5 |
| tOFF / tON @5 V | 2 µs / 27 µs tip | s.5 |
| Yalnız VOUT enerjili | OUT→IN kaçağı ≤ 5,5 V farkta: 0,5 µA (25 °C), 2,7 µA (85 °C), 8 µA (105 °C) maks. Ancak FET **kapalıysa** | s.5 |
| ST / N/C | Kullanılmıyorsa ST → GND; N/C → GND veya boş | s.3 |
| Kapasite | CIN 1 µF çoğu durumda yeter; COUT için asgari değer verilmiyor | Bölüm 10, s.13 |
| Kalkış akımı | Yumuşak kalkış veya akım sınırı **yok**; gövde diyodu hemen iletir | Tablo 1, s.10 (çıkarım) |
| θJA | 192 °C/W | s.4 |

## 3. LM66100 neden uygun değil

DS değerlerinden çıkarımdır; prototipte denenmedi. TI E2E'de aynı soruyu soran başlıklar var, sayfalar 403 verdiği için okunamadı.

1. **Küçük ters akım engellenmez.** FET açıkken kapanması için VOUT'un VIN'i 35 mV (tip) aşması gerekir: 35 mV / 79 mΩ ≈ **0,44 A**; en kötü ≈ 1 A. Harici 5 V, USB hosttan yalnız ~0,13–0,19 V yüksekse hosta sürekli 0,5 A akabilir.
2. **USB çekilince VBUS canlı kalabilir.** USB beslerken harici 5 V da bağlıysa FET açıktır. Kablo çekilince geriye yalnız R9 (5,1 kΩ, ≈ 1 mA) kalır; FET'te ≈ 0,08 mV düşer, eşik aşılmaz. Boş USB-C soketinde ≈ 5 V kalır. Type-C R2.0 s.170, Unattached.SNK durumunda VBUS sürülmemesini ister.
3. **Takma akımı.** Benzetimde tepe 6–11 A (Bölüm 7), gövde diyodunun 2,5 A darbe sınırının üstünde. DFLS240L IFSM 50 A (8,3 ms, s.2).

TPS2116 (s.6) ve LM66200 (s.6) aynı sorunu taşır: IRCB tip 1,4, maks 4 A.

**DFLS240L'nin zayıf yanı:** kaçak. 5 V / 85 °C'de grafikten ≈ 180 µA tip; R9 = 5,1 kΩ ile VBUS ≈ 0,92 V olur (vSafe0V sınırı 0,8 V, rev0.4 belgesinden). **R9 = 2,2 kΩ** ile ≈ 0,40 V; bedeli USB'den 2,3 mA. DS maksimumu yalnız 20 V'ta verilir (5 mA, 85 °C); garanti değildir.

## 4. Regülatör karşılaştırması

| | AP7361C-33E (SOT-223) | TLV62569DBV | **AP63203WU-7 (TSOT26)** |
|---|---|---|---|
| Bacaklar | rev0.4'teki gibi (değişmedi) | 1 EN, 2 GND, 3 SW, 4 VIN, 5 FB | **1 FB, 2 EN, 3 VIN, 4 GND, 5 SW, 6 BST** (s.2) |
| VIN / mutlak | 2,2–6,0 / 6,5 V (s.4) | 2,5–5,5 / 6 V | **3,8–32 / 35 V** (s.4) |
| 3V3 doğruluğu | ±%1 (25 °C) + yük ±%1 (s.5) | VFB ±%2 + direnç | 3,27–3,33 V, CCM (s.5) |
| Düşüm / RDS | 340 mV tip @1 A (s.5) | 100/60 mΩ tip | 125/68 mΩ tip (s.5) |
| Kısa devre | foldback 400 mA tip (s.5) | tepe sınırı, hiccup yok | tepe 2,5–3,1 A; 2 ms sonra hiccup, 16 ms bekleme (s.5, 11) |
| EMI | anahtarlama yok | 1,5 MHz | 1,1 MHz, ±%6 FSS (s.5) |
| Yumuşak kalkış | 150 µs tip | 800 µs | 4 ms (s.5) |
| θJA | 110 | 188,2 | 89 °C/W (s.4) |
| Dış parça | CIN, COUT | L 2,2 µH, CIN, COUT, R1, R2, (Cff) | L 3,9 µH, CIN 10 µF, COUT 2×22 µF, CBST 100 nF (Tablo 2, s.13) |
| EKOM kaydı (28.12.2026) | T35453 | T30462, 7–10 iş günü | T29139, "InStock", 1–3 iş günü; adet görünmüyor. Özdisan'da ürün sayfası var (736699), stoku bakılmadı |

AP63203: FB doğrudan 3V3'e, EN doğrudan VIN'e, CBST SW–BST arasına.

## 5. Sayısal sonuçlar

Koşullar: PTC 0,200 Ω (DS maks, KMC s.5), VBUS/SYS bakırı 20 mΩ [V], 3V3 bakırı 20 mΩ [V], DCR 80 mΩ [V], RDS × 1,5 [V], buck anahtarlama kaybı TLV Şekil 9'daki ~%95 verime uydurma ve AP63203'e de aynen uygulandı [V], DFLS VF 0,45 V @1 A (DS maks) altında 60 mV/dekad [V]. Gerilimler en düşük, IVBUS en yüksek ayar noktasında. VBUS kart soketindeki gerilimdir. Tj = 40 °C + P·θJA(DS); gerçek kart θJA'sı bilinmiyor. "!" 3V3 < 3,0 V, "*" VBUS > 500 mA, "†" AP63203 VIN < 3,8 V.

| VBUS | I3V3 | TLV62569 + LM66100 | TLV62569 + DFLS240L | **AP63203 + DFLS240L** | AP7361C + DFLS240L |
|---|---|---|---|---|---|
| | mA | SYS / 3V3 pad / IVBUS / Tj | SYS / 3V3 pad / IVBUS / Tj | SYS / 3V3 pad / IVBUS / Tj | SYS / 3V3 pad / IVBUS / Tj |
| 5,00 | 355 | 4,92 / 3,19 / 0,26 / 49 °C | 4,53 / 3,19 / 0,28 / 49 °C | 4,52 / 3,26 / 0,28 / 45 °C | 4,50 / 3,23 / 0,36 / 90 °C |
| 5,00 | 500 | 4,88 / 3,19 / 0,37 / 53 °C | 4,49 / 3,19 / 0,40 / 53 °C | 4,49 / 3,26 / 0,39 / 47 °C | 4,46 / 3,22 / 0,50 / 107 °C |
| 5,00 | 750 | 4,82 / 3,18 / 0,57* / 62 °C | 4,44 / 3,18 / 0,62* / 62 °C | 4,43 / 3,25 / 0,61* / 52 °C | 4,39 / 3,22 / 0,75* / 136 °C |
| 5,00 | 1000 | 4,75 / 3,18 / 0,78* / 75 °C | 4,38 / 3,18 / 0,85* / 75 °C | 4,38 / 3,25 / 0,83* / 60 °C | 4,33 / 3,21 / 1,00* / 161 °C |
| 4,75 | 355 | 4,66 / 3,19 / 0,28 / 49 °C | 4,27 / 3,19 / 0,30 / 49 °C | 4,27 / 3,26 / 0,29 / 45 °C | 4,25 / 3,23 / 0,36 / 80 °C |
| 4,75 | 500 | 4,63 / 3,19 / 0,39 / 53 °C | 4,24 / 3,19 / 0,43 / 53 °C | 4,23 / 3,26 / 0,42 / 47 °C | 4,21 / 3,22 / 0,50 / 94 °C |
| 4,75 | 750 | 4,56 / 3,18 / 0,60* / 62 °C | 4,18 / 3,18 / 0,66* / 63 °C | 4,17 / 3,25 / 0,64* / 52 °C | 4,14 / 3,22 / 0,75* / 115 °C |
| 4,75 | 1000 | 4,49 / 3,18 / 0,83* / 75 °C | 4,12 / 3,18 / 0,91* / 76 °C | 4,11 / 3,25 / 0,89* / 60 °C | 4,08 / 3,21 / 1,00* / 133 °C |
| 4,40 | 355 | 4,31 / 3,19 / 0,30 / 49 °C | 3,91 / 3,19 / 0,33 / 49 °C | 3,91 / 3,26 / 0,32 / 45 °C | 3,90 / 3,23 / 0,36 / 66 °C |
| 4,40 | 500 | 4,27 / 3,19 / 0,43 / 53 °C | 3,88 / 3,19 / 0,47 / 53 °C | 3,87 / 3,26 / 0,46 / 47 °C | 3,86 / 3,22 / 0,50 / 74 °C |
| 4,40 | 750 | 4,19 / 3,18 / 0,66* / 63 °C | 3,81 / 3,18 / 0,72* / 63 °C | 3,81 / 3,25 / 0,71* / 53 °C | 3,79 / 3,22 / 0,75* / 86 °C |
| 4,40 | 1000 | 4,11 / 3,18 / 0,91* / 76 °C | 3,75 / 3,18 / 1,00* / 77 °C | 3,74 / 3,25 / 0,98* / 61 °C† | 3,73 / 3,20 / 1,00* / 96 °C |
| 4,00 | 355 | 3,90 / 3,19 / 0,33 / 49 °C | 3,50 / 3,19 / 0,36 / 49 °C | 3,50 / 3,26 / 0,36 / 45 °C† | 3,50 / 3,23 / 0,36 / 50 °C |
| 4,00 | 500 | 3,85 / 3,19 / 0,47 / 53 °C | 3,46 / 3,19 / 0,50 / 54 °C | 3,46 / 3,26 / 0,51* / 47 °C† | 3,46 / 3,19 / 0,50 / 54 °C |
| 4,00 | 750 | 3,77 / 3,18 / 0,73* / 63 °C | 3,39 / 3,18 / 0,76* / 64 °C | 3,39 / 3,18 / 0,75* / 49 °C† | 3,39 / 2,99! / 0,75* / 72 °C |
| 4,00 | 1000 | 3,68 / 3,18 / 1,00* / 77 °C | 3,33 / 3,08 / 1,00* / 68 °C | 3,33 / 3,04 / 1,00* / 57 °C† | 3,33 / 2,80! / 1,00* / 96 °C |

**500 mA VBUS bütçesinde azami 3V3 akımı** (5V pininde yük yokken; modülün 355 mA'i dahil):

| VBUS | TLV62569 + LM66100 | TLV62569 + DFLS240L | **AP63203 + DFLS240L** | AP7361C + DFLS240L |
|---|---|---|---|---|
| 5,00 V | 663 mA | 612 mA | 627 mA | 499 mA |
| 4,75 V | 629 mA | 579 mA | 593 mA | 499 mA |
| 4,40 V | 582 mA | 531 mA | 544 mA | 499 mA |
| 4,00 V | 527 mA | 499 mA | 499 mA† | 499 mA |

**Harici 5 V girişte regülatör Tj'si, 40 °C ortam** (125 °C üstü kullanılamaz; 150 °C üstü değerler termal kapanma demektir):

| SYS_5V | I3V3 | AP7361C | TLV62569 | AP63203 |
|---|---|---|---|---|
| 5,00 | 355 mA | 0,60 W / 106 °C | 0,05 W / 49 °C | 0,05 W / 45 °C |
| 5,00 | 500 mA | 0,85 W / 134 °C | 0,07 W / 53 °C | 0,08 W / 47 °C |
| 5,00 | 750 mA | 1,28 W / 180 °C | 0,12 W / 62 °C | 0,13 W / 52 °C |
| 5,00 | 1000 mA | 1,70 W / 227 °C | 0,18 W / 74 °C | 0,21 W / 59 °C |
| 5,25 | 355 mA | 0,69 W / 116 °C | 0,05 W / 49 °C | 0,05 W / 44 °C |
| 5,25 | 500 mA | 0,98 W / 147 °C | 0,07 W / 53 °C | 0,07 W / 47 °C |
| 5,25 | 750 mA | 1,46 W / 201 °C | 0,12 W / 62 °C | 0,13 W / 52 °C |
| 5,25 | 1000 mA | 1,95 W / 255 °C | 0,18 W / 74 °C | 0,21 W / 59 °C |
| 5,50 | 355 mA | 0,78 W / 126 °C | 0,05 W / 49 °C | 0,05 W / 44 °C |
| 5,50 | 500 mA | 1,10 W / 161 °C | 0,07 W / 53 °C | 0,07 W / 47 °C |
| 5,50 | 750 mA | 1,65 W / 222 °C | 0,11 W / 62 °C | 0,13 W / 52 °C |
| 5,50 | 1000 mA | 2,20 W / 282 °C | 0,18 W / 74 °C | 0,21 W / 58 °C |

- Modül gereksinimi: 3,0–3,6 V ve en az 0,5 A (WROOM DS v1.8 Tablo 6-2, s.27); tepe TX 355 mA (Tablo 6-4, s.28).
- PTC tutma akımı 40/60/85 °C'de 0,92 / 0,80 / 0,52 A (KMC s.10). 1 A 3V3 yükü USB'den sürekli karşılanamaz.

### TLV62569 bölücüsü (%1 dirençler)

| R1 / R2 | Nom. | Min | Maks | Maks + PSM %2 |
|---|---|---|---|---|
| **100 k / 22,1 k** | 3,315 | 3,196 | 3,437 | 3,506 |
| 100 k / 22 k | 3,327 | 3,208 | 3,450 | 3,519 |
| 453 k / 100 k | 3,318 | 3,199 | 3,440 | 3,509 |
| 100 k / 22,6 k | 3,255 | 3,138 | 3,375 | 3,442 |

Hepsi 3,0–3,6 V içinde. VFB sınırı yalnız TJ = 25 °C içindir. Cff: DNP pad; TI'nin 6,8 pF/100 kΩ önerisi 22,1 kΩ'a empedans oranıyla taşınırsa ≈ 33 pF. Bu ölçekleme çıkarımdır; yük basamağıyla doğrulanmalı.

### Bobin, dalgalanma, geçici rejim

| | TLV62569, 2,2 µH | AP63203, 3,9 µH |
|---|---|---|
| ΔIL (VIN 5 / 5,5 V, L −%30) | 0,49 / 0,57 A | 0,37 / 0,44 A |
| Tepe @1 A, 5,5 V | 1,29 A | 1,22 A |
| Isat önerisi | en az 1,7 A; arıza akımı için **≥ 3 A** | en az 1,6 A; arıza için **≥ 3,1 A** |
| DCR / Irms | ≤ 80 mΩ / ≥ 1,5 A, ekranlı | aynı; DS sınırı < 100 mΩ (s.13) |

- CCM dalgalanması (yalnız kapasitif, 16 µF etkin [V]): 2–3 mV. PSM'de baskın olan hafif yük dalgalanmasıdır; TLV Şekil 15'ten kabaca 50–100 mVpp beklenir.
- **350 mA RF basamağı, 22 + 10 µF nominal:** etkin 12,8–19,2 µF (%40–60, [V]; üretici DC öngerilim eğrisi okunmadı), döngü gecikmesi 1,5 µs [V]: VIN 4,5–5 V'ta **31–50 mV**, VIN 3,6 V'ta 51–76 mV.
- **Brownout payı:** TLV en kötü 3,18 − 0,08 ≈ 3,10 V; AP63203 3,25 − 0,06 ≈ 3,19 V. Modül alt sınırı 3,0 V. ESP-IDF varsayılan eşiği ≈ 2,44 V (Kconfig), donanım varsayılanı 2,7 V (TRM s.574). İstisna: VBUS 4,0 V / 1 A.
- **VBUS kapasitesi:** USB sınırı 10 µF ∥ 44 Ω (ikincil kaynak: TI TPS2062A DS s.17; USB 2.0 metni okunmadı). Diyot arkasındaki SYS_5V kapasitesi de sayılır. TLV (sönümleyicili): 1 + 2,2 + 4,7 = 7,9 µF. AP63203: 1 + 10 = 11 µF nominal; öngerilimle etkin değerin 10 µF altında kalması beklenir, **eğri veya ölçümle doğrulanmalı**. 5V pinine bağlanan her kondansatör buna eklenir.
- Çıkış kapasitesi yumuşak kalkışla dolar: TLV 32 µF için 0,13 A (tss 0,8 ms), AP63203 44 µF için 0,04 A (4 ms).

## 6. On senaryo (öneri: PTC + DFLS240L + buck)

| # | Senaryo | Koruyan | Korunmayan / kalan risk |
|---|---|---|---|
| 1 | Yalnız USB | PTC, buck akım sınırı | 5V pini ≈ 4,4–4,5 V'tur, 5,0 V değil. 5V ve 3V3 yükleri ortak 500 mA'den gider |
| 2 | Yalnız harici 5 V | DFLS240L USB'yi ayırır, R9 kaçağı boşaltır | Harici girişte **sigorta ve ters kutup koruması yok**; 85 °C'de kaçak |
| 3 | İkisi birden | Yüksek olan besler; Schottky hosta akımı keser | Harici kaynak düşükse USB ona akım verir. LM66100'de hosta 0,5–1 A geçebilirdi |
| 4 | USB sökülür | Harici varsa kesintisiz; VBUS R9 ile boşalır | LM66100'de VBUS canlı kalabilirdi |
| 5 | Harici sökülür | USB Schottky üzerinden devralır | USB'den kaynak düşükken geçişte SYS_5V diyot düşümü kadar iner; reset olasılığı ölçülmeli |
| 6 | Kart enerjisiz, GPIO sürülüyor | Yok | ESP32 koruma diyotlarından 3V3 beslenir. **Desteklenmez**; gerekirse seri direnç |
| 7 | 3V3 dışarıdan sürülüyor | Schottky USB'yi korur | Buck üst FET gövde diyodu SYS_5V'u besler (çıkarım); 5V pinine gerilim çıkar. 3,6 V üstü modülü bozar. **Desteklenmez** |
| 8 | VBUS kısa devre | Host sınırı; Schottky harici 5 V'u ayırır | Kısa devre PTC'den önceyse PTC işe yaramaz |
| 9 | 3V3 kısa devre | AP63203 hiccup; TLV'de tepe sınırı + termal döngü | Giriş akımı düşük kaldığından **PTC atmayabilir**. SYS_5V kısa devresinde harici kaynağı sınırlayan bir şey yok |
| 10 | Kablo düşümü | Buck payı; UVLO | AP63203 SYS < 3,8 V'ta DS dışı. TLV ≈ 3,4 V'a kadar 500 mA'de ayarı korur |

## 7. Sıcak takma çınlaması (benzetim)

İdeal sert kaynak, L 0,3–1 µH, kablo 0,05–0,1 Ω, etkin C 3,3 µF: hepsi [V] ve kötümser.

| Durum | SYS_5V tepe |
|---|---|
| USB 5,0 V, PTC 0,20 Ω | 5,5–6,9 V |
| USB 5,0 V, PTC 0,07 Ω | 6,6–7,7 V |
| Aynısı + RC sönümleyici (2,2 µF + 4,7 µF/0,5 Ω; VBUS'ta 1 µF) | 5,4–6,3 V |
| USB 5,5 V, 1 µH, PTC 0,07 Ω, sönümleyicili | 7,0 V |
| **5V pinine doğrudan enerjili kablo**, yalnız MLCC | **8,9–9,3 V** |
| Aynısı + harici 47 µF / 0,5 Ω elektrolitik | 5,4–6,0 V |

6 V sınırlı TLV62569 ve LM66100, 6,5 V sınırlı AP7361C (rev0.4) risk altındadır. RClamp0504S/USBLC6 sınıfı ESD dizilerinin kırılma gerilimi en az 6 V'tur; 6 V'u koruyamaz. AP63203 (35 V) ve DFLS240L (40 V) bu tepeleri taşır. SYS_5V kondansatörleri **≥ 16 V, tercihen 25 V** olmalı.

## 8. Önerilen değerler ve yerleşim

| Ref | AP63203 (1. tercih) | TLV62569 (2. tercih) |
|---|---|---|
| VBUS | 1 µF 25 V, R9 = 2,2 kΩ | aynı |
| Seri yol | KMC3S110RY → DFLS240L-7 | aynı |
| CIN | 10 µF 25 V + 100 nF | 2,2 µF + (4,7 µF + 0,47 Ω seri) + 100 nF |
| L | 3,9 µH, Isat ≥ 3,1 A | 2,2 µH, Isat ≥ 3 A |
| COUT | 2 × 22 µF | 22 + 10 µF |
| Diğer | CBST 100 nF | 100 k / 22,1 k %1; Cff DNP |

- Buck'ı USB ucuna, antenden en uzağa koy. SW bakırını tek yüzde ve en küçük alanda tut; hemen altında kesintisiz L2 GND olsun. Ekranlı bobin kullan.
- CIN'i VIN–GND bacaklarına bitiştir. FB'yi COUT'tan al, SW'den ve bobinden uzak geçir.
- IC GND'sinde ve CIN/COUT GND'sinde en az 2–3 via. Schottky katoduna bakır alan ver: min pad θJA 180 °C/W, 25 mm pad'de 60 °C/W (s.2).
- 3V3'ü önce COUT'a, sonra modül pad 2'deki yerel 10 µF + 100 nF'a götür. Modüldeki kapasite toplam COUT'a dahildir; TLV'de 47 µF nominali aşma.

## 9. Ölçülmeden kapanmayacaklar

1. Sıcak takmada SYS_5V tepe gerilimi (USB ve 5V pini).
2. 350 mA TX basamağında 3V3 çöküşü; VBUS 4,4 V ve sıcak PTC ile.
3. Buck açıkken Wi-Fi alıcı duyarlılığı ve yakın alan EMI.
4. Regülatör ve diyot sıcaklığı; gerçek θJA.
5. USB kalkış akımı; etkin VBUS kapasitesi.
6. MLCC DC öngerilim eğrileri ve seçilen bobinin Isat/DCR belgesi (bu çalışmada okunmadı).
7. 85 °C'de Schottky kaçağıyla VBUS kalıntısı.

## Kaynaklar

PDF'ler `scratchpad\ds\power` içinde: TI SLVSDG1C, SLVSEZ8A, SLVAE57B, LM66200 (SLVSG04), TPS2116 (SLVSFG1A), TPS2062A; Diodes DS41326 Rev.3-2, DS37274 Rev.5-2, DS30516 Rev.11-2; Thinking KMC 2016.06; Espressif WROOM-1 v1.8, ESP32-S3 TRM v1.8, ESP-IDF `Kconfig.power`; USB Type-C R2.0.
