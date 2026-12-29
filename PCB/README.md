# MakerNano32 rev1.2

ESP32-S3-WROOM-1-N16 geliştirme kartı. 28,54 × 50,8 × 1,0 mm, 4 katman, tek USB-C, 31 GPIO, 2 × 18 header + 36 kenar yarım deliği, WS2812B uyumlu RGB, arka yüzde 90° SMD Li-Po soketi ve SOP-8 şarj devresi. KiCad 10.

**Durum: tasarım. Fiziksel prototip üretilmedi, hiçbir laboratuvar testi yapılmadı.**

| Ne | Nerede |
|---|---|
| KiCad projesi | `MakerNano32.kicad_pro` |
| Pin haritası, şema, ölçüler | `Documentation/PINOUT.pdf`, `SCHEMATIC.pdf`, `PCB-DIMENSIONS.pdf` |
| Üretim dosyaları ve notlar | `Manufacturing/` (`Fabrication/FAB_NOTES.md` ile başlayın) |
| Üretime hazırlık durumu | `Documentation/PRODUCTION-READINESS.md` |
| Güç, pil ve şarj hesabı | `Documentation/POWER-ANALYSIS.md` |
| rev0.5 ve rev0.4 karşılaştırması | `Documentation/REDESIGN-COMPARISON.md` |
| Taşıyıcı kart footprint'i ve örnek | `CarrierBoard/` |
| Denetim kanıtları | `Validation/checks.json` |
| Test yazılımı | `Firmware/hardware-test` |

## Pil

- Tek hücreli 3,7 V (4,20 V) Li-Po ya da Li-ion, **koruma devreli**, en az **400 mAh**.
- Soket arka yüzde, 2 pin XH2.54 (gerçek adım 2,50 mm). `+` ve `−` yanında yazılıdır. **Hazır pil kablolarında yön standart değildir: takmadan önce multimetreyle ölçün.**
- Ters pilde Q1 akımı keser; USB takılıyken ≈ 40 mA geçmeye devam edebilir, pili hemen çıkarın. Hesaptır, denenmemiştir.
- Şarj yalnız **USB takılıyken** olur, ≈ 0,3 A. CHG yanık: şarj oluyor. Sönük: doldu. Pil yokken CHG yanıp sönebilir.
- Şarj entegresinde güvenlik zamanlayıcısı ve pil sıcaklığı ölçümü yoktur. 0–45 °C dışında ve gözetimsiz şarj etmeyin.
- Pil takılıyken kart hep açıktır, açma/kapama anahtarı yoktur.
- Yalnız pille çalışırken `5V` pini gerilim vermez; `3V3` çalışır.
- Soket 6 mm yüksektir: takılıyken kart breadboard'a tam oturmaz. Breadboard kullanımında uzun pimli başlık ya da dişi soket gerekir.

## RGB

GPIO21'e bağlıdır (başlıkta yoktur). Arduino: `rgbLedWrite(21, 20, 0, 0);` Pil 3,5 V altına inince renkler solabilir.

## Kullanım sınırları

- GPIO'lar 3,3 V'tur; 5 V toleranslı değildir.
- `3V3` yalnız çıkıştır. `5V` USB varken çıkış (≈ 4,4–4,5 V), USB yokken 4,75–5,5 V giriştir (pili şarj etmez). 5V girişinde sigorta ve ters kutup koruması yoktur.
- Şarj sırasında USB akımı Wi-Fi tepesinde ≈ 0,6 A'i bulur. Yalnız 500 mA verebilen portta şarj ederken harici yük bağlamayın.
- GPIO0, 3, 45, 46 açılış pinleridir. GPIO45'i açılışta yüksek sürmeyin.
- USB indirme modu: BOOT basılıyken RST'ye basıp bırakın.

## Yeniden denetleme

`tools/check_all.py` bütün kontrolleri çalıştırır (yaklaşık 2–4 dakika); KiCad 10 ile gelen Python'la çalıştırın. `tools/build_*.py` kartı koddan yeniden kurar ve elle yapılan KiCad değişikliklerini **ezer**.
