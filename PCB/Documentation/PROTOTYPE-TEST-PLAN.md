# Prototip test planı – rev1.2

**Hiçbir test yapılmadı.** Sonuç sütunu ölçüm yapıldıkça doldurulur. Yazılım: `Firmware/hardware-test`.

| No | Test | Koşul / ekipman | Kabul sınırı | Sonuç |
|---|---|---|---|---|
| T01 | Güçsüz kontrol | Multimetre, büyüteç | 5V–GND ve 3V3–GND > 1 kΩ; D1–D8, U2, U3, Q1, Q2 yönü; J4 `+` ucu Q1 savağına bağlı montaj çizimiyle aynı | YAPILMADI |
| T02 | İlk enerji | Lab kaynağı 5,0 V, 100 mA sınır, J2.01 | 3V3 = 3,25–3,34 V; akım < 80 mA | YAPILMADI |
| T03 | Boşta akım | USB, Wi-Fi kapalı | kaydedilir; < 80 mA | YAPILMADI |
| T04 | Açılış zamanlaması | Osiloskop: SYS_5V, 3V3, EN | EN, 3V3 kararlı olduktan ≥ 1 ms sonra 2,5 V'u geçer | YAPILMADI |
| T05 | USB-C iki yön | A-C ve C-C, 2 bilgisayar, 2 yön | 8/8 USB Serial/JTAG | YAPILMADI |
| T06 | BOOT/RESET, programlama | 20 ardışık yükleme, 20 soğuk açılış | 20/20, 20/20 | YAPILMADI |
| T07 | Flash | Komut `i`, `f` | 16 MB, PSRAM 0 | YAPILMADI |
| T08 | Wi-Fi TX transient | Osiloskop ucu C4 üzerinde, 20 MHz; dış yük 0 ve 145 mA | 3V3 min ≥ 3,15 V, t-t ≤ 150 mV, reset yok | YAPILMADI |
| T09 | Bluetooth yükü | BLE reklam + bağlantı | T08 sınırları | YAPILMADI |
| T10 | Besleme dalgalanması | 10, 100, 500 mA | ≤ 30 mV t-t (PWM), ≤ 60 mV (PFM) | YAPILMADI |
| T11 | Brownout | VBUS 5,0 → 3,8 V rampa, 355 mA | 4,4 V'a kadar reset yok; reset gerilimi kaydedilir | YAPILMADI |
| T12 | Regülatör sıcaklığı | 3V3 toplam 500 mA, 30 dk, 25 °C | U2 üstü ≤ 60 °C, F1 atmaz | YAPILMADI |
| T13 | Harici besleme | J2.01 = 4,75 / 5,0 / 5,5 V | T02 ve T08 sınırları | YAPILMADI |
| T14 | USB geri besleme | J2.01 = 5,25 V, USB boş; 25 °C ve 60 °C | VBUS < 0,8 V | YAPILMADI |
| T15 | Çift kaynak | USB + 5,25 V | USB'ye geri akım < 1 mA | YAPILMADI |
| T16 | Sıcak takma | USB ve 5V pinine enerjili kablo; SYS_5V tepe | SYS_5V < 15 V, U3 VCC < 8 V | YAPILMADI |
| T17 | 3V3 kısa devre | 1 s, akım sınırlı kaynak | duman yok, sonra normal açılış | YAPILMADI |
| T18 | GPIO loopback | Jig, komut `g` | 26/26 | YAPILMADI |
| T19 | 31 GPIO + strapping | Komut `s`, `l`, `b` | 31/31; GPIO0=1, 45=0, 46=0 | YAPILMADI |
| T20 | Anten A/B | Aynı noktada DevKitC-1 ile; başlıklı ve başlıksız | medyan RSSI farkı ≤ 6 dB | YAPILMADI |
| T21 | Sürekli çalışma | Wi-Fi trafiği 72 saat | reset 0 | YAPILMADI |
| T22 | Yarım delik ve taşıyıcı | Büyüteç, 36 hat süreklilik | 36/36 ıslanma, < 1 Ω | YAPILMADI |
| T23 | USB-C mekanik | 100 takma; 1,0 mm PCB ve 0,60 mm ayak | çatlak yok, veri kesintisi yok | YAPILMADI |
| T25 | Şarj | Koruma devreli ≥ 400 mAh Li-Po, 25 °C, gözetimli | akım 0,27–0,34 A; bitiş 4,14–4,26 V; CHG söner | YAPILMADI |
| T26 | Ters pil | Pil yerine akım sınırlı kaynak (3,7 V, 50 mA) ters; USB yok, sonra var | USB yokken < 1 mA; USB varken ≤ 60 mA; ısınma yok | YAPILMADI |
| T27 | Zayıf USB'de şarj | VBUS 5,0 → 4,5 V, kart boşta | kart reset atmaz; şarj akımı her adımda kaydedilir | YAPILMADI |
| T28 | USB çıkar/tak, pil takılı | Wi-Fi trafiği, 20 tekrar; osiloskop 3V3 | 3V3 ≥ 3,0 V, reset 0 | YAPILMADI |
| T29 | Pilsiz çalışma | USB, pil yok | T08 ve T10 sınırları; CHG davranışı kaydedilir | YAPILMADI |
| T30 | U3 sıcaklığı | boş pil şarjı, 25 °C | U3 üstü ≤ 70 °C | YAPILMADI |
| T31 | RGB | GPIO21; USB, 5,5 V harici, 3,5 V pil | üç renk doğru, yanlış yanma yok | YAPILMADI |
| T24 | ESD ön kontrol | Laboratuvar, IEC 61000-4-2 | sınır laboratuvarla belirlenir | YAPILMADI |
