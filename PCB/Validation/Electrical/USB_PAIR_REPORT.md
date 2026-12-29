# USB cifti raporu

Yontem: kaydedilmis PCB'deki iz parcalarinin toplami. Empedans HESAPTIR, olcum degildir.

| Kisim | D- | D+ | Fark |
|---|---|---|---|
| Soket -> seri direnc (soketteki A/B koprusu haric) | 28.87 mm | 29.53 mm | 0.66 mm |
| Seri direnc govdesi (pad merkezleri arasi) | 1.65 mm | 1.65 mm | 0 |
| Seri direnc -> U1 pad 13/14 | 7.95 mm | 4.66 mm | 3.29 mm |
| **Uctan uca** | **38.47 mm** | **35.84 mm** | **2.63 mm** |

- Gecis: 0. Katman: yalniz F.Cu. Referans: L2 GND; cift altinda GND boslugu 0.000 mm2.
- Iz 0.22 mm, en kucuk D-/D+ araligi 0.150 mm. Eslenmeyen kisim: ESD (1.9 mm pad araligi) ile seri direncten U1'e kadar.
- Hesap (tools/usb_z.py 2B sonlu fark cozucu, JLC04101H-7628: h=0.2104 mm, er=4.4, 35 um, yan GND 0.20 mm): 0.22/0.15 mm icin 89.2 ohm; hedef 90 ohm +-%10. Uretici empedans kontroluyle dogrulanmali.
- Uzunluk farki 2.63 mm, yaklasik 17 ps. USB Full Speed bit suresi 83 ns; duzeltme kivrimi eklenmedi.
