# Donanım test yazılımı (hwtest-1.1)

arduino-esp32 **3.3.12**, kart ayarları `MakerNano32_HWTest/sketch.yaml` içinde sabit.

```powershell
arduino-cli compile --fqbn "esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=16M,PSRAM=disabled,PartitionScheme=app3M_fat9M_16MB,CPUFreq=240" MakerNano32_HWTest
```

```powershell
arduino-cli upload -p COMx --fqbn "esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=16M,PSRAM=disabled,PartitionScheme=app3M_fat9M_16MB,CPUFreq=240" MakerNano32_HWTest
```

Seri monitör 115200. Komutlar: `i` bilgi, `f` flash, `p` PSRAM, `l` LED, `b` BOOT, `s` strapping, `g` GPIO loopback, `w` Wi-Fi, `e` BLE, `y` RF yük.

**Loopback jigi:** `board_pins.h` içindeki 13 çifti birer **1 kΩ** dirençle birleştirin. Başlıkta başka cihaz olmasın. GPIO0/3/45/46 ve GPIO4 jige bağlanmaz. Yazılım eFuse yazmaz.

**N16R2 takılırsa** komutta `PSRAM=enabled` kullanın (Quad). `opi` seçmeyin: Octal kip GPIO35/36/37'yi kullanır.

Yazılım, hedef esp32s3 değilse veya konsol USB Serial/JTAG değilse derlenmez.

`sketch.yaml` içindeki `makernano32_n16` ve `makernano32_n16r2` profilleri isteğe bağlıdır (`--profile …`): çekirdeğin 3.3.12 sürümünü ayrı ve sabit bir kopya olarak kurar. Yukarıdaki komutlar kurulu çekirdeği kullanır; `arduino-cli core list` çıktısında 3.3.12 görünmelidir.

## Derleme kaydı

28.12.2026, hwtest-1.1, arduino-esp32 3.3.12:

| Derleme | Sonuç | Program | Genel değişken |
|---|---|---|---|
| N16 (`PSRAM=disabled`) | başarılı, test kodunda uyarı yok | 1 106 117 bayt (%35) | 58 068 bayt (%17) |
| N16R2 (`PSRAM=enabled`, Quad) | derlenmedi | – | – |

rev1.2 için yalnız sürüm metni değişti (aynı uzunlukta); **yeniden derlenmedi**. Pin seti değişmedi.

Karta yüklenmedi; donanım yok.
