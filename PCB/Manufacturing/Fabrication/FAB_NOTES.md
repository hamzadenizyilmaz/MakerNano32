# PCB üretim notları – MakerNano32 rev1.2

| Alan | Değer |
|---|---|
| Boyut | 28,54 × 50,8 mm, köşe R0,5 |
| Katman / kalınlık | 4 katman, 1,0 mm ±%10 |
| Yığılım (referans) | JLC04101H-7628: L1 35 µm · 7628 0,2104 mm (Dk 4,4) · L2 15,2 µm · çekirdek 0,50 mm (Dk 4,6) · L3 15,2 µm · 7628 0,2104 mm · L4 35 µm |
| Yüzey | ENIG |
| Maske / yazı | **siyah, tercihen mat** / beyaz |
| **Özel işlem** | **Kaplamalı yarım delik (castellated): 36 adet, iki uzun kenar, Ø0,60 mm** |
| En ince yazı çizgisi | 0,12 mm (yalnız web adresindeki "w"), diğer yazılar 0,13–0,28 mm |
| En küçük iz / aralık | 0,15 / 0,15 mm |
| Geçiş | Ø0,50 / delik 0,30 mm, iki yüz maskeyle örtülü (tented). Tented geçiş dolgulu/kapaklı değildir; via-in-pad yalnız U1 ve U3 EPAD'lerinde; U3'te 5 geçiş vardır, macun orada da basılır |
| Empedans | USB çifti L1, 0,22 / 0,15 mm, yan GND 0,20 mm: 90 Ω ±%10 diferansiyel (hesap 89,2 Ω, L2 referans). Garanti için empedans kontrollü sipariş gerekir |
| Panel | Tutucular **yalnız kısa kenarlarda**. Uzun kenarlarda V-cut/tab yok. Anten tarafındaki tutucu modülün altına gelir: ayırma frezeyle yapılmalı, modüle kuvvet binmemeli |

## Üreticiye sorulacaklar

1. 1,0 mm + ENIG + siyah maske + castellated birlikte yapılıyor mu? (Fiyat teklifi alınmadı.)
2. Yarım delik için pad bakırı–köşe 1,05 mm kabul mü? Bir arama özetinde > 2 mm kuralı görüldü, kaynağı açılamadı.
3. Header deliği Ø1,00 mm (tolerans −0,08) ile 0,64 mm kare pim: pay 0,015 mm; kalın kaplamada sıkı olabilir.

4. USB4105 pad'leri ile 0,65 mm konum deliği arasında 0,194 mm vardır (üreticinin kendi deseni). Genel kuralımız 0,20 mm; DRC'de yalnız J3 için 0,19 mm istisnası tanımlıdır. Kabul mü?

## Dizgi

Üst yüz 43 SMD, **alt yüz 1 SMD (J4)**. Modül için tek reflow önerilir (WROOM DS bölüm 12.3). J1/J2 sonradan, alttan takılıp üstten lehimlenir; montaj B'de takılmaz. J4 montaj B'de takılmaz; istenirse sonradan elle lehimlenir.

Dosyalar: `../Gerber`, `../Drill`, `../BOM`, `../CPL`, `../Assembly/ASSEMBLY_rev1.2.pdf`, `NETLIST_rev1.2.d356`.
