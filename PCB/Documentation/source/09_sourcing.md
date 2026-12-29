> **ÖN ÇALIŞMA – kısmen geçersiz.** Bu araştırma notu karar öncesinde yazıldı. Son tasarım: U2 = TPS629210DRLR, D4 = DFLS240L-7, D1.5 = SYS_5V, D5 = TSD05DYFR. Geçerli belge: `POWER-ANALYSIS.md` ve `DATASHEET-VERIFICATION.md`.

# 09 - Komponent tedariği (MakerNano32 rev0.5)

Kontrol: 2026-12-28, 22:05-22:40 (Europe/Istanbul). Tüm stok ve fiyatlar o anda sayfada görülen değerlerdir; hiçbir şey rezerve edilmedi.

## Güncelleme (22:47): güç devresi değişti

AP63203 yerine **TPS629210DRLR** (EKOM T61645, 11291 adet, 138,34 TRY) ve **DFE252012PD-2R2M=P2** (EKOM T61641, 9311 adet, 32,54 TRY) seçildi. 100k %1: **RC0603FR-07100KL** (Özdisan 609874, 107834 adet, ±100 ppm/°C). Aşağıdaki AP63203 ve 4,7 uH bölümleri yedek bilgi olarak duruyor. Seçilen parçaların listesi: `bom_final.json`.

## Önce bilinmesi gerekenler (AP63203 dönemi)

1. **AP63203WU-7 seri üretim için tedarik edilemiyor.** EKOM T29139 "stokta var" der, fakat adet kademelerinin tamamında "Toplam 2 adettir" yazar. Özdisan 736699: stok 0, gelecek stok yok, üretici süresi 5-6 hafta. AP63203Q, AP63200 ve AP63201 de baktığımız sayfalarda stoksuz. En fazla iki prototip çıkar.
   - Stokta olan yakın seçenek AP62300WU-7 (EKOM T24038). Aynı TSOT-26 kılıf, fakat pin dizilimi farklı (TSOT-26: GND 1, SW 2, VIN 3, FB 4, EN 5, BST 6; AP63203'te FB 1, EN 2, VIN 3, GND 4, SW 5, BST 6) ve çıkış ayarlı (VFB 0,8 V), giriş alt sınırı 4,2 V (AP63203: 3,8 V): şema, footprint ve bölücü değişir. Düşük giriş geriliminde yeterliliği hesaplanmadı.
2. **İndüktörde bütün şartları sağlayan ve stokta görülen tek parça DFE322520FD-4R7M=P2.** Yedeklerin ikisi de 100 mohm DCR sınırını aşar.
3. **5.1k %1, 22R %1 ve 1k 0603** için Özdisan'da bakılan sayfalar stoksuz; EKOM'dan alınmalı.
4. **22 uF 0805 10 V** (CL21A226MPQNNNE) stoksuz; stokta olan 6,3 V sürümü.
5. **CL05A106MQ5NUNC** Özdisan'da 5 adet; yerine 10 V sürümü CL05A106MP5NUNC.

## Önerilen parçalar

| Rol | MPN | Satici | SKU | Stok | MOQ | Fiyat TRY | Saat | Not |
|---|---|---|---|---|---|---|---|---|
| VBUS Schottky | [DFLS240L-7](https://www.ozdisan.com/p/schottky-diyotlar-385/diodes-dfls240l-7-434954) | Ozdisan | 434954 | 57814 | 1 | 7.49184 | 22:22:39 | ONERILEN |
| USB-C | [USB4105-GF-A-060](https://www.e-komponent.com/usb4105-gf-a-060-gct-usb-type-c-konnektor) | EKOM | T31119 | 31893 | 1 | 58.01 | 22:05 Eu | ONERILEN (kisa ayak) | yurt disi stok, 7-10 is gunu |
| USB ESD | [USBLC6-2SC6](https://www.e-komponent.com/ipp-tvs-diode-surface-mount-usblc6-2sc6) | EKOM | T52865 | 53239 | 1 | 45.37 | 22:05 Eu | ONERILEN | yurt disi stok, 7-10 is gunu |
| tact anahtar | [B3U-1000P](https://www.ozdisan.com/p/tact-sivicler-485/omron-b3u-1000p-517704) | Ozdisan | 517704 | 4896 | 1 | 11.3951 | 22:14:27 | ONERILEN |
| LED yesil 0603 | [LTST-C190KGKT](https://www.ozdisan.com/p/sinyal-ledler-tek-renkli-361/liteon-ltst-c190kgkt-358986) | Ozdisan | 358986 | 34485 | 20 | 1.04265 | 22:16:04 | ONERILEN |
| LED kirmizi 0603 | [LTST-C190KRKT](https://www.ozdisan.com/p/sinyal-ledler-tek-renkli-361/liteon-ltst-c190krkt-456428) | Ozdisan | 456428 | 303971 | 20 | 0.90873 | 22:16:08 | ONERILEN |
| PTC | [KMC3S110RY](https://www.ozdisan.com/p/ptc-sigortalar-845/thinking-kmc3s110ry-645193) | Ozdisan | 645193 | 3370 | 5 | 4.70214 | 22:16:23 | ONERILEN (1206, tutma 1.10 A, 8 V) |
| R 2.2k 0603 | [RC0603JR-072K2L](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603jr-072k2l-834877) | Ozdisan | 834877 | 122618 | 50 | 0.14626 | 22:34:59 | ONERILEN (%5) |
| R 5.1k %1 0603 | [RMCF0603FT5K10](https://www.e-komponent.com/rmcf0603ft5k10-stackpole-electronics-chip-resistor) | EKOM | T68283 | 325792 | 1 | 7.75 | 22:38 Eu | ONERILEN | yurt disi stok, 7-10 is gunu |
| R 22R 0603 | [RC0603FR-0722RL](https://www.e-komponent.com/chip-resistor-moisture-resistant-thick-film-14992) | EKOM | T14992 | 435343 | 1 | 7.44 | 22:38 Eu | ONERILEN | yurt disi stok, 7-10 is gunu |
| R 10k 0603 | [RC0603FR-0710KL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-0710kl-379294) | Ozdisan | 379294 | 873635 | 50 | 0.16364 | 22:32:41 | ONERILEN |
| R 1k 0603 | [RMCF0603FT1K00](https://www.e-komponent.com/chip-resistor-thick-film-14993) | EKOM | T14993 | 3073640 | 1 | 7.44 | 22:38 Eu | ONERILEN | yurt disi stok, 7-10 is gunu |
| C 100nF 50V X7R 0603 | [CL10B104KB8NNNC](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl10b104kb8nnnc-9739) | Ozdisan | 9739 | 224728 | 20 | 0.42575 | 22:32:59 | ONERILEN |
| C 1uF 25V 0603 | [CL10B105KA8NNNC](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl10b105ka8nnnc-439262) | Ozdisan | 439262 | 720 | 10 | 0.65166 | 22:33:08 | ONERILEN (X7R; adet dusuk, prototip icin yeterli) |
| C 10uF 25V X5R 0805 | [CL21A106KAYNNNE](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl21a106kaynnne-453566) | Ozdisan | 453566 | 462276 | 5 | 2.45825 | 22:33:25 | ONERILEN |
| C 22uF 6.3V X5R 0805 | [CL21A226MQQNNNE](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl21a226mqqnnne-399392) | Ozdisan | 399392 | 105050 | 5 | 2.30441 | 22:33:31 | ONERILEN (6.3 V) |
| C 10uF 0402 X5R | [CL05A106MP5NUNC](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl05a106mp5nunc-457532) | Ozdisan | 457532 | 132584 | 2 | 3.87304 | 22:33:49 | ONERILEN (10 V) |
| MCU modulu | [ESP32-S3-WROOM-1-N16](https://www.e-komponent.com/esp32-s3-wroom-1-n16-rf-transceiver) | EKOM | T30262 | 4944 | 1 | 453.7 | 22:06 Eu | ONERILEN | yurt disi stok, 7-10 is gunu |
| pin header 1x40 | [DS1021-1X40SF11-B](https://www.ozdisan.com/p/pin-headerlar-293/connfly-ds1021-1x40sf11-b-346538) | Ozdisan | 346538 | 56443 | 1 | 7.02951 | 22:16:55 | ONERILEN |
| buck 3V3 | [TPS629210DRLR](https://www.e-komponent.com/tps629210drlr-texas-instruments-buck-switching-regulator-ic) | EKOM | T61645 | 11291 | 1 | 138.34 | 22:47 Eu | ONERILEN (SOT-583) | yurt disi stok, 7-10 is gunu |
| induktor 2.2uH | [DFE252012PD-2R2M=P2](https://www.e-komponent.com/dfe252012pd-2r2mp2-murata-electronics-wirewound-inductor) | EKOM | T61641 | 9311 | 1 | 32.54 | 22:47 Eu | ONERILEN (1008/2520) | yurt disi stok, 7-10 is gunu |
| R 100k %1 0603 | [RC0603FR-07100KL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-07100kl-609874) | Ozdisan | 609874 | 107834 | 50 | 0.16364 | 22:48:07 | ONERILEN (TCR +-100 ppm/C, sayfadan) |

EKOM satırlarının tamamı "Yurt Dışı Stok", 7-10 iş günü. Önerilen EKOM parçalarında en küçük fiyat kademesi 1 adettir; diğer EKOM kayıtlarında MOQ ayrıştırılmadı (null). Fiyat birinci kademedir; Özdisan birim fiyatı KDV hariçtir.

## İndüktör adayları (en yüksek öncelik)

| | DFE322520FD-4R7M=P2 | SRP3212A-4R7M | 74438336047 |
|---|---|---|---|
| Üretici | Murata | Bourns | Würth WE-MAPI 3020 |
| EKOM SKU / stok | T63881 / 12622 | T54348 / 31939 | T52630 / 3308 |
| Gövde (mm) | 3,2±0,3 x 2,5±0,3 x 2,0 maks | 3,2±0,3 x 2,5±0,3 x 1,0±0,2 | 3,0 x 3,0 x 2,0 |
| Isat | 3,4 A maks / 4,3 A tip (-%30) | 2,8 A tip (-%30) | 3,9 A (EKOM sayfası) |
| Irms | 2,0 A maks / 2,5 A tip (40 °C artış) | 2,2 A tip | 1,9 A (EKOM sayfası) |
| DCR | 98 maks / 75 tip mohm | 146 maks / 122 tip mohm | 158 mohm maks (EKOM sayfası) |
| Üretici ped ölçüsü | 2 ped 0,95 x 2,8; aralık 1,8; toplam 3,7 | toplam 3,7 x 2,8; aralık 0,7-1,7 | PDF okunamadı (HTTP 403) |
| KiCad 10 | tam eşleşen footprint yok | tam eşleşen footprint yok | L_Wuerth_MAPI-3020 (ped 1,3 x 3,4, merkez ±1,05) + STEP |
| Şartlara uyum | Hepsi | DCR ve 3,1 A tercihi dışında (2,5 A alt sınırını sağlar) | DCR dışında |

- DFE322520FD için footprint: ped merkezleri ±1,375 mm, ped 0,95 x 2,8 mm. KiCad `L_1210_3225Metric` benzer ama aynı değil (ped 1,25 x 2,65, merkez ±1,4). `L_Changjiang_FTC322520S` pedleri daha dar yerleşimlidir (toplam 3,2), **kullanılmamalı**; aynı adlı STEP modeli 3,2x2,5x2,0 gövde olarak kullanılabilir.
- SRP3212A aynı dış ped alanını (3,7 x 2,8) kullanır, ancak önerilen aralığı en fazla 1,7 mm'dir; 1,8 mm aralıklı Murata pedine oturması yakın görünür, lehim örtüşmesi doğrulanmalıdır.
- Murata'nın yerleşim notu: **bobinin altına, elektrot bağlantısı dışında bakır desen ve delik konmamalı.** L1 altında üst katman GND dolgusu ve via yasak alanı gerekir.
- IHLP1616BZER4R7M11 Özdisan'da stokta (1025) ama veri sayfasında Isat 1,75 A (-%20), DCR 105 mohm maks, boy 4,45 mm: uygun değil.

Kaynaklar: [Murata J(E)TE243A-9104](https://pim.murata.com/asset/pim4/inductor/J(E)TE243A-9104_PDF_INDUCTOR), [Bourns SRP3212A](https://www.bourns.com/docs/product-datasheets/srp3212a.pdf), [Vishay IHLP-1616BZ-11](https://www.vishay.com/docs/34196/lp16bz11.pdf), [Thinking KMC](https://cdn.ozdisan.com/public/product/assets/KMC_THINKING.pdf), [Diodes AP62300](https://www.diodes.com/assets/Datasheets/AP62300_AP62301_AP62300T.pdf).

## Diğer kayıtlar

| Rol | MPN | Satici | SKU | Stok | MOQ | Fiyat TRY | Saat | Not |
|---|---|---|---|---|---|---|---|---|
| buck 3V3 | [AP63203WU-7](https://www.e-komponent.com/buck-switching-regulator-ic-ap63203wu-7) | EKOM | T29139 | 2 | - | 65.14 | 22:26 Eu | ALTERNATIF (secimden cikti): sayfada en fazla 2 adet (data-stock=2, "Toplam 2 adettir"); 1-3 is gunu |
| buck 3V3 | [AP63203WU-7](https://www.ozdisan.com/p/dc-dc-voltaj-regulatorleri-275/diodes-ap63203wu-7-736699) | Ozdisan | 736699 | 0 | 1 | - | 22:26 Eu | STOKTA YOK; fiyat/stok talep formu; uretici teslim suresi 5-6 hafta |
| buck 3V3 | [AP63203QWU-7](https://www.e-komponent.com/buck-switching-regulator-ic-ap63203qwu-7) | EKOM | T26169 | 0 | - | 85.53 | 22:26 Eu | STOKTA YOK; ALTERNATIF |
| buck 3V3 | [AP63200WU-7](https://www.e-komponent.com/buck-switching-regulator-ic-ap63200wu-7) | EKOM | T25680 | 0 | - | 63.22 | 22:26 Eu | STOKTA YOK; ALTERNATIF (ayarli) |
| buck 3V3 | [AP63201WU-7](https://www.e-komponent.com/ap63201wu-7-diodes-incorporated-pmic-voltaj-regulatoru-dc-dc-anahtarlama) | EKOM | T50800 | 0 | - | 72.15 | 22:41 Eu | STOKTA YOK; ALTERNATIF (ayarli) |
| buck 3V3 | [AP63200WU-7](https://www.ozdisan.com/p/dc-dc-voltaj-regulatorleri-275/diodes-ap63200wu-7-736698) | Ozdisan | 736698 | 0 | 1 | - | 22:39:43 | STOKTA YOK; ALTERNATIF |
| buck 3V3 | [AP63201WU-7](https://www.ozdisan.com/p/dc-dc-voltaj-regulatorleri-275/diodes-ap63201wu-7-1060556) | Ozdisan | 1060556 | 0 | 1 | 40.9727 | 22:39:48 | STOKTA YOK; ALTERNATIF |
| buck 3V3 | [AP62300WU-7](https://www.e-komponent.com/buck-switching-regulator-ic-ap62300wu-7) | EKOM | T24038 | 24321 | - | 35.7 | 22:40 Eu | ALTERNATIF stokta; TSOT-26 ama pin dizilimi FARKLI, cikis ayarli: yeniden tasarim ister | yurt disi stok, 7-10 is gunu |
| buck 3V3 | [TPS562201DDCR](https://www.e-komponent.com/tps562201ddcr-texas-instruments-buck-switching-regulator-ic) | EKOM | T65032 | 11872 | - | 39.51 | 22:41 Eu | ALTERNATIF stokta; uygunlugu (min. giris gerilimi, pin dizilimi) dogrulanmadi | yurt disi stok, 7-10 is gunu |
| buck 3V3 | [TPS563201DDCR](https://www.e-komponent.com/buck-switching-regulator-ic-tps563201ddcr) | EKOM | T18221 | 8988 | - | 41.65 | 22:41 Eu | ALTERNATIF stokta; uygunlugu dogrulanmadi | yurt disi stok, 7-10 is gunu |
| buck 3V3 | [LMR51420XDDCR](https://www.e-komponent.com/lmr51420xddcr-texas-instruments-buck-switching-regulator-ic) | EKOM | T57958 | 17717 | - | 138.68 | 22:41 Eu | ALTERNATIF stokta; uygunlugu dogrulanmadi | yurt disi stok, 7-10 is gunu |
| buck 3V3 | [TLV62569DBVR](https://www.e-komponent.com/buck-switching-regulator-ic-tlv62569dbvr) | EKOM | T30462 | 228327 | - | 25.16 | 22:05 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| buck 3V3 | [TLV62569PDDCT](https://www.ozdisan.com/p/dc-dc-voltaj-regulatorleri-275/texas-tlv62569pddct-616957) | Ozdisan | 616957 | 0 | 1 | 33.23 | 22:14:42 | STOKTA YOK; KAPSAM DISI (mimari degisti), yedek veri |
| ideal diyot | [LM66100DCKR](https://www.e-komponent.com/or-controller-ic-lm66100dckr) | EKOM | T34979 | 28719 | - | 30.49 | 22:05 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| ideal diyot | [LM66100DCKR](https://www.ozdisan.com/p/or-kontrolorleri-ve-ideal-diyotlar-280/texas-lm66100dckr-1563262) | Ozdisan | 1563262 | 0 | 1 | 8.88042 | 22:14:38 | STOKTA YOK; KAPSAM DISI (mimari degisti), yedek veri |
| induktor 4.7uH | [DFE322520FD-4R7M=P2](https://www.e-komponent.com/dfe322520fd-4r7mp2-murata-electronics-fixed-inductor) | EKOM | T63881 | 12622 | - | 61.21 | 22:19 Eu | ALTERNATIF (AP63203 icindi): 3.2x2.5x2.0maks; Isat 3.4 A maks/4.3 tip (-%30); Irms 2.0/2.5 A; DCR 98 maks/75 tip mohm; ped 0.95x2.8, aralik 1.8, toplam 3.7 | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [SRP3212A-4R7M](https://www.e-komponent.com/shielded-inductor-srp3212a-4r7m) | EKOM | T54348 | 31939 | - | 30.22 | 22:38 Eu | ALTERNATIF (ayni ped alanina uyar): 3.2x2.5x1.0(+-0.2); Isat 2.8 A tip (-%30); Irms 2.2 A; DCR 146 maks/122 tip mohm - DCR siniri asar | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [74438336047](https://www.e-komponent.com/47-uh-shielded-molded-inductor-74438336047) | EKOM | T52630 | 3308 | - | 115.28 | 22:26 Eu | ALTERNATIF: 3.0x3.0x2.0; Isat 3.9 A, 1.9 A, DCR 158 mohm (EKOM sayfasi) - DCR siniri asar; uretici PDF okunamadi (403) | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [IHLP1616BZER4R7M11](https://www.ozdisan.com/p/sabit-induktorler-468/vishay-dale-ihlp1616bzer4r7m11-1050474) | Ozdisan | 1050474 | 1025 | 1 | 68.9724 | 22:21:49 | UYGUN DEGIL: Isat 1.75 A (-%20), DCR 105 mohm maks, govde 4.45 mm |
| induktor 4.7uH | [NRS4018T4R7MDGJ](https://www.e-komponent.com/nrs4018t4r7mdgj-taiyo-yuden-drum-core-wirewound-inductor) | EKOM | T60865 | 59209 | - | 14.72 | 22:19 Eu | UYGUN DEGIL: Isat 2 A (EKOM) | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [74404042047](https://www.e-komponent.com/74404042047-wurth-elektronik-fixed-inductor) | EKOM | T63879 | 4172 | - | 89.87 | 22:19 Eu | UYGUN DEGIL: Isat 2.2 A (EKOM) | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [DFE252012F-4R7M=P2](https://www.e-komponent.com/47-h-shielded-drum-core-wirewound-inductor-dfe252012f-4r7mp2) | EKOM | T26506 | 40392 | - | 20.08 | 22:26 Eu | UYGUN DEGIL: Isat 2.1 A, DCR 190 mohm (EKOM) | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [SRP4012TA-4R7M](https://www.e-komponent.com/47-h-shielded-drum-core-wirewound-inductor-srp4012ta-4r7m) | EKOM | T30303 | 5746 | - | 72.59 | 22:26 Eu | UYGUN DEGIL: Isat 2.5 A, DCR 145 mohm, 4.45 mm (EKOM) | yurt disi stok, 7-10 is gunu |
| induktor 4.7uH | [PCD0302MT4R7](https://www.ozdisan.com/p/sabit-induktorler-468/viking-pcd0302mt4r7-1061956) | Ozdisan | 1061956 | 822 | 2 | 5.06256 | 22:22:22 | UYGUN DEGIL: 1 A, 170 mohm |
| induktor 4.7uH | [MPL-AL4020-4R7](https://www.ozdisan.com/p/sabit-induktorler-468/mps-monolithic-mpl-al4020-4r7-1580715) | Ozdisan | 1580715 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [XFL4020-472MEC](https://www.ozdisan.com/p/sabit-induktorler-468/coilcraft-xfl4020-472mec-1199359) | Ozdisan | 1199359 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [NR4020-4R7M](https://www.ozdisan.com/p/sabit-induktorler-468/core-master-nr4020-4r7m-1131441) | Ozdisan | 1131441 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [NR4018T4R7M](https://www.ozdisan.com/p/sabit-induktorler-468/taiyo-yuden-nr4018t4r7m-458757) | Ozdisan | 458757 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [FPI0302-4R7M](https://www.ozdisan.com/p/sabit-induktorler-468/core-master-fpi0302-4r7m-533328) | Ozdisan | 533328 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [XGL3530-472MEC](https://www.ozdisan.com/p/sabit-induktorler-468/coilcraft-xgl3530-472mec-1042670) | Ozdisan | 1042670 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [SMPI04030E-4R7M](https://www.ozdisan.com/p/sabit-induktorler-468/core-master-smpi04030e-4r7m-1207218) | Ozdisan | 1207218 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 4.7uH | [PCD0403MT4R7-G](https://www.ozdisan.com/p/sabit-induktorler-468/viking-pcd0403mt4r7-g-1581404) | Ozdisan | 1581404 | 0 | - | - | 22:26-22 | STOKTA YOK; ALTERNATIF |
| induktor 2.2uH | [DFE252012F-2R2M=P2](https://www.e-komponent.com/22-h-shielded-drum-core-wirewound-inductor-dfe252012f-2r2mp2) | EKOM | T26509 | 102059 | - | 18.59 | 22:11 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| induktor 2.2uH | [LQM2HPN2R2MG0L](https://www.e-komponent.com/shielded-multilayer-inductor-lqm2hpn2r2mg0l) | EKOM | T55721 | 265151 | - | 22.47 | 22:11 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| induktor 2.2uH | [SRN3015-2R2M](https://www.e-komponent.com/22-uh-shielded-drum-core-wirewound-inductor-srn3015-2r2m) | EKOM | T46345 | 540402 | - | 29.44 | 22:11 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| induktor 2.2uH | [LQH3NPN2R2MJRL](https://www.e-komponent.com/lqh3npn2r2mjrl-murata-electronics-wirewound-inductor) | EKOM | T61395 | 1382 | - | 24.02 | 22:11 Eu | KAPSAM DISI (mimari degisti), yedek veri | yurt disi stok, 7-10 is gunu |
| induktor 2.2uH | [DFE252012F-2R2M=P2](https://www.ozdisan.com/p/sabit-induktorler-468/murata-dfe252012f-2r2m-p2-1609414) | Ozdisan | 1609414 | 0 | 1 | - | 22:35:04 | STOKTA YOK; KAPSAM DISI (mimari degisti), yedek veri |
| induktor 2.2uH | [LQM2HPN2R2MG0L](https://www.ozdisan.com/p/sabit-induktorler-468/murata-lqm2hpn2r2mg0l-613671) | Ozdisan | 613671 | 2325 | 1 | 7.53144 | 22:13:53 | KAPSAM DISI (mimari degisti), yedek veri |
| USB-C | [USB4105-GF-A](https://www.e-komponent.com/usb4105-gf-a-gct-usb-type-c-konnektor) | EKOM | T14574 | 275480 | - | 59.5 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| USB-C | [USB4105-GF-A-120](https://www.e-komponent.com/usb4105-gf-a-120-gct-usb-type-c-konnektor) | EKOM | T35212 | 70053 | - | 59.5 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| USB-C | [USB4105-GF-A](https://www.ozdisan.com/p/usb-konnektorler-357/gct-usb4105-gf-a-955183) | Ozdisan | 955183 | 1049 | 1 | 58.4495 | 22:12:54 | ALTERNATIF |
| USB-C | [USB4105-GF-A-120](https://www.ozdisan.com/p/usb-konnektorler-357/gct-usb4105-gf-a-120-978727) | Ozdisan | 978727 | 490 | 1 | 62.6715 | 22:13:06 | ALTERNATIF |
| USB ESD | [USBLC6-2SC6Y](https://www.e-komponent.com/ipp-tvs-diode-surface-mount-usblc6-2sc6y) | EKOM | T54935 | 30246 | - | 55.78 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| USB ESD | [USBLC6-2SC6](https://www.ozdisan.com/p/tvs-diyotlar-386/stm-usblc6-2sc6-402751) | Ozdisan | 402751 | 0 | 1 | 10.2427 | 22:15:53 | STOKTA YOK; ALTERNATIF |
| USB ESD | [RCLAMP0504S.TCT](https://www.ozdisan.com/p/tvs-diyotlar-386/semtech-rclamp0504s-tct-408119) | Ozdisan | 408119 | 3864 | 1 | 12.1632 | 22:15:59 | ALTERNATIF |
| tact anahtar | [B3U-1000P](https://www.e-komponent.com/b3u-1000p-omron-electronics-tactile-switch) | EKOM | T36263 | 149164 | - | 87.02 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| tact anahtar | [PTS810 SJM 250 SMTR LFS](https://www.ozdisan.com/p/tact-sivicler-485/littelfuse-ck-pts810-sjm-250-smtr-lfs-478609) | Ozdisan | 478609 | 40420 | 1 | 25.892 | 22:14:33 | ALTERNATIF |
| tact anahtar | [PTS810SJM250SMTR LFS](https://www.e-komponent.com/pts810sjm250smtr-lfs-ck-tactile-switch) | EKOM | T48282 | 58017 | - | 44.94 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| LED yesil 0603 | [LTST-C191KGKT](https://www.ozdisan.com/p/sinyal-ledler-tek-renkli-361/liteon-ltst-c191kgkt-502202) | Ozdisan | 502202 | 4430 | 10 | 0.79514 | 22:16:14 | ALTERNATIF |
| LED kirmizi 0603 | [LTST-C191KRKT](https://www.ozdisan.com/p/sinyal-ledler-tek-renkli-361/liteon-ltst-c191krkt-484182) | Ozdisan | 484182 | 64598 | 10 | 0.56795 | 22:16:19 | ALTERNATIF |
| LED yesil 0603 | [LTST-C190KGKT](https://www.e-komponent.com/ltst-c190kgkt-lite-on-led-gosterge-ayrik) | EKOM | T16441 | 1042600 | - | 11.16 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| LED kirmizi 0603 | [LTST-C190KRKT](https://www.e-komponent.com/ltst-c190krkt-lite-on-led-gosterge-ayrik) | EKOM | T20973 | 825149 | - | 10.41 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| LED yesil 0603 | [LTST-C191KGKT](https://www.e-komponent.com/ltst-c191kgkt-lite-on-led-gosterge-ayrik) | EKOM | T15922 | 1701870 | - | 11.16 | 22:05 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| LED kirmizi 0603 | [LTST-C191KRKT](https://www.e-komponent.com/ltst-c191krkt-lite-on-led-gosterge-ayrik) | EKOM | T4511 | 1093920 | - | 11.16 | 22:06 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| PTC | [KMC2S075RY](https://www.ozdisan.com/p/ptc-sigortalar-845/thinking-kmc2s075ry-645181) | Ozdisan | 645181 | 4000 | 5 | 3.60498 | 22:16:28 | ALTERNATIF (0805, tutma 0.75 A @23C, 6 V) |
| PTC | [FSMD110-1206R](https://www.ozdisan.com/p/ptc-sigortalar-845/fuzetec-fsmd110-1206r-593252) | Ozdisan | 593252 | 3376 | 2 | 9.3567 | 22:16:50 | ALTERNATIF (veri sayfasi okunmadi) |
| PTC | [FSMD100-0805R](https://www.ozdisan.com/p/ptc-sigortalar-845/fuzetec-fsmd100-0805r-631906) | Ozdisan | 631906 | 2980 | 1 | 14.0648 | 22:16:42 | ALTERNATIF (veri sayfasi okunmadi) |
| R 2.2k 0603 | [0603SAF2201T5E](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/royalohm-0603saf2201t5e-341793) | Ozdisan | 341793 | 3781 | 100 | 0.05714 | 22:34:42 | ALTERNATIF (%1) |
| R 2.2k 0603 | [RC0603FR-072K2L](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-072k2l-513363) | Ozdisan | 513363 | 0 | 50 | 0.16364 | 22:32:53 | STOKTA YOK; ALTERNATIF |
| R 5.1k %1 0603 | [ERJ-3EKF5101V](https://www.e-komponent.com/51-kohms-chip-resistor-erj-3ekf5101v) | EKOM | T44663 | 162639 | - | 7.44 | 22:36 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| R 5.1k 0603 | [RC0603FR-075K1L](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-075k1l-427375) | Ozdisan | 427375 | 0 | 50 | 0.16364 | 22:32:25 | STOKTA YOK; ALTERNATIF |
| R 5.1k 0603 | [0603SAF5101T5E](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/royalohm-0603saf5101t5e-352301) | Ozdisan | 352301 | 0 | 100 | 0.05714 | 22:34:23 | STOKTA YOK; ALTERNATIF |
| R 5.1k 0603 | [CRCW06035K10FKEA](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/vishay-crcw06035k10fkea-617351) | Ozdisan | 617351 | 0 | 5 | - | 22:40:00 | STOKTA YOK; ALTERNATIF |
| R 5.1k 0603 | [ERJ3EKF5101V](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/panasoniceurope-erj3ekf5101v-955724) | Ozdisan | 955724 | 0 | 10 | 0.49597 | 22:40:11 | STOKTA YOK; ALTERNATIF |
| R 5.1k 0603 | [RC0603JR-075K1L](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603jr-075k1l-834917) | Ozdisan | 834917 | 0 | 50 | 0.14626 | 22:34:48 | STOKTA YOK; ALTERNATIF |
| R 22R 0603 | [RC0603JR-0722RL](https://www.e-komponent.com/chip-resistor-moisture-resistant-thick-film-11854) | EKOM | T11854 | 198751 | - | 7.44 | 22:38 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| R 22R 0603 | [RMCF0603FT22R0](https://www.e-komponent.com/chip-resistor-thick-film-17342) | EKOM | T17342 | 1782400 | - | 7.44 | 22:38 Eu | ALTERNATIF | yurt disi stok, 7-10 is gunu |
| R 22R 0603 | [RC0603JR-0722RL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603jr-0722rl-834871) | Ozdisan | 834871 | 250 | 50 | 0.14626 | 22:32:37 | ALTERNATIF (prototip icin yeterli) |
| R 22R 0603 | [RC0603FR-0722RL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-0722rl-618025) | Ozdisan | 618025 | 0 | 50 | 0.16364 | 22:32:31 | STOKTA YOK; ALTERNATIF |
| R 22R 0603 | [0603SAJ0220T5E](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/royalohm-0603saj0220t5e-341987) | Ozdisan | 341987 | 0 | 200 | 0.04625 | 22:34:32 | STOKTA YOK; ALTERNATIF |
| R 1k 0603 | [RC0603FR-071KL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603fr-071kl-494585) | Ozdisan | 494585 | 0 | 50 | 0.16364 | 22:32:47 | STOKTA YOK; ALTERNATIF |
| R 1k 0603 | [RC0603JR-071KL](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/yageo-rc0603jr-071kl-534826) | Ozdisan | 534826 | 0 | 50 | 0.14626 | 22:34:54 | STOKTA YOK; ALTERNATIF |
| R 1k 0603 | [0603SAF1001T5E](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/royalohm-0603saf1001t5e-341789) | Ozdisan | 341789 | 0 | 100 | 0.05714 | 22:34:37 | STOKTA YOK; ALTERNATIF |
| R 1k 0603 | [CRCW06031K00FKEA](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/vishay-crcw06031k00fkea-595538) | Ozdisan | 595538 | 0 | 5 | - | 22:39:54 | STOKTA YOK; ALTERNATIF |
| R 1k 0603 | [ERJ3EKF1001V](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/panasoniceurope-erj3ekf1001v-609868) | Ozdisan | 609868 | 0 | 10 | 0.49597 | 22:40:16 | STOKTA YOK; ALTERNATIF |
| C 1uF 25V 0603 | [CC0603KRX5R8BB105](https://www.e-komponent.com/1-uf-ceramic-capacitor-cc0603krx5r8bb105) | EKOM | T35157 | 609163 | - | 15.23 | 22:38 Eu | ALTERNATIF (X5R, seri uretim yedegi) | yurt disi stok, 7-10 is gunu |
| C 1uF 25V 0603 | [CL10A105KA8NFNC](https://www.e-komponent.com/1-uf-25v-ceramic-capacitor) | EKOM | T24596 | 118830 | - | 7.44 | 22:38 Eu | ALTERNATIF (X5R) | yurt disi stok, 7-10 is gunu |
| C 1uF 25V 0603 | [CL10B105KA8NNNC](https://www.e-komponent.com/1f-10-25v-ceramic-capacitor-x7r-0603-1608-metric-13103) | EKOM | T13103 | 0 | - | 7.44 | 22:38 Eu | STOKTA YOK; ALTERNATIF |
| C 1uF 25V 0603 | [CL10A105KA8NNNC](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl10a105ka8nnnc-475327) | Ozdisan | 475327 | 0 | 10 | 0.56712 | 22:33:18 | STOKTA YOK; ALTERNATIF |
| C 22uF 10V X5R 0805 | [CL21A226MPQNNNE](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl21a226mpqnnne-522720) | Ozdisan | 522720 | 0 | 2 | 2.94106 | 22:33:37 | STOKTA YOK; ALTERNATIF (10 V tercih edilen) |
| C 10uF 0402 X5R | [CL05A106MQ5NUNC](https://www.ozdisan.com/p/smt-smd-ve-mlcc-kapasitorler-184/samsung-cl05a106mq5nunc-448212) | Ozdisan | 448212 | 5 | 2 | 2.67505 | 22:33:42 | UYGUN DEGIL: yalniz 5 adet |
| R 100k %1 0603 | [0603SAF1003T5E](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/royalohm-0603saf1003t5e-339374) | Ozdisan | 339374 | 0 | 100 | 0.05714 | 22:48:21 | STOKTA YOK; ALTERNATIF |
| R 100k %1 0603 | [ERJ3EKF1003V](https://www.ozdisan.com/p/smt-smd-ve-cip-direncler-194/panasoniceurope-erj3ekf1003v-609955) | Ozdisan | 609955 | 0 | 10 | 0.61996 | 22:48:30 | STOKTA YOK; ALTERNATIF |

## Yöntem ve okunamayanlar

- EKOM: herkese açık arama ve ürün sayfaları, saniyede en fazla bir istek. EKOM araması parça numarası parçasına göre çalışır; "bulunamadı" kesin yokluk kanıtı değildir (RC0603FR-0722RL ilk aramada çıkmadı, ikinci aramada bulundu).
- Özdisan: curl isteği Cloudflare denetimine takıldı (403). Görevin izin verdiği yerleşik tarayıcıda sayfalar doğrulama adımı istemeden açıldı. Adresler herkese açık site haritasından bulundu; robots.txt'in kapattığı arama ve API yolları kullanılmadı.
- Özdisan'da stok değeri okunmadığı için JSON'a **alınmayanlar**: XAL4020-222, NRS4018T2R2, NR3015-2R2, SQH4018S-2R2, SRP3212A-2R2, 0805L075WR, 0805L100WR, 1206L110SLYR (ilk okuma kalıbı fiyatsız sayfalarda stok satırını yakalamadı; tekrar bakılmadı).
- Mimari değişince bırakılanlar: 22.1k, 453k ve 10/22 pF hiç sorgulanmadı.
- Würth PDF'i 403 döndü; o sütundaki elektriksel değerler satıcı sayfasındandır.
- KMC2S075RY veri sayfasında 23 °C'de 0,75 A, 60 °C'de 0,53 A tutar.
- TPS562201, TPS563201 ve LMR51420'nin yalnız stoğuna bakıldı, devreye uygunluğu incelenmedi.
