<p align="center">
  <a href="https://vegapcb.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/vega-pcb-dark.png"><img src="assets/readme/vega-pcb-light.png" alt="Vega PCB" height="64"></picture></a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.bilhost.com/panel/aff.php?aff=37"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/bilhost-dark.svg"><img src="assets/readme/bilhost-light.svg" alt="Bilhost" height="64"></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/header-en-dark.svg">
  <img src="assets/readme/header-en-light.svg" alt="MakerNano32: USB-C, power, ESP32-S3, 31 GPIO, RGB LED, Li-Po and 4 layers" width="100%">
</picture>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/revision-rev1.2-0052cc" alt="Revision rev1.2"></a>
  <img src="https://img.shields.io/badge/KiCad-10-0052cc" alt="KiCad 10">
  <img src="https://img.shields.io/badge/PCB-4%20layers-0052cc" alt="4-layer PCB">
  <img src="https://img.shields.io/badge/status-awaiting%20prototype-e8572e" alt="Status: awaiting prototype">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-0052cc" alt="GPL-3.0"></a>
</p>

<p align="center"><a href="README.md">Türkçe</a> | <b>English</b></p>

<p align="center">
  <a href="https://makernano.hamzadenizyilmaz.com.tr/"><b>Website</b></a> |
  <a href="https://youtu.be/R8BrM6lRWzs"><b>Video</b></a> |
  <a href="#getting-started">Getting started</a> |
  <a href="#features">Features</a> |
  <a href="#pinout">Pinout</a> |
  <a href="#code-example">Code example</a> |
  <a href="#manufacturing">Manufacturing</a> |
  <a href="#safe-use">Safe use</a>
</p>

A development board built around the ESP32-S3-WROOM-1-N16 module. This repository holds the schematic, the 4-layer PCB, production files, 3D models, test firmware and check records.

> [!IMPORTANT]
> The design is complete, but no physical prototype has been built yet. Temperature, current and charging values are calculated, not measured. The board images are 3D models.

## Overview

<a href="https://youtu.be/R8BrM6lRWzs"><img src="assets/readme/intro.gif" alt="Front and back of the board, RGB LED, USB-C, Li-Po connector and pinout" width="100%"></a>

**[Watch the video on YouTube](https://youtu.be/R8BrM6lRWzs)** (44 seconds, in Turkish) | [Download the silent version](Images/video/MakerNano32_intro_TR.mp4) (MP4, 37 seconds)

## Getting started

You need [KiCad 10](https://www.kicad.org/download/) to open the project.

```powershell
git clone https://github.com/hamzadenizyilmaz/MakerNano32.git
cd MakerNano32
start PCB/MakerNano32.kicad_pro
```

Symbols, footprints and 3D models are included, so there are no extra libraries to install. The text on the board uses Bahnschrift, a font that ships with Windows. Without it KiCad draws the text differently; use the Gerber files in this repository for production.

| Looking for | File |
|---|---|
| Schematic | [SCHEMATIC.pdf](PCB/Documentation/SCHEMATIC.pdf) |
| Pinout | [1_Full_Pinout_EN.pdf](Images/pinout/1_Full_Pinout_EN.pdf) |
| Dimensions | [PCB-DIMENSIONS.pdf](PCB/Documentation/PCB-DIMENSIONS.pdf) |
| Fabrication package | [MakerNano32_rev1.2_PCB_FABRICATION.zip](PCB/Manufacturing/MakerNano32_rev1.2_PCB_FABRICATION.zip) |
| 3D model (STEP) | [With headers](PCB/Mechanical/STEP/MakerNano32_rev1.2_with_headers.step), [without headers](PCB/Mechanical/STEP/MakerNano32_rev1.2_no_headers.step) |
| Presentation | [English](Images/presentation/MakerNano32_presentation_EN.pdf), [Türkçe](Images/presentation/MakerNano32_presentation_TR.pdf) |

The documents under `PCB` are written in Turkish.

## Features

| Part | Details |
|---|---|
| **Module** | ESP32-S3-WROOM-1-N16, dual-core 240 MHz, 16 MB flash, no PSRAM |
| **Wireless** | Wi-Fi 802.11 b/g/n 2.4 GHz, Bluetooth 5 (LE) |
| **Connections** | 36 contacts, 31 GPIO. 2 × 18 pin headers and 36 castellated edge holes |
| **USB** | One USB-C port with built-in USB Serial/JTAG. No separate UART bridge |
| **Power** | TPS629210 buck, 3.3 V |
| **USB protection** | PTC fuse, USBLC6-2SC6 (data lines), TSD05 (VBUS) |
| **Battery** | 2-pin XH2.54 connector on the back, TP4056 charger, MOSFET reverse-battery protection |
| **LEDs** | WS2812B-compatible RGB (GPIO21), USR (GPIO4), PWR and CHG |
| **Buttons** | RST and BOOT (GPIO0) |
| **PCB** | 28.54 × 50.8 × 1.0 mm, 4 layers, ENIG, black solder mask. 57.05 mm including the antenna |

### How power works

```mermaid
flowchart LR
    USB[USB-C] --> F1[PTC fuse] --> D4[Schottky] --> S5[5V pin]
    S5 --> D7[Schottky] --> VS[VSYS]
    F1 --> U3[TP4056 charger] --> Q2[MOSFET switch]
    BAT[Li-Po] --> Q1[Reverse-battery protection] --> Q2
    Q2 --> VS
    VS --> U2[TPS629210 buck] --> V3[3.3 V]
    VS --> RGB[RGB LED]
```

| Condition | `5V` pin | Battery |
|---|---|---|
| USB connected | Output, ≈ 4.5 V | Charges |
| External 5 V connected | Input, 4.75–5.5 V | Does not charge |
| Battery only | 0 V | Powers the board |

The `3V3` pin is output only. All calculations are in [POWER-ANALYSIS.md](PCB/Documentation/POWER-ANALYSIS.md).

## Pinout

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Images/pinout/5_Full_Pinout_DARK_EN.png">
  <img src="Images/pinout/1_Full_Pinout_EN.png" alt="MakerNano32 pinout: J1 on the left, J2 on the right" width="100%">
</picture>

- GPIOs run at 3.3 V and are **not 5 V tolerant**.
- PWM and I²C can be assigned to any GPIO.
- GPIO0, 3, 45 and 46 are strapping pins. Do not drive GPIO45 high at boot.
- GPIO11, 12, 15, 16, 17 and 18 are on ADC2. Do not take analog readings from them while Wi-Fi is on.
- GPIO19 and 20 go to USB and GPIO21 to the RGB LED; they are not on the headers.

<details>
<summary><b>Table of all 36 contacts</b></summary>

<br>

| Contact | Pin | Functions | Note |
|---|---|---|---|
| J1.01 | **3V3** |  | 3.3 V OUTPUT |
| J1.02 | **EN** |  | Reset · active low |
| J1.03 | **GPIO4** | `RTC` `TOUCH4` `ADC1_CH3` | On-board USR LED |
| J1.04 | **GPIO5** | `RTC` `TOUCH5` `ADC1_CH4` |  |
| J1.05 | **GPIO6** | `RTC` `TOUCH6` `ADC1_CH5` |  |
| J1.06 | **GPIO7** | `RTC` `TOUCH7` `ADC1_CH6` |  |
| J1.07 | **GPIO15** | `RTC` `ADC2_CH4` `U0RTS` `XTAL_32K_P` | ADC2 · no analog reads with Wi-Fi on |
| J1.08 | **GPIO16** | `RTC` `ADC2_CH5` `U0CTS` `XTAL_32K_N` | ADC2 · no analog reads with Wi-Fi on |
| J1.09 | **GPIO17** | `RTC` `ADC2_CH6` `U1TXD` | ADC2 · no analog reads with Wi-Fi on |
| J1.10 | **GPIO18** | `RTC` `ADC2_CH7` `U1RXD` `CLK_OUT3` | ADC2 · no analog reads with Wi-Fi on |
| J1.11 | **GPIO8** | `RTC` `TOUCH8` `ADC1_CH7` `SUBSPICS1` |  |
| J1.12 | **GPIO3** | `RTC` `TOUCH3` `ADC1_CH2` | Selects JTAG source at boot |
| J1.13 | **GPIO46** |  | Leave open or LOW at boot |
| J1.14 | **GPIO9** | `RTC` `TOUCH9` `ADC1_CH8` `FSPIHD` `SUBSPIHD` |  |
| J1.15 | **GPIO10** | `RTC` `TOUCH10` `ADC1_CH9` `FSPICS0` `FSPIIO4` `SUBSPICS0` |  |
| J1.16 | **GPIO11** | `RTC` `TOUCH11` `ADC2_CH0` `FSPID` `FSPIIO5` `SUBSPID` | ADC2 · no analog reads with Wi-Fi on |
| J1.17 | **GPIO12** | `RTC` `TOUCH12` `ADC2_CH1` `FSPICLK` `FSPIIO6` `SUBSPICLK` | ADC2 · no analog reads with Wi-Fi on |
| J1.18 | **GND** |  |  |
| J2.01 | **5V** |  | OUTPUT ≈4.5 V on USB · otherwise INPUT 4.75–5.5 V |
| J2.02 | **GND** |  |  |
| J2.03 | **GPIO43** | `U0TXD` `CLK_OUT1` | Prints boot log |
| J2.04 | **GPIO44** | `U0RXD` `CLK_OUT2` | UART0 receive |
| J2.05 | **GPIO1** | `RTC` `TOUCH1` `ADC1_CH0` |  |
| J2.06 | **GPIO2** | `RTC` `TOUCH2` `ADC1_CH1` |  |
| J2.07 | **GPIO42** | `MTMS` | Busy only with an external JTAG probe |
| J2.08 | **GPIO41** | `MTDI` `CLK_OUT1` | Busy only with an external JTAG probe |
| J2.09 | **GPIO40** | `MTDO` `CLK_OUT2` | Busy only with an external JTAG probe |
| J2.10 | **GPIO39** | `MTCK` `CLK_OUT3` `SUBSPICS1` | Busy only with an external JTAG probe |
| J2.11 | **GPIO38** | `FSPIWP` `SUBSPIWP` |  |
| J2.12 | **GPIO37** | `FSPIQ` `SPIDQS` `SUBSPIQ` |  |
| J2.13 | **GPIO36** | `FSPICLK` `SPIIO7` `SUBSPICLK` |  |
| J2.14 | **GPIO35** | `FSPID` `SPIIO6` `SUBSPID` |  |
| J2.15 | **GPIO0** | `RTC` | BOOT button · LOW at boot = download mode |
| J2.16 | **GPIO45** |  | Do not drive HIGH at boot (flash voltage) |
| J2.17 | **GPIO48** | `SPICLK_N` |  |
| J2.18 | **GPIO47** | `SPICLK_P` |  |

Machine-readable version: [pins.json](data/pins.json)

</details>

[Analog and touch](Images/pinout/2_Analog_Touch_EN.png) | [Communication](Images/pinout/3_Communication_EN.png) | [Which pin should I use?](Images/pinout/4_Which_Pin_EN.png)

## Code example

Install the arduino-esp32 3.x core with the Arduino IDE or `arduino-cli`, then select **ESP32S3 Dev Module** as the board.

```cpp
void setup() {
  pinMode(4, OUTPUT);          // USR LED, active high
}

void loop() {
  digitalWrite(4, HIGH);
  rgbLedWrite(21, 20, 0, 0);   // RGB LED: red
  delay(500);
  digitalWrite(4, LOW);
  rgbLedWrite(21, 0, 0, 20);   // RGB LED: blue
  delay(500);
}
```

If the board does not enter USB download mode, hold BOOT, then press and release RST.

<details>
<summary><b>Board settings</b></summary>

<br>

| Setting | Value |
|---|---|
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| Flash Size | 16 MB |
| PSRAM | Disabled |
| Partition Scheme | 16M Flash (3MB APP/9.9MB FATFS) |
| CPU Frequency | 240 MHz |

</details>

<details>
<summary><b>Hardware test firmware</b></summary>

<br>

```powershell
arduino-cli compile --fqbn "esp32:esp32:esp32s3:USBMode=hwcdc,CDCOnBoot=cdc,FlashSize=16M,PSRAM=disabled,PartitionScheme=app3M_fat9M_16MB,CPUFreq=240" PCB/Firmware/hardware-test/MakerNano32_HWTest
```

It takes serial commands for the flash, LEDs, button, strapping pins, GPIO, Wi-Fi and BLE. Details: [hardware-test/README.md](PCB/Firmware/hardware-test/README.md). The firmware compiles, but it has not been loaded because there is no board yet.

</details>

## Images

<table>
  <tr>
    <td width="50%"><img src="assets/readme/front-and-back.jpg" alt="Front and back of the board"><br><b>Front and back</b></td>
    <td width="50%"><img src="assets/readme/board-back.jpg" alt="Li-Po connector on the back"><br><b>Li-Po connector</b></td>
  </tr>
  <tr>
    <td><img src="assets/readme/usb-closeup.jpg" alt="USB-C port"><br><b>USB-C</b></td>
    <td><img src="assets/readme/rgb-closeup.jpg" alt="RGB LED and buck regulator"><br><b>RGB LED and regulator</b></td>
  </tr>
  <tr>
    <td><img src="assets/readme/layers.jpg" alt="Four copper layers"><br><b>Four copper layers</b></td>
    <td><img src="assets/readme/schematic.jpg" alt="Single-page schematic"><br><b>Schematic</b></td>
  </tr>
</table>

Full-size images are in the [Images](Images) folder. All of them were made from the 3D model or the design files.

## Manufacturing

| File | Contents |
|---|---|
| [PCB fabrication package](PCB/Manufacturing/MakerNano32_rev1.2_PCB_FABRICATION.zip) | Gerber and drill files |
| [BOM](PCB/Manufacturing/BOM) | Bill of materials, JLC format and supplier lists |
| [CPL](PCB/Manufacturing/CPL) | Placement coordinates |
| [Assembly drawing](PCB/Manufacturing/Assembly/ASSEMBLY_rev1.2.pdf) | Part positions and orientation |
| [Fabrication notes](PCB/Manufacturing/Fabrication/FAB_NOTES.md) | Stackup, impedance, panel and questions for the manufacturer |

Order settings: 4 layers, 1.0 mm, ENIG, black solder mask, castellated holes.

Before you order:

1. Ask the manufacturer the four questions in the [fabrication notes](PCB/Manufacturing/Fabrication/FAB_NOTES.md).
2. Check part stock. On 29 December 2026 the battery connector (J4) was out of stock at Özdisan.
3. Compare part orientation in the assembler's preview. J4 is on the bottom side.

### Soldering it to your own board

<img src="assets/readme/carrier.jpg" alt="MakerNano32 soldered to a carrier board" width="50%">

The castellated edge holes let you solder the board onto another PCB like a module. The symbol, footprint and an example board are in [CarrierBoard](PCB/CarrierBoard). The battery connector is left off in this case.

## Verification

| Check | Result |
|---|---|
| KiCad ERC | 0 violations |
| KiCad DRC | 0 violations, no unconnected nets |
| Schematic versus PCB | No differences |
| Automated checks | 45 of 46 passed. The remaining item is J4 stock |
| Lab testing | **Not done** |

Records are in [Validation](PCB/Validation), with a summary in [checks.json](PCB/Validation/checks.json). Planned measurements are in the [prototype test plan](PCB/Documentation/PROTOTYPE-TEST-PLAN.md) and open risks in the [production readiness document](PCB/Documentation/PRODUCTION-READINESS.md).

<details>
<summary><b>Running the checks again</b></summary>

<br>

With the default per-user KiCad 10 installation on Windows:

```powershell
& "$env:LOCALAPPDATA\Programs\KiCad\10.0\bin\python.exe" PCB/tools/check_all.py
```

It takes about 2-4 minutes and refreshes the records in `PCB/Validation`. The `PCB/tools/build_*.py` scripts rebuild the board from code and overwrite changes you made by hand in KiCad.

</details>

## Safe use

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/charging-en-dark.svg">
  <img src="assets/readme/charging-en-light.svg" alt="The battery charges through the TP4056 only while USB is connected" width="100%">
</picture>

- Use only a single-cell 3.7 V Li-Po of at least 400 mAh with a **protection circuit**.
- Polarity is not standard on ready-made battery cables. Measure with a multimeter before connecting.
- The battery charges only while USB is connected, at a calculated ≈ 308 mA.
- The charger does not monitor battery temperature and has no safety timer. Do not charge unattended or outside 0-45 °C.
- There is no power switch; the board runs whenever a battery is connected.
- The `5V` input has no fuse or reverse-polarity protection.
- Do not feed external voltage into the `3V3` pin.

For a design fault that affects safety, see [SECURITY.md](SECURITY.md). For anything else, [open an issue](https://github.com/hamzadenizyilmaz/MakerNano32/issues/new/choose).

<details>
<summary><b>Folders</b></summary>

<br>

| Folder | Contents |
|---|---|
| `PCB` | KiCad project |
| `PCB/Libraries` | Symbols, footprints and 3D models |
| `PCB/Documentation` | Schematic, pinout, dimensions, power analysis, test plan |
| `PCB/Manufacturing` | Gerber, drill, BOM, CPL, assembly |
| `PCB/Mechanical` | STEP, DXF and mechanical drawing |
| `PCB/CarrierBoard` | Carrier board footprint and example |
| `PCB/Firmware` | Hardware test firmware |
| `PCB/Validation` | ERC, DRC and other check records |
| `PCB/Renders`, `Images` | Board, layer, schematic and pinout images, presentation, video |
| `PCB/tools` | Scripts that build and check the board |
| `data` | Product and pin data (JSON) |

</details>

## Credits

[Hamza Deniz Yılmaz](https://github.com/hamzadenizyilmaz). Sponsor: [Vega PCB](https://vegapcb.com/). Supported by [Bilhost](https://www.bilhost.com/panel/aff.php?aff=37).

[Changelog](CHANGELOG.md) | [Code of conduct](CODE_OF_CONDUCT.md) | [Third-party files](THIRD-PARTY.md) | [GPL-3.0 license](LICENSE)
