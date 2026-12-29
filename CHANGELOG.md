# Değişiklikler

## rev1.2 (29 Aralık 2026)

Tasarım tamamlandı, üretim dosyaları hazırlandı. Fiziksel prototip henüz üretilmedi.

- Kart ölçüsü 28,54 × 50,8 mm, başlık sıraları arası 25,40 mm oldu.
- GPIO21'e bağlı, WS2812B uyumlu RGB LED eklendi.
- Arka yüze Li-Po soketi eklendi. TP4056 şarj devresi ve ters pil koruması eklendi.
- Sinyal izleri arka yüzden üçüncü katmana alındı.
- Pin adları kartın iki yüzüne yazıldı.
- RST ve BOOT butonları modülün altına, yan yana taşındı.

## rev0.5

- Regülatör LDO'dan TPS629210 buck'a geçti. 500 mA yük ve 40 °C ortamda hesaplanan iç sıcaklık ≈ 134 °C'den ≈ 53 °C'ye indi.
- Kart 26,0 × 46,4 mm'ye küçüldü, kalınlık 1,0 mm oldu.
- VBUS için TVS diyot eklendi.

## rev0.4

- 34,3 × 49,0 mm, 1,6 mm kalınlığında, LDO regülatörlü sürüm.

Sürümlerin ayrıntılı karşılaştırması: [REDESIGN-COMPARISON.md](PCB/Documentation/REDESIGN-COMPARISON.md)
