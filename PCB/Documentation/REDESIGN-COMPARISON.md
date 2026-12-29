# rev0.5 → rev1.2 karşılaştırması

İstek: referans görseldeki dizilim, siyah kart, bakırın doldurulması, üstte pin numaraları, 5050 RGB, arkada 90° SMD pil soketi, SOP-8 şarj entegresi.

| | rev0.5 | rev1.2 |
|---|---|---|
| Boyut | 26,0 × 46,4 mm | **28,54 × 50,8 mm** |
| PCB alanı | 1206 mm² | 1450 mm² (+%20) |
| Header sıra aralığı | 22,86 mm | **25,40 mm** |
| Breadboard | her yanda bir sıra boş | yalnız bir yanda bir sıra; pil soketi takılıyken tam oturmaz |
| Sinyal izleri | arka yüz | **iç katman (L3)** |
| En büyük bakırsız nokta, ön / arka | ölçülmedi | 0,29 / 0,11 mm² |
| Pin adları | yalnız arka, 1,0 mm | ön 1,0 mm, arka 1,2 mm |
| Butonlar | USB'nin iki yanında | modülün altında, yan yana |
| RGB | yok | D8, GPIO21 |
| Pil | yok | J4, TP4056, ters pil koruması |
| Komponent (toplam / SMD) | 31 / 29 | 46 / 44 |
| Geçiş | 78 | 125 |
| USB D− / D+ | 30,74 / 30,24 mm | 38,47 / 35,84 mm (fark 2,63 mm ≈ 17 ps), geçiş 0 |
| Kart başı malzeme | 879 TRY | 1130 TRY + pil soketi (fiyatı alınamadı) |

**Bakır neden kâğıt üstünde %100 değil:** farklı netlerin arasında en az 0,15 mm boşluk zorunludur; kapanırsa kısa devre olur. Bobinin altı da üretici isteğiyle boştur. Bunların dışında boş alan bırakılmadı.

**Referanstan bilinçli farklar:** tek USB-C (rev0.4'ten beri geçerli karar), pin adları yatay (daha okunur), StudioPieters markası ve yazıları kullanılmadı.

Görsel: `../Renders/COMPARISON_same_scale.png`.

---

# Ek: rev0.4 → rev0.5 karşılaştırması (tarihçe)

Ölçüler PCB dosyalarından okundu (`tools/measure.py`, `Validation/Mechanical/olcu_*.json`). "Hesap" yazan satırlar ölçüm değildir.

| | rev0.4 | rev0.5 | Değişim |
|---|---|---|---|
| Genişlik | 34,3 mm | **26,0 mm** | −8,3 mm |
| Uzunluk | 49,0 mm | **46,4 mm** | −2,6 mm |
| Kalınlık | 1,6 mm | **1,0 mm** | −%37,5 |
| PCB alanı | 1680,5 mm² | **1206,2 mm²** | **−%28,2** |
| Toplam yükseklik, başlıksız (PCB + USB soketi) | 4,91 mm | **4,31 mm** | −0,60 mm |
| Header sıra aralığı | 30,48 mm | **22,86 mm** | Standart breadboard'a oturur |
| USB-C merkez kaçıklığı | 4,10 mm | **0,00 mm** | |
| Komponent (toplam / SMD) | 27 / 25 | 31 / 29 | +4 (buck çevresi, VBUS TVS) |
| Pasif (R, C, L, F) | 16 | 19 | +3 |
| Kullanılmayan alan (courtyard dışı) | 653 mm² (%38,9) | 347 mm² (%28,8) | −306 mm² |
| Geçiş (EPAD hariç) | 127 | **78** | −49 |
| Sinyal geçişi | 11 | 24 | +13, dar kartın bedeli |
| Toplam iz | 842 mm | 747 mm | −95 mm |
| USB D− / D+ uçtan uca | 28,14 / 27,23 mm | 30,74 / 30,24 mm | fark 0,91 → **0,50 mm** |
| USB geçişi | 0 | 0 | |
| Serigrafi yazısı (ön / toplam) | 82 / 163 | **4 / 45** | −118 |
| 3V3, modül pad'i, VBUS 4,4 V, 500 mA (hesap) | ≥ 3,2 V | 3,247 V | |
| Regülatör kaybı, 5 V giriş, 500 mA (hesap) | 0,85 W | **0,11 W** | −%87 |
| Regülatör Tj, Ta 40 °C, 500 mA (hesap) | ≈ 134 °C | **≈ 53 °C** | |
| ERC / DRC / bağlanmamış | 0 / 0 / 0 | 0 / 0 / 0 | |
| Kart başı malzeme (satıcı fiyatı, KDV kapsamı karışık) | 689 TRY | **879 TRY** | **+190 TRY** (buck IC, bobin, TVS) |
| PCB üretim fiyatı | teklif alınmadı | teklif alınmadı | |

Not: malzeme toplamı iki satıcının birinci kademe fiyatıdır; EKOM fiyatları ile Özdisan fiyatlarının vergi kapsamı farklıdır, bu yüzden bütçe olarak kullanılmamalıdır. ESP32 modülü 453,70 TRY'dir.

## Üç gerçek alternatif ve seçim

Dördü de aynı pin sözleşmesinden kuruldu, yönlendirildi ve KiCad DRC'den geçirildi. A, C ve D karşılaştırma anındaki eski güç devresiyledir (AP63203, 30 parça); B son devredir (31 parça). Genişlik, uzunluk ve yarım delik sonuçları güç devresinden bağımsızdır; dosyalar `Validation/Mechanical/alternatives/`.

| | A | **B (seçilen)** | C | D |
|---|---|---|---|---|
| PCB | 25,40 × 45,72 | **26,0 × 46,4** | 26,0 × 48,0 | 28,54 × 46,3 |
| Alan | 1161 mm² | **1206 mm²** | 1248 mm² | 1321 mm² |
| Sıra aralığı | 22,86 | **22,86** | 22,86 | 25,40 |
| Breadboard | her yanda 1 sıra boş | **her yanda 1 sıra boş** | aynı | toplam 1 sıra boş |
| Header pad – yarım delik bakır aralığı | **−0,03 mm (çakışır)** | 0,27 mm | 0,27 mm | aynı |
| Yarım delik bakırı – köşe (sınır 1,0) | **0,72 mm, KALDI** | 1,05 mm | > 1,0 | 1,0 |
| İlk pin – anten alanı (hesap) | 2,74 mm | **3,05 mm** | 4,1 mm | ≈ 4,1 mm |
| Geçiş | 84 | **78** | 90 | 85 |
| KiCad DRC | 1 courtyard | **0** | 1 bağlanmamış, 1 uyarı | 1 uyarı |
| USB D−, soket tarafı bakır (soket köprüsü dahil) | 24,87 mm | 25,55 mm | 27,15 mm | 25,45 mm |
| Termal, montaj | belirgin fark yok | – | belirgin fark yok | belirgin fark yok |
| Karar | Üretim kuralını ihlal ediyor | **En küçük üretilebilir** | +42 mm², yalnız RF payı | +115 mm², breadboard'da kötü |

DevKitC-1'de ilk pin – anten mesafesi 2,85–2,93 mm'dir (Espressif DXF'inden ölçüldü). B bu değerin üzerindedir.

**Genişliği ne belirliyor:** 2,54 mm ızgarada modül pad'lerini (dıştan dışa 19,0 mm) geçen ilk sıra aralığı 22,86 mm'dir. Üstüne yarım delik için zorunlu 0,5 mm delik aralığı, halkalar ve maske köprüsü eklenince 26,0 mm çıkar. **Uzunluğu ne belirliyor:** 43,18 mm header + iki uçta 1,0 mm köşe–bakır kuralı.

**Kalınlık:** 0,8 mm'nin eğilme rijitliği 1,0 mm'nin yarısıdır (t³); USB takma kuvveti için 1,0 mm seçildi. 1,2 mm yalnız +%73 rijitlik için kartı kalınlaştırır.

