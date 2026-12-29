# Güvenlik Politikası

MakerNano32 bir donanım projesidir. Burada güvenlik; pil, besleme, ısı ve elektriksel koruma ile test yazılımını kapsar.

## Desteklenen sürümler

| Sürüm | Düzeltme |
|---|---|
| rev1.2 | Var |
| rev1.2 öncesi | Yok |

Fiziksel prototip henüz üretilmedi ve laboratuvar testi yapılmadı. Bu dosyalarla üretilen kartı ilk kez akım sınırlı laboratuvar kaynağıyla çalıştırın. Sıra ve sınırlar [test planında](PCB/Documentation/PROTOTYPE-TEST-PLAN.md).

## Güvenlik sorunu bildirme

Yangın, aşırı ısınma, pil hasarı veya elektrik çarpması riski doğurabilecek bir hata bulursanız:

1. Kartı kullanmayı bırakın, USB'yi ve pili çıkarın.
2. Depoda **Security** sekmesinden **Report a vulnerability** düğmesine basın.
3. Formu doldurup gönderin.

Düğme görünmüyorsa ayrıntı vermeden [proje sahibiyle](https://github.com/hamzadenizyilmaz) iletişime geçin ve özel bir iletişim yolu isteyin.

Bildirimde şunlar bulunsun:

- Kart sürümü ve varsa üretici
- Besleme: USB, harici 5 V veya pil; gerilim ve akım
- İlgili parça veya hat, örneğin `U3` ya da `VSYS`
- Sorunu yeniden oluşturma adımları
- Varsa fotoğraf, ölçüm veya osiloskop görüntüsü

## Bilinen sınırlar

- Şarj devresi pil sıcaklığını izlemez ve güvenlik zamanlayıcısı yoktur.
- `5V` girişinde sigorta ve ters kutup koruması yoktur.
- Açma/kapama anahtarı yoktur.
- Ters pil koruması hesaplandı, denenmedi.

Tam liste: [PRODUCTION-READINESS.md](PCB/Documentation/PRODUCTION-READINESS.md)
