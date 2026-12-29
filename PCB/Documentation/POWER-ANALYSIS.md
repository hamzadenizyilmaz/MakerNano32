# Güç analizi – rev1.2

Durum: **HESAP**. Hiçbir değer kart üzerinde ölçülmedi. Kaynak: `tools/calc.py`, tam çıktı: `../Validation/Thermal/calculation_output.txt`.

## Mimari

```
USB VBUS → F1 (PTC) → VBUS_F → D4 → SYS_5V (J2.01) → D7 → VSYS → U2 (TPS629210 buck) → +3V3
                         │                                  ↑
                         └→ U3 (TP4056) → VBAT ── Q2 ───────┘        VSYS → D8 (RGB)
                                           ↑
                              J4 Li-Po → Q1 (ters pil)
```

| Durum | J2.01 `5V` | VSYS | Pil |
|---|---|---|---|
| USB | çıkış ≈ 4,5 V | ≈ 4,1 V | şarj olur, Q2 kapalı |
| Harici 5 V (4,75–5,5 V) | giriş | ≈ 4,3–5,1 V | şarj **olmaz**, Q2 kapalı |
| Yalnız pil | 0 V | pil − küçük düşüm | Q2 iletimde |

Q2'nin geçidi SYS_5V'tur; 5 V gelince pil ayrılır, gidince R11 (10 k) geçidi indirir. Geçiş anında Q2'nin gövde diyodu akımı taşır.

## Şarj: TP4056-42-ESOP8

İstenen SOP-8 kılıfta, Özdisan'da 14 060 adet (29.12.2026).

| Ayar | Değer |
|---|---|
| R12 = 3,9 k | 1200 / 3,9 k = **308 mA**. Başka akım için R = 1200 / I |
| Pil < 2,9 V | ≈ 40 mA ön şarj |
| Bitiş | ≈ 31 mA, 4,137–4,263 V |
| TEMP = GND | pil sıcaklığı **izlenmez** |
| CE = SYS_5V | 5 V varken açık |
| Güvenlik zamanlayıcısı | **yok** (önceki aday BQ24073'te vardı) |

1000 mAh ≈ 3,6 saat, 2000 mAh ≈ 7,3 saat. U3, D4'ten önce beslendiği için VBUS 4,5 V'ta da şarj eder. Mutlak VCC sınırı 8 V'tur; D5 24 A'de 11,5 V'a kadar izin verdiğinden sıcak takma tepesi ölçülmelidir (T16).

## USB, en kötü bileşenler, pil yok

| USB VBUS | 3V3 yükü | VSYS | Modül pad'i | Sonuç |
|---|---|---|---|---|
| 5,00 V | 500 mA | 4,05 V | 3,247 V | uygun |
| 4,75 V | 750 mA | 3,70 V | 3,242 V | uygun, USB 500 mA üstü |
| 4,40 V | 355 mA | 3,48 V | 3,250 V | uygun |
| 4,40 V | 500 mA | 3,43 V | 3,187 V | regülasyon dışı, ≥ 3,0 V |
| 4,00 V | 355 mA | 3,08 V | **2,906 V** | **yetersiz** |

İkinci diyot (D7) rev0.5'e göre ≈ 0,4 V pay götürür: rev0.5 4,0 V'ta çalışıyordu, rev1.2 USB'de ≈ 4,3 V ister. Şarj ederken 355 mA RF tepesinde USB akımı ≈ 0,61 A'dir.

## Pilden çalışma

| Pil | 3V3 yükü | Modül pad'i |
|---|---|---|
| 3,7 V | 500 mA | 3,247 V |
| 3,5 V | 355 mA | 3,250 V |
| 3,4 V | 355 mA | 3,163 V |
| 3,3 V | 355 mA | 3,063 V |
| 3,3 V | 500 mA | **2,966 V – yetersiz** |

U2 2,6–2,82 V'ta kapanır; bu pil korumasının yerini tutmaz. Boşta PWR LED ≈ 1,3 mA ve RGB ≈ 1 mA çeker.

## Ters pil

USB yokken Q1'in kanalı ve gövde diyodu kapalıdır. USB varken U3'ün ön şarj akımı (≈ 40 mA) Q1 üzerinden pile akabilir, Q1 kaybı ≈ 0,2 W. T26'da sınırlı akımla denenmelidir.

## RGB (D8)

VSYS'ten beslenir. VIH, VDD'nin ≈ %68'idir: 4,1 V'ta 2,8 V, 5,5 V harici girişte ≈ 3,45 V. **Harici giriş 5,2 V'un üzerindeyken 3,3 V mantık sınırda kalır.** Üretici VDD alt sınırı 3,5 V'tur.

## Isı (Ta 40 °C)

U3 boş pilde 0,58 W, ≈ 75 °C (60 °C/W varsayım). U2 500 mA'de ≈ 53 °C. D7 ≈ 0,18 W.

## Diğer

- C8 (10 µF 0402, 10 V) + C1 (10 µF, iki diyot arkası): USB'ye bakan etkin kapasite ≈ 10 µF, USB sınırındadır.
- C4 bilinçli sapma: Espressif modül yanında 22 µF + 100 nF önerir, burada 10 µF 0402 vardır (T08).
- D1.5 SYS_5V'a bağlıdır, VBUS'u D5 korur, R9 D4 kaçağını boşaltır. R9 yüzünden kart USB askı akımına uyumlu değildir.
- 5V girişinde sigorta ve ters kutup koruması yoktur. 3V3'e dışarıdan gerilim, güçsüz kartta GPIO sürme ve çok hücreli pil desteklenmez.
