<p align="center">
  <a href="https://vegapcb.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/vega-pcb-dark.png"><img src="assets/readme/vega-pcb-light.png" alt="Vega PCB" height="64"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.bilhost.com/panel/aff.php?aff=37"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/bilhost-dark.svg"><img src="assets/readme/bilhost-light.svg" alt="Bilhost" height="64"></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/header-tr-dark.svg">
  <img src="assets/readme/header-tr-light.svg" alt="MakerNano32: USB-C, besleme, ESP32-S3, 31 GPIO, RGB LED, Li-Po ve 4 katman" width="100%">
</picture>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/revizyon-rev1.2-0052cc" alt="Revizyon rev1.2"></a>
  <img src="https://img.shields.io/badge/KiCad-10-0052cc" alt="KiCad 10">
  <img src="https://img.shields.io/badge/PCB-4%20katman-0052cc" alt="4 katman PCB">
  <img src="https://img.shields.io/badge/durum-prototip%20bekliyor-e8572e" alt="Durum: prototip bekliyor">
  <a href="LICENSE"><img src="https://img.shields.io/badge/lisans-GPL--3.0-0052cc" alt="GPL-3.0"></a>
</p>

<p align="center"><b>Türkçe</b> | <a href="README.en.md">English</a></p>

<p align="center">
  <a href="https://makernano.hamzadenizyilmaz.com.tr/"><b>Web sitesi</b></a> |
  <a href="https://youtu.be/R8BrM6lRWzs"><b>Video</b></a> |
  <a href="#başlangıç">Başlangıç</a> |
  <a href="#özellikler">Özellikler</a> |
  <a href="#pin-haritası">Pin haritası</a> |
  <a href="#kod-örneği">Kod örneği</a> |
  <a href="#üretim">Üretim</a> |
  <a href="#güvenli-kullanım">Güvenli kullanım</a>
</p>

ESP32-S3-WROOM-1-N16 modüllü geliştirme kartı. Bu depoda şema, 4 katmanlı PCB, üretim dosyaları, 3B modeller, test yazılımı ve denetim kayıtları var.

> [!IMPORTANT]
> Tasarım tamamlandı, fiziksel prototip henüz üretilmedi. Sıcaklık, akım ve şarj değerleri hesaptır, ölçüm değildir. Kart görselleri 3B modeldir.

## Tanıtım

<a href="https://youtu.be/R8BrM6lRWzs"><img src="assets/readme/intro.gif" alt="Kartın ön ve arka yüzü, RGB LED, USB-C, Li-Po soketi ve pin haritası" width="100%"></a>

**[Videoyu YouTube'da izleyin](https://youtu.be/R8BrM6lRWzs)** (44 saniye) | [Sessiz sürümü indirin](Images/video/MakerNano32_intro_TR.mp4) (MP4, 37 saniye)

## Başlangıç

Projeyi açmak için [KiCad 10](https://www.kicad.org/download/) gerekir.

```powershell
git clone https://github.com/hamzadenizyilmaz/MakerNano32.git
cd MakerNano32
start PCB/MakerNano32.kicad_pro
```

Sembol, footprint ve 3B modeller depodadır, ayrıca kütüphane kurmanız gerekmez. Kart yazılarında Windows ile gelen Bahnschrift yazı tipi kullanılır. Yazı tipi yoksa KiCad yazıları farklı çizer; üretimde depodaki Gerber dosyalarını kullanın.

| Aradığınız | Dosya |
|---|---|
| Şema | [SCHEMATIC.pdf](PCB/Documentation/SCHEMATIC.pdf) |
| Pin haritası | [PINOUT.pdf](PCB/Documentation/PINOUT.pdf) |
| Ölçüler | [PCB-DIMENSIONS.pdf](PCB/Documentation/PCB-DIMENSIONS.pdf) |
| Üretim paketi | [MakerNano32_rev1.2_PCB_FABRICATION.zip](PCB/Manufacturing/MakerNano32_rev1.2_PCB_FABRICATION.zip) |
| 3B model (STEP) | [Başlıklı](PCB/Mechanical/STEP/MakerNano32_rev1.2_with_headers.step), [başlıksız](PCB/Mechanical/STEP/MakerNano32_rev1.2_no_headers.step) |
| Tanıtım sunumu | [Türkçe](Images/presentation/MakerNano32_presentation_TR.pdf), [English](Images/presentation/MakerNano32_presentation_EN.pdf) |

## Özellikler

| Bölüm | Ayrıntı |
|---|---|
| **Modül** | ESP32-S3-WROOM-1-N16, çift çekirdek 240 MHz, 16 MB flash, PSRAM yok |
| **Kablosuz** | Wi-Fi 802.11 b/g/n 2,4 GHz, Bluetooth 5 (LE) |
| **Bağlantı** | 36 temas, 31 GPIO. 2 × 18 pin başlığı ve 36 kenar yarım deliği |
| **USB** | Tek USB-C, yerleşik USB Serial/JTAG. Ayrı UART köprüsü yok |
| **Besleme** | TPS629210 buck, 3,3 V |
| **USB koruması** | PTC sigorta, USBLC6-2SC6 (veri hattı), TSD05 (VBUS) |
| **Pil** | Arka yüzde 2 pin XH2.54 soket, TP4056 şarj devresi, MOSFET ile ters pil koruması |
| **LED** | WS2812B uyumlu RGB (GPIO21), USR (GPIO4), PWR ve CHG |
| **Buton** | RST ve BOOT (GPIO0) |
| **PCB** | 28,54 × 50,8 × 1,0 mm, 4 katman, ENIG, siyah maske. Anten dahil 57,05 mm |

### Besleme nasıl çalışır

```mermaid
flowchart LR
    USB[USB-C] --> F1[PTC sigorta] --> D4[Schottky] --> S5[5V pini]
    S5 --> D7[Schottky] --> VS[VSYS]
    F1 --> U3[TP4056 şarj] --> Q2[MOSFET geçiş]
    BAT[Li-Po] --> Q1[Ters pil koruması] --> Q2
    Q2 --> VS
    VS --> U2[TPS629210 buck] --> V3[3,3 V]
    VS --> RGB[RGB LED]
```

| Durum | `5V` pini | Pil |
|---|---|---|
| USB takılı | Çıkış, ≈ 4,5 V | Şarj olur |
| Harici 5 V bağlı | Giriş, 4,75–5,5 V | Şarj olmaz |
| Yalnız pil takılı | 0 V | Kartı besler |

`3V3` pini yalnız çıkıştır. Hesapların tamamı [POWER-ANALYSIS.md](PCB/Documentation/POWER-ANALYSIS.md) dosyasında.

## Pin haritası

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Images/pinout/5_Full_Pinout_DARK_TR.png">
  <img src="Images/pinout/1_Full_Pinout_TR.png" alt="MakerNano32 pin haritası: solda J1, sağda J2" width="100%">
</picture>

- GPIO'lar 3,3 V'tur, **5 V toleranslı değildir**.
- PWM ve I²C her GPIO'ya atanabilir.
- GPIO0, 3, 45 ve 46 açılış pinidir. GPIO45'i açılışta yüksek sürmeyin.
- GPIO11, 12, 15, 16, 17 ve 18 ADC2'dedir. Wi-Fi açıkken bu pinlerden analog okumayın.
- GPIO19 ve 20 USB'ye, GPIO21 RGB LED'e bağlıdır; başlıkta yoktur.

<details>
<summary><b>36 temasın tablosu</b></summary>

<br>

| Temas | Pin | İşlevler | Not |
|---|---|---|---|
| J1.01 | **3V3** |  | ÇIKIŞ 3,3 V |
| J1.02 | **EN** |  | Reset · aktif düşük |
| J1.03 | **GPIO4** | `RTC` `TOUCH4` `ADC1_CH3` | Kart üzerinde USR LED bağlı |
| J1.04 | **GPIO5** | `RTC` `TOUCH5` `ADC1_CH4` |  |
| J1.05 | **GPIO6** | `RTC` `TOUCH6` `ADC1_CH5` |  |
| J1.06 | **GPIO7** | `RTC` `TOUCH7` `ADC1_CH6` |  |
| J1.07 | **GPIO15** | `RTC` `ADC2_CH4` `U0RTS` `XTAL_32K_P` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.08 | **GPIO16** | `RTC` `ADC2_CH5` `U0CTS` `XTAL_32K_N` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.09 | **GPIO17** | `RTC` `ADC2_CH6` `U1TXD` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.10 | **GPIO18** | `RTC` `ADC2_CH7` `U1RXD` `CLK_OUT3` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.11 | **GPIO8** | `RTC` `TOUCH8` `ADC1_CH7` `SUBSPICS1` |  |
| J1.12 | **GPIO3** | `RTC` `TOUCH3` `ADC1_CH2` | Açılışta JTAG kaynağını seçer |
| J1.13 | **GPIO46** |  | Açılışta boş bırakın ya da DÜŞÜK tutun |
| J1.14 | **GPIO9** | `RTC` `TOUCH9` `ADC1_CH8` `FSPIHD` `SUBSPIHD` |  |
| J1.15 | **GPIO10** | `RTC` `TOUCH10` `ADC1_CH9` `FSPICS0` `FSPIIO4` `SUBSPICS0` |  |
| J1.16 | **GPIO11** | `RTC` `TOUCH11` `ADC2_CH0` `FSPID` `FSPIIO5` `SUBSPID` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.17 | **GPIO12** | `RTC` `TOUCH12` `ADC2_CH1` `FSPICLK` `FSPIIO6` `SUBSPICLK` | ADC2 · Wi-Fi açıkken analog okumayın |
| J1.18 | **GND** |  |  |
| J2.01 | **5V** |  | USB varken ÇIKIŞ ≈4,5 V · yokken GİRİŞ 4,75–5,5 V |
| J2.02 | **GND** |  |  |
| J2.03 | **GPIO43** | `U0TXD` `CLK_OUT1` | Açılışta seri log basar |
| J2.04 | **GPIO44** | `U0RXD` `CLK_OUT2` | UART0 alıcı |
| J2.05 | **GPIO1** | `RTC` `TOUCH1` `ADC1_CH0` |  |
| J2.06 | **GPIO2** | `RTC` `TOUCH2` `ADC1_CH1` |  |
| J2.07 | **GPIO42** | `MTMS` | Yalnız harici JTAG kullanırsanız meşgul |
| J2.08 | **GPIO41** | `MTDI` `CLK_OUT1` | Yalnız harici JTAG kullanırsanız meşgul |
| J2.09 | **GPIO40** | `MTDO` `CLK_OUT2` | Yalnız harici JTAG kullanırsanız meşgul |
| J2.10 | **GPIO39** | `MTCK` `CLK_OUT3` `SUBSPICS1` | Yalnız harici JTAG kullanırsanız meşgul |
| J2.11 | **GPIO38** | `FSPIWP` `SUBSPIWP` |  |
| J2.12 | **GPIO37** | `FSPIQ` `SPIDQS` `SUBSPIQ` |  |
| J2.13 | **GPIO36** | `FSPICLK` `SPIIO7` `SUBSPICLK` |  |
| J2.14 | **GPIO35** | `FSPID` `SPIIO6` `SUBSPID` |  |
| J2.15 | **GPIO0** | `RTC` | BOOT butonu · açılışta DÜŞÜK = indirme modu |
| J2.16 | **GPIO45** |  | Açılışta YÜKSEK sürmeyin (flash gerilimi) |
| J2.17 | **GPIO48** | `SPICLK_N` |  |
| J2.18 | **GPIO47** | `SPICLK_P` |  |

Makine okunur hâli: [pins.json](data/pins.json)

</details>

[Analog ve dokunmatik](Images/pinout/2_Analog_Touch_TR.png) | [Haberleşme](Images/pinout/3_Communication_TR.png) | [Hangi pini kullanmalıyım?](Images/pinout/4_Which_Pin_TR.png) | [English pinout](Images/pinout/1_Full_Pinout_EN.png)

## Kod örneği

Arduino IDE veya `arduino-cli` ile arduino-esp32 3.x çekirdeğini kurun, kart olarak **ESP32S3 Dev Module** seçin.

```cpp
void setup() {
  pinMode(4, OUTPUT);          // USR LED, aktif yüksek
}

void loop() {
  digitalWrite(4, HIGH);
  rgbLedWrite(21, 20, 0, 0);   // RGB LED: kırmızı
  delay(500);
  digitalWrite(4, LOW);
  rgbLedWrite(21, 0, 0, 20);   // RGB LED: mavi
  delay(500);
}
```

Kart USB indirme moduna geçmezse BOOT basılıyken RST'ye basıp bırakın.

<details>
<summary><b>Kart ayarları</b></summary>

<br>

| Ayar | Değer |
|---|---|
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| Flash Size | 16 MB |
| PSRAM | Disabled |
| Partition Scheme | 16M Flash (3MB APP/9.9MB FATFS) |
| CPU Frequency | 240 MHz |

</details>

<details>
<summary><b>Donanım test yazılımı</b></summary>

<br>

```powershell
arduino-cli compile --fqbn "esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=16M,PSRAM=disabled,PartitionScheme=app3M_fat9M_16MB,CPUFreq=240" PCB/Firmware/hardware-test/MakerNano32_HWTest
```

Flash, LED, buton, açılış pinleri, GPIO, Wi-Fi ve BLE için seri porttan komut alır. Ayrıntılar: [hardware-test/README.md](PCB/Firmware/hardware-test/README.md). Yazılım derlendi, kart olmadığı için henüz yüklenmedi.

</details>

## Görseller

<table>
  <tr>
    <td width="50%"><img src="assets/readme/front-and-back.jpg" alt="Kartın ön ve arka yüzü"><br><b>Ön ve arka yüz</b></td>
    <td width="50%"><img src="assets/readme/board-back.jpg" alt="Arka yüzdeki Li-Po soketi"><br><b>Li-Po soketi</b></td>
  </tr>
  <tr>
    <td><img src="assets/readme/usb-closeup.jpg" alt="USB-C soketi"><br><b>USB-C</b></td>
    <td><img src="assets/readme/rgb-closeup.jpg" alt="RGB LED ve buck regülatör"><br><b>RGB LED ve regülatör</b></td>
  </tr>
  <tr>
    <td><img src="assets/readme/layers.jpg" alt="Dört bakır katman"><br><b>Dört bakır katman</b></td>
    <td><img src="assets/readme/schematic.jpg" alt="Tek sayfa şema"><br><b>Şema</b></td>
  </tr>
</table>

Tam boy görseller [Images](Images) klasöründe. Hepsi 3B modelden veya tasarım dosyalarından üretildi.

## Üretim

| Dosya | İçerik |
|---|---|
| [PCB üretim paketi](PCB/Manufacturing/MakerNano32_rev1.2_PCB_FABRICATION.zip) | Gerber ve delik dosyaları |
| [BOM](PCB/Manufacturing/BOM) | Malzeme listesi, JLC biçimi ve satıcı listeleri |
| [CPL](PCB/Manufacturing/CPL) | Dizgi koordinatları |
| [Montaj çizimi](PCB/Manufacturing/Assembly/ASSEMBLY_rev1.2.pdf) | Parça konumları ve yönleri |
| [Üretim notları](PCB/Manufacturing/Fabrication/FAB_NOTES.md) | Yığılım, empedans, panel ve üreticiye sorulacaklar |

Sipariş ayarları: 4 katman, 1,0 mm, ENIG, siyah maske, kaplamalı yarım delik (castellated).

Sipariş vermeden önce:

1. [Üretim notlarındaki](PCB/Manufacturing/Fabrication/FAB_NOTES.md) dört soruyu üreticiye sorun.
2. Stokları kontrol edin. 29 Aralık 2026'da pil soketi (J4) Özdisan'da yoktu.
3. Parça yönlerini dizgicinin önizlemesinde karşılaştırın. J4 alt yüzdedir.

### Kendi kartınıza lehimleme

<img src="assets/readme/carrier.jpg" alt="Taşıyıcı karta lehimlenmiş MakerNano32" width="50%">

Kenar yarım delikleri sayesinde kart, başka bir PCB'ye modül gibi lehimlenebilir. Sembol, footprint ve örnek kart [CarrierBoard](PCB/CarrierBoard) klasöründe. Bu montajda pil soketi takılmaz.

## Doğrulama

| Kontrol | Sonuç |
|---|---|
| KiCad ERC | 0 ihlal |
| KiCad DRC | 0 ihlal, bağlanmamış hat yok |
| Şema ile PCB karşılaştırması | Fark yok |
| Otomatik denetim | 46 kontrolden 45'i geçti. Kalan madde J4'ün stok durumu |
| Laboratuvar testi | **Yapılmadı** |

Kayıtlar [Validation](PCB/Validation) klasöründe, özet [checks.json](PCB/Validation/checks.json) dosyasında. Prototipte yapılacak ölçümler [test planında](PCB/Documentation/PROTOTYPE-TEST-PLAN.md), açık riskler [üretime hazırlık belgesinde](PCB/Documentation/PRODUCTION-READINESS.md).

<details>
<summary><b>Denetimi yeniden çalıştırma</b></summary>

<br>

KiCad 10'un Windows'taki varsayılan kullanıcı kurulumunda:

```powershell
& "$env:LOCALAPPDATA\Programs\KiCad\10.0\bin\python.exe" PCB/tools/check_all.py
```

Yaklaşık 2-4 dakika sürer ve `PCB/Validation` klasöründeki kayıtları yeniler. `PCB/tools/build_*.py` betikleri kartı koddan yeniden kurar ve KiCad'de elle yaptığınız değişiklikleri ezer.

</details>

## Güvenli kullanım

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/charging-tr-dark.svg">
  <img src="assets/readme/charging-tr-light.svg" alt="Pil yalnız USB takılıyken, TP4056 üzerinden şarj olur" width="100%">
</picture>

- Yalnız tek hücreli 3,7 V, **koruma devreli** ve en az 400 mAh Li-Po kullanın.
- Hazır pil kablolarında artı ve eksi yönü standart değildir. Takmadan önce multimetreyle ölçün.
- Şarj yalnız USB takılıyken yapılır, hesaplanan akım ≈ 308 mA'dir.
- Şarj devresi pil sıcaklığını izlemez ve güvenlik zamanlayıcısı yoktur. Gözetimsiz şarj etmeyin, 0-45 °C dışında şarj etmeyin.
- Açma/kapama anahtarı yoktur, pil takılıyken kart çalışır.
- `5V` girişinde sigorta ve ters kutup koruması yoktur.
- `3V3` pinine dışarıdan gerilim vermeyin.

Güvenliği etkileyen bir tasarım hatası için [SECURITY.md](SECURITY.md) dosyasına bakın. Diğer hatalar için [yeni kayıt açın](https://github.com/hamzadenizyilmaz/MakerNano32/issues/new/choose).

<details>
<summary><b>Klasörler</b></summary>

<br>

| Klasör | İçerik |
|---|---|
| `PCB` | KiCad projesi |
| `PCB/Libraries` | Sembol, footprint ve 3B modeller |
| `PCB/Documentation` | Şema, pin haritası, ölçü, güç analizi, test planı |
| `PCB/Manufacturing` | Gerber, delik, BOM, CPL, montaj |
| `PCB/Mechanical` | STEP, DXF ve mekanik çizim |
| `PCB/CarrierBoard` | Taşıyıcı kart footprint'i ve örneği |
| `PCB/Firmware` | Donanım test yazılımı |
| `PCB/Validation` | ERC, DRC ve diğer denetim kayıtları |
| `PCB/Renders`, `Images` | Kart, katman, şema ve pin görselleri, sunum, video |
| `PCB/tools` | Kartı kuran ve denetleyen betikler |
| `data` | Ürün ve pin verisi (JSON) |

</details>

## Geliştiriciler

[Hamza Deniz Yılmaz](https://github.com/hamzadenizyilmaz). Sponsor: [Vega PCB](https://vegapcb.com/). [Bilhost](https://www.bilhost.com/panel/aff.php?aff=37) destekler.

[Değişiklikler](CHANGELOG.md) | [Davranış kuralları](CODE_OF_CONDUCT.md) | [Üçüncü taraf dosyalar](THIRD-PARTY.md) | [GPL-3.0 lisansı](LICENSE)
