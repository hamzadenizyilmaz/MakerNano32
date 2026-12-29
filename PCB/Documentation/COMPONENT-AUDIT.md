# Komponent denetimi – rev1.2

44 SMD + 2 başlık = 46 parça. Yeni parçaların stoğu 29.12.2026 12:10–13:10 arasında, diğerlerininki 28.12.2026 22:05–23:32 arasında satıcı sayfalarında görüldü (`source/sourcing.json`, `../Manufacturing/BOM/BOM_rev1.2.csv`). Sipariş öncesi yeniden kontrol edin.

| Ref | Parça | Kılıf | Yükseklik | değişim | Satıcı / stok | Neden bu kılıf |
|---|---|---|---|---|---|---|
| U1 | ESP32-S3-WROOM-1-N16 | modül | 3,10 mm | aynı | EKOM T30262 / 4 944 | sabit şart |
| U2 | TPS629210DRLR | SOT-583 | 0,6 mm | SOT-223 LDO → buck | EKOM T61645 / 11 291 | bacaklı, optik kontrol edilebilir; 0,5 mm adım elle lehimde dikkat ister |
| L1 | DFE252012PD-2R2M | 2,5 × 2,0 | 1,2 mm | yeni | EKOM T61641 / 9 311 | Isat > U2 akım sınırı |
| D4, D7 | DFLS240L-7 | PowerDI-123 | – | aynı | Özdisan 434954 / 57 814 | 0,5 A'de ısı için küçültülmedi |
| F1 | KMC3S110RY | 1206 | – | aynı | Özdisan 645193 / 3 370 | 60 °C'de 0,8 A tutma; 0805 seçeneğinde 0,75 A (23 °C) |
| D1 | USBLC6-2SC6 | SOT-23-6 | – | RCLAMP0504S → | EKOM T52865 / 53 239 | daha düşük kapasite ve sıkıştırma; pin uyumlu 2. kaynak RCLAMP0504S |
| D5 | TSD05DYFR | SOD-323 | 1,0 mm | yeni | EKOM T46088 / 199 993 | VBUS TVS; D1.5 SYS_5V'a alındığı için gerekli |
| J3 | USB4105-GF-A-060 | SMD + ayak | 3,31 mm | -GF-A → -060 | EKOM T31119 / 31 893 | 0,60 mm ayak 1,0 mm PCB'ye uygun |
| SW1, SW2 | B3U-1000P | 3,0 × 2,5 | 1,6 mm | PTS810 (2,5 mm) → | Özdisan 517704 / 4 896 | 0,9 mm daha alçak |
| **U3** | TP4056-42-ESOP8 | SOP-8, alt pad'li | 1,7 mm | rev1.2 yeni | Özdisan 1086530 / 14 060 | istenen SOP-8; gözle kontrol ve elle lehim kolay |
| **D8** | Inolux IN-PI55TATPRPGPB | 5050 | 1,6 mm | rev1.2 yeni | EKOM T24699 / 466 343 | WS2812B ile aynı bacak ve protokol. Worldsemi WS2812B Özdisan'da 0 adet |
| **Q1, Q2** | AO3401A | SOT-23 | – | rev1.2 yeni | EKOM T1944 / 157 997 | ters pil koruması; DMG3415U "yeni tasarım için önerilmez" olduğu için elendi |
| **J4** | KLS L-KLS1-2.50-02-RM-R | SMD, 90° | 6,0 mm | rev1.2 yeni, arka yüz | Özdisan 619213 / **0** | JST'nin kendi SMD XH'si 3 pinden başlıyor. Eş: LCSC C7429671 |
| **D6** | LTST-C190KSKT | 0603 | – | rev1.2 yeni | EKOM T23093 / 204 609 | sarı, PWR ve USR'den ayrı renk |
| D2, D3 | LTST-C190KGKT / KRKT | 0603 | – | 0805 → 0603, aynı aile | Özdisan / 34 485 ve 303 971 | |
| C1 | 10 µF 25 V X5R | 0805 | – | aynı | Özdisan / 462 276 | DC öngerilim payı için 0603'e indirilmedi |
| C2, C3 | 22 µF 6,3 V X5R | 0805 | – | aynı | Özdisan / 105 050 | aynı neden |
| C4, C8, C9 | 10 µF 10 V X5R | **0402** | – | 0805 → 0402 | Özdisan / 132 584 | pin adları arasına yalnız 0402 sığar |
| C5, C10 | 1 µF 25 V GRM155R61E105KA12D | 0402 | – | rev1.2 | EKOM T16800 / 377 363 | EN gecikmesi; SYS_5V |
| C6, C7, C11 | 100 nF 50 V CL05B104KB54PNC | 0402 | – | 0603 → 0402 | EKOM T14375 / 982 162 | ferah yerleşim |
| R1–R14 | Yageo RC0402FR %1 | 0402 | – | 0603 → 0402 | EKOM / bol | Özdisan'da 0402 değerler stoksuz; en yüksek güç 12,5 mW, sınır 62,5 mW |
| J1, J2 | DS1021-1X40SF11-B | THT 2,54 | – | aynı | Özdisan 346538 / 56 443 | |

Kaldırılan: AP7361C-33E (ısı), 0805 direnç/LED'ler. Reddedilen: LM66100 (ters akım), TLV62569 (6 V sınır), AP63203 (stok 2 adet).

Ortalama EKOM teslim süresi sayfada 7–10 iş günüdür (yurt dışı stok).
