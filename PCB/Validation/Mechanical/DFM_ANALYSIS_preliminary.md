> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# 10 - Üretim ve DFM raporu (MakerNano32 rev0.5)

Referans kural seti JLCPCB. Erişim tarihi 2026-12-28. Hesaplar nominal ölçüyledir; ölçüler mm.
İşaretler: **[K]** kaynakta yazıyor, **[H]** bu raporda hesaplandı, **[M]** mühendislik yargısı, kaynağı yok.

## 1. Sonuç

| Konu | Sonuç |
|---|---|
| W = 25.40 | **KALDI.** Header ve castellated pad bakırları 0.03 üst üste biniyor; delik-delik 0.47 |
| W = 26.00 | **GEÇTİ.** Delik-delik 0.77, bakır aralığı 0.27, maske köprüsü 0.17 |
| W = 27.94 / 28.54 | GEÇTİ, bol pay; ama kart gereksiz geniş |
| Uç payı 1.27 (L=45.72) | **KALDI** (pad kenarı-köşe 0.72; delik kenarı 0.97) |
| Uç payı 1.41 (L=46.00) | **KALDI** (JLCPCB çizimine göre ölçü bakırdan: 0.86 < 1.0). Yalnız delik kenarından okunursa 1.11 ile geçer |
| Uç payı 2.41 (L=48.00) | GEÇTİ (pad 1.86, delik 2.11) |
| Kurala uyan en kısa boy | uç payı 1.55 -> **L = 46.28**; küçük payla öneri 1.66 -> **L = 46.50** (pad 1.11, delik 1.36) |
| Kalınlık | 1.0 uygun; 4 katman için yayımlanmış stackup var |
| Mat siyah | Yetenek ve sipariş sayfasında yalnız "Black"; "matte black" sadece JLCPCB blogunda. Sipariş ekranında doğrulanmalı |

## 2. Castellated kuralları

JLCPCB sayfaları birbiriyle çelişiyor. Sıkı değer (0.6 / 0.6) esas alınmalı.

| Kural | Değer | Kısa alıntı | Kaynak |
|---|---|---|---|
| Min. delik çapı | 0.5 | "Hole diameter (Φ): ≥ 0.5 mm" | [capabilities] |
| | 0.6 | "hole size and space need to be 0.6 mm at least" | [help] |
| | 0.6 | "≥ 0.6 mm" | [blog-cast] |
| Delik kenarı-delik kenarı | 0.5 | "Hole to hole (D): ≥ 0.5 mm" | [capabilities] |
| | 0.6 | yukarıdaki yardım cümlesi; blog tablosunda da ≥ 0.6 | [help], [blog-cast] |
| | 0.55 | "≥ 0.55 mm hole-to-hole spacing" | [blog-outline] |
| Köşe/kenar mesafesi | 1.0 | "Hole to board edge (L): ≥ 1 mm" | [capabilities] |
| Aynı kural, blog çizimi | 1.0, **pad bakırından** | "board edge to copper ≥ 1mm" (A ölçüsü, köşe kenarı-pad kenarı) | [blog-cast] görseli |
| Annular ring | 0.25 öneri, 0.18 mutlak min. | "0.25 mm recommended; 0.18 mm absolute minimum" | [blog-cast] |
| Min. kart | 10 x 10 | "Min. PCB size：10 × 10 mm" | [capabilities] |
| Min. kalınlık | 0.6 | "Min. PCB thickness: 0.6 mm" | [capabilities] |
| Yüzey | OSP olmaz | OSP: "Not supported for castellated/press-fit holes" | [quote] |
| ENIG zorunlu mu | Castellated için zorunluluk cümlesi bulunamadı. ENIG/HASL yasağı **plated edge** satırında | "HASL is not supported" | [capabilities] |
| Ek ücret | Var, tutar yazmıyor | "extra cost will be charged" | [help] |
| Ayırma | V-cut castellated kenardan geçmez | "V-cut line should not pass through a castellated edge" | [blog-cast] |
| Stamp hole-castellated pad | ≥ 1.0 | "must be ≥ 1.0 mm" | [blog-cast] |
| Dört kenar castellated | Özel panel gerekebilir | "custom routed panel design may be required" | [blog-cast] |

Bizim kartta yalnız iki uzun kenar castellated; dört kenar uyarısı geçerli değil.

Doğrulanamayan kural: bir arama özeti, "castellated delik-köşe > 2 mm" kuralını test.jlcpcb.com sayfasına bağladı. Sayfa açılamadı, ana sitede bulunmadı. Hesaba katılmadı. Doğruysa delik kenarından ölçüyle L ≥ 47.78 gerekir; 48.0 geçer, 46.x kalır. Sipariş öncesi destekten sorulmalı.

## 3. Genel kurallar

Kaynak aksi yazmıyorsa [capabilities].

| Kural | Değer | Kısa alıntı |
|---|---|---|
| İz/aralık, çok katman 1 oz | 0.09 / 0.09 | "Multilayer: 0.09 / 0.09 mm" |
| Min. via | 0.15 / 0.25 | "0.15 mm hole size / 0.25 mm via diameter" |
| Ücretsiz via | delik ≥ 0.3 ve çap ≥ 0.4 | "0.3mm hole/0.40mm diameter is free" [quote] |
| Ücretsiz via, çok katman | 0.2 delik, çap ≥ 0.45 | "if the via diameter≥0.45mm, the 0.2mm hole is also without an extra charge" [quote] |
| PTH annular ring, çok katman 1 oz | 0.20 öneri, 0.15 mutlak | "Recommended 0.20 mm or above; absolute minimum 0.15 mm" |
| Via delik-delik | 0.2 | "Via Hole-to-Hole Spacing" |
| Pad delik-delik | 0.45 | "Pad Hole-to-Hole Spacing" |
| Bakır-freze kenar | 0.2 | "Copper clearance from routed board edges: ≧0.2 mm" |
| Bakır-V-cut | 0.4 | "Copper clearance from V-cut board edges: ≧0.4 mm" |
| PTH çap toleransı | +0.13 / -0.08 | "Through-holes: +0.13 / -0.08 mm" |
| Delik konum toleransı | ±0.075 | "Hole Position Tolerance" |
| İç katman via deliği / PTH deliği-bakır | 0.2 / 0.3 | "Inner layer PTH pad hole to copper clearance" |
| PTH-iz | 0.35 öneri, 0.28 min. | "0.35mm is recommended, minimum 0.28mm" |
| Maske açıklığı | 1:1 | "Pad size:soldermask opening can be 1:1" |
| Maske açıklığı-komşu iz | 0.09 | "at least 0.09 mm clearance" |
| Maske köprüsü, siyah/beyaz 1 oz | pad aralığı 0.13 | "0.13 mm (black, white)" |
| Aynı, mat mürekkep | 0.13 | "black, white, or matte inks" [blog-mask] |
| Serigrafi çizgi / yükseklik | 0.15 / 1.0 | "≥0.15mm", "40 mil (1.0mm)" |
| Yüksek hassasiyetli serigrafi (opsiyon) | 0.10 / 0.8 | "optional process upgrade" [blog-silk] |
| Pad-serigrafi | 0.15 | "Minimum Distance Between Pad and Silkscreen is 0.15mm" |
| Dış ölçü toleransı | ±0.2; hassas ±0.1 | hassas için "Minimum dimension 50*50mm" ve en az 3 tooling deliği |
| Via kaplama | Tented en yaygın; delik ideal ≤ 0.4, en çok 0.5 | "ideally be 0.4 mm or less" [via] |
| Plugged via | delik ≤ 0.5; maske açıklığına ≥ 0.35 | "≥ 0.35 mm clearance from other soldermask openings" |
| Reçine dolgu | 6+ katmanda ücretsiz; bu cümle 4 katmanı kapsamıyor | "6-layer and above ... now available for free" [via] |

## 4. Geometri hesabı [H]

Header delik 1.00, pad 1.50, x = 11.43. Castellated delik 0.60, pad 1.10, x = W/2. Maske genişlemesi 0.05.

### 4.1 Enine

| W | Delik-delik | Bakır aralığı | Maske köprüsü | Header pad-kenar | Pad delik 0.45 | Cast. delik 0.5 / 0.6 | Siyah maske: pad aralığı ≥ 0.13 |
|---|---|---|---|---|---|---|---|
| 25.40 | 0.47 | -0.03 | -0.13 | 0.52 | geçti (pay 0.02) | KALDI / KALDI | KALDI |
| 26.00 | 0.77 | 0.27 | 0.17 | 0.82 | geçti | geçti / geçti | geçti |
| 27.94 | 1.74 | 1.24 | 1.14 | 1.79 | geçti | geçti / geçti | geçti |
| 28.54 | 2.04 | 1.54 | 1.44 | 2.09 | geçti | geçti / geçti | geçti |

- 25.40'ta iki pad aynı net ise bindirme kısa devre değildir, ancak maske barajı kalmaz ve lehim iki pad arasında akar.
- 26.00'da maske 1:1 bırakılırsa köprü 0.27 olur; bu öneriliyor.
- Header pad sıraları arasında bakırsız net genişlik 21.36.

### 4.2 Boyuna

| Uç payı | L | Cast. delik kenarı-köşe | Cast. pad kenarı-köşe | Header pad-kenar | Delikten ≥ 1.0 | Pad'den ≥ 1.0 |
|---|---|---|---|---|---|---|
| 1.27 | 45.72 | 0.97 | 0.72 | 0.52 | KALDI | KALDI |
| 1.41 | 46.00 | 1.11 | 0.86 | 0.66 | geçti | KALDI |
| 1.55 | 46.28 | 1.25 | 1.00 | 0.80 | geçti | geçti (pay 0) |
| 1.66 | 46.50 | 1.36 | 1.11 | 0.91 | geçti | geçti |
| 2.41 | 48.00 | 2.11 | 1.86 | 1.66 | geçti | geçti |

### 4.3 Diğer kontroller

| Kontrol | Değer | Sonuç |
|---|---|---|
| Komşu castellated delik-delik | 1.94 | geçti |
| Komşu castellated maske köprüsü | 1.34 | geçti |
| Komşu header delik-delik / maske köprüsü | 1.54 / 0.94 | geçti |
| Castellated ring 0.25 | öneri 0.25 | geçti |
| Header ring 0.25 | öneri 0.20 | geçti |
| Castellated çap 0.60 | 0.5 ve 0.6 | geçti; 0.6 için pay yok, küçültülmemeli |
| Via 0.5/0.3 | halka 0.10; çap-delik farkı 0.2 (min. 0.1, tercih 0.15) | geçti, ücretsiz |
| Via 0.45/0.2 | halka 0.125 | geçti, çok katmanda ücretsiz (sınırda; çap 0.45 altına inmemeli) |
| İz 0.15/0.15 | min. 0.09/0.09 | geçti |

Kenar freze toleransı ±0.2 iken yarım deliğin kart içindeki derinliği nominal 0.30 yerine 0.20-0.40 olabilir (kenar başına tam ±0.1 kayma varsayımı) [H/M]. ±0.1 hassas sınıf 50 x 50 altı tek kartta sunulmuyor; panel gerekir.

## 5. JLCPCB 4 katman stackup

Kaynak: [impedance]; 0.8/1.0/1.2 sekmeleri tarayıcıda açılarak okundu. Hepsinde dış bakır 0.035, iç bakır 0.0152. Prepreg Dk: 7628 = 4.4, 3313 = 4.1, 2116 = 4.16, 1080 = 3.91; çekirdek Dk 4.6; maske Dk 3.8.

| Kalınlık | Stackup | Prepreg (L1-L2 ve L3-L4) | Çekirdek | Toplam, maskesiz [H] |
|---|---|---|---|---|
| 0.8 | JLC04081H-7628 (varsayılanla aynı) | 7628, 0.2104 | 0.25 | 0.771 |
| 0.8 | JLC04081H-3313 | 3313, 0.0994 | 0.50 | 0.799 |
| **1.0** | JLC04101H-7628 (varsayılanla aynı) | 7628, 0.2104 | 0.50 | 1.021 |
| **1.0** | JLC04101H-3313 | 3313, 0.0994 | 0.70 | 0.999 |
| 1.0 | JLC04101H-1080 | 1080, 0.0764 | 0.70 | 0.953 |
| 1.0 | JLC04101H-2116C | 2116, 0.1164 | 0.665 | 0.998 |
| 1.2 | JLC04121H-7628 (varsayılanla aynı) | 7628, 0.2104 | 0.60 | 1.121 |
| 1.2 | JLC04121H-3313 | 3313, 0.0994 | 0.865 | 1.164 |
| 1.6 | JLC04161H-7628 (varsayılanla aynı) | 7628, 0.2104 | 1.065 | 1.586 |

USB 90 ohm için ince dielektrik (3313) daha dar çift verir [M]. Empedans burada hesaplanmadı; empedans toleransı ±%10 [capabilities].

## 6. Kalınlık değerlendirmesi

| | 0.8 | 1.0 | 1.2 | 1.6 |
|---|---|---|---|---|
| Eğilme rijitliği, 1.6'ya göre (t³) [H] | 0.125 | 0.244 | 0.422 | 1.00 |
| 1.0'a göre [H] | 0.51 | 1.00 | 1.73 | 4.10 |
| Yarım delik silindir alanı, π·r·t (mm²) [H] | 0.75 | 0.94 | 1.13 | 1.51 |
| Kalınlık toleransı [K] | ±0.1 | ±%10 | ±%10 | ±%10 |
| 4 katman stackup [K] | var | var | var | var |

- USB-C tutunması: sayısal kaynak bulunamadı. Delikten geçen gövde ayaklı konnektör, ince kartta tutunmayı SMT pede bağımlı bırakmaz [M]. Seçilen konnektörün datasheet'indeki kart kalınlığı/ayak boyu kontrol edilmeli.
- Castellated lehim: kaynama yüksekliği en çok kart kalınlığı kadardır; 1.0'da 1.6'ya göre alan %37.5 daha az [H]. 0.6 delik için kabul edilebilir [M].
- Header: ince kartta pin lehim tarafında daha çok çıkar, delik dolumu kolaylaşır [M]. 36 pinli kartı breadboard'a takıp çıkarmak eğilme yükü bindirir; 0.8 bu yüzden önerilmiyor.
- Maliyet: kalınlığa göre fiyat farkı sayfalarda yayımlanmamış. 0.8-1.0 için azami boyut 300 x 300 [quote].
- **Öneri: 1.0.** Mekanik test zayıf çıkarsa 1.2; 0.8 yalnız modül kullanımı için.

## 7. Panel stratejisi

1. Uzun kenarlar tamamen frezelenir; tab ve V-cut yok. Tablar yalnız kısa kenarlarda.
2. Yayımlanmış ölçüler: kart arası 1.6 veya 2; mouse-bite deliği 0.5-0.8; mouse-bite'lı tab en az 5; SMT için 5 ray, 2 tooling deliği, 1 fiducial, panel kenarından 3.85 [capabilities]. 30 mm'ye kadar kartta iki yanda en az 2 simetrik set [blog-mouse]. Azami montaj paneli 250 x 250 [blog-depanel].
3. Delik adımı çelişkili: capabilities 0.2-0.3 kenar aralığı, [blog-mouse] 0.35-0.4 (min. 0.3), [blog-cast] 1.0-1.2 merkez-merkez. 0.6 delik ve 1.0 adım (0.4 aralık) son ikisine uyuyor.
4. W = 26'da stamp hole için kullanılabilir bölge |x| ≤ 11.45 (castellated pad'e 1.0) [H].
   - USB kenarı: konnektör genişliği yaklaşık 9 varsayılırsa her yanda yaklaşık 6.9 kalır; 5'lik tab sığar. Tabı header pad'inden (x ≥ 10.68) ve deliklerden uzak tutun.
   - Anten kenarı: modül 18 genişse yanlarda yalnız 2.45 kalır; **5'lik tab modülün yanına sığmaz**. Tablar modülün altındaki kenara gelir. Ayırma sırasında modüle kuvvet binmemeli; elle kırmak yerine freze/kesici kullanılmalı [M].
5. USB taşması: karşısındaki rayda cep açılmalı. Üstten monte modülün anten taşması rayın üstünde durabilir [M]. Taşan parça için JLCPCB kuralı: tab "parts that overhang the outline" bölgesinden uzak olmalı [blog-depanel]; anten kenarındaki çözüm bu yüzden JLCPCB'ye onaylatılmalı.
6. Örnek 5 x 2 panel: 152 x 116 (W 26, L 46.5, aralık 2, ray ve orta şerit 5) [H].
7. Prototip: Economic PCBA tek kart kabul ediyor [blog-depanel]; ilk seri panelsiz verilebilir.

## 8. Maliyetle ilgili yayımlanmış noktalar

Kaynak: [charge]. Canlı teklif alınmadı; toplam fiyat verilmiyor.

- Delik yoğunluğu 150.000 delik/m² üstünde ek ücret. 26 x 46.5 kartta sınır 181 delik; 72 header/castellated sonrası **yaklaşık 109 delik** via ve diğerleri için kalır [H].
- ENIG alanı iki yüz toplamı %30'u aşarsa ek ücret. Header ve castellated halkaları yüz başına yaklaşık 47 mm², yani 26 x 46.5'te %3.9 [H]; diğer pad'ler ayrıca eklenir.
- Bir kenarı ≤ 3 cm olan "Single PCB" siparişinde, ≥ 500 adette 0.0157 USD/adet.
- 1.5-3 cm kenarlı kartta çapak alma/köşe yuvarlama 0.02 USD/adet.
- Siyah maske: yeşile göre "Two more days" [quote].

## 9. Diğer üretici notu

PCBWay yetenek sayfası mat siyahı listeliyor ("Matte black") ve castellated için çap ≥ 0.5, kenar aralığı ≥ 0.3 veriyor: https://www.pcbway.com/capabilities.html . Diğer PCBWay kuralları incelenmedi.

## 10. Açılamayan veya doğrulanamayanlar

- https://jlcpcb.com/help/article/castellated-holes : 404
- https://test.jlcpcb.com/capabilities/WWW.BAIDU.COM : zaman aşımı (2 mm köşe kuralının tek izi)
- Canlı teklif çalıştırılmadı: 1.0 mm + 4 katman + ENIG + siyah + castellated birlikte seçilebiliyor mu ve fiyatı ne, bilinmiyor.
- Empedans hesaplayıcı yalnız form olarak görüldü, hesap yapılmadı.

## Kaynaklar

- [capabilities] https://jlcpcb.com/capabilities/pcb-capabilities
- [help] https://jlcpcb.com/help/article/what-is-castellated-holes
- [blog-cast] https://jlcpcb.com/blog/castellated-pcbs-introduction-and-design-requirements
- [blog-outline] https://jlcpcb.com/blog/pcb-board-outline
- [blog-mask] https://jlcpcb.com/blog/pcb-solder-mask-expansion-guide
- [blog-silk] https://jlcpcb.com/blog/character-design-specifications
- [blog-mouse] https://jlcpcb.com/blog/mouse-bite-panelization-guide
- [blog-depanel] https://jlcpcb.com/blog/pcb-depaneling-guide
- [impedance] https://jlcpcb.com/impedance
- [via] https://jlcpcb.com/help/article/pcb-via-covering
- [quote] https://cart.jlcpcb.com/quote
- [charge] https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra
