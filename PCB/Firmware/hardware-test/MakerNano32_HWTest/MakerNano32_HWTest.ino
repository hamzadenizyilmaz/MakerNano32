// MakerNano32 rev1.2 donanim dogrulama yazilimi. USB Serial/JTAG konsolu, 115200.
// Acilista hicbir baslik pini surulmez; testler tek harfli komutla baslar.
#include <WiFi.h>
#include <BLEDevice.h>
#include <esp_flash.h>
#include <esp_partition.h>
#include <esp_system.h>
#include <esp_mac.h>
#include "board_pins.h"
// Derleme guvenceleri: yanlis hedef veya UART0 konsolu ile bu yazilim derlenmez
#if !CONFIG_IDF_TARGET_ESP32S3
#error "Hedef esp32s3 olmali"
#endif
#if !(defined(ARDUINO_USB_MODE) && ARDUINO_USB_MODE == 1 && defined(ARDUINO_USB_CDC_ON_BOOT) && ARDUINO_USB_CDC_ON_BOOT == 1)
#error "Konsol yerlesik USB Serial/JTAG olmali: USBMode=hwcdc, CDCOnBoot=cdc"
#endif
#define FW_REV "hwtest-1.1 / kart MakerNano32 rev1.2"
static const uint32_t FLASH_BEKLENEN = 16UL * 1024 * 1024;

static const char *resetNedeni(esp_reset_reason_t r) {
  switch (r) {
    case ESP_RST_POWERON: return "POWERON"; case ESP_RST_EXT: return "EXT"; case ESP_RST_SW: return "SW";
    case ESP_RST_PANIC: return "PANIC"; case ESP_RST_INT_WDT: return "INT_WDT"; case ESP_RST_TASK_WDT: return "TASK_WDT";
    case ESP_RST_BROWNOUT: return "BROWNOUT"; case ESP_RST_USB: return "USB"; default: return "DIGER";
  }
}
static void sonuc(const char *ad, bool ok) { Serial.printf("[%s] %s\n", ok ? "GECTI" : "KALDI", ad); }

static void bilgi() {
  Serial.printf("\n== %s ==\ncip %s rev %d, cekirdek %d, %lu MHz\n", FW_REV, ESP.getChipModel(), ESP.getChipRevision(), ESP.getChipCores(), (unsigned long)getCpuFrequencyMhz());
  Serial.printf("reset nedeni: %s\n", resetNedeni(esp_reset_reason()));
  uint32_t boyut = 0; esp_err_t e = esp_flash_get_physical_size(NULL, &boyut);
  Serial.printf("fiziksel flash: %lu bayt\n", (unsigned long)boyut);
  sonuc("flash 16 MB", e == ESP_OK && boyut == FLASH_BEKLENEN);
  Serial.println("konsol: USB Serial/JTAG (GPIO19/20)");
#if defined(BOARD_HAS_PSRAM)
  Serial.printf("PSRAM: %lu bayt, kip: %s\n", (unsigned long)ESP.getPsramSize(),
#if CONFIG_SPIRAM_MODE_OCT
                "OCTAL (bu karta uygun degil: GPIO35/36/37)");
  sonuc("PSRAM Quad", false);
#else
                "QUAD");
  sonuc("PSRAM 2 MB Quad (N16R2)", ESP.getPsramSize() >= 2000000UL && ESP.getPsramSize() <= 2097152UL);
#endif
#else
  sonuc("PSRAM yok (N16 derlemesi)", ESP.getPsramSize() == 0);
#endif
  Serial.printf("bos yigin: %lu\n", (unsigned long)ESP.getFreeHeap());
}
// Yalniz FAT veri bolumunun son 4 KB'inda silme/yazma/okuma; uygulama ve NVS alanina dokunmaz.
static void flashTesti() {
  const esp_partition_t *p = esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_FAT, NULL);
  if (!p) { sonuc("flash R/W (veri bolumu yok)", false); return; }
  static uint8_t a[4096], b[4096]; size_t o = p->size - 4096; bool ok = true;
  for (int i = 0; i < 4096; i++) a[i] = (uint8_t)(i * 31 + 7);
  ok &= esp_partition_erase_range(p, o, 4096) == ESP_OK;
  ok &= esp_partition_write(p, o, a, 4096) == ESP_OK;
  ok &= esp_partition_read(p, o, b, 4096) == ESP_OK && memcmp(a, b, 4096) == 0;
  sonuc("flash 4 KB sil/yaz/oku", ok);
}
// PSRAM veri testi: ayrilabilen en buyuk blok, adres deseni
static void psramTesti() {
  size_t n = heap_caps_get_largest_free_block(MALLOC_CAP_SPIRAM) & ~3u;
  if (!n) { Serial.println("PSRAM yok veya kapali: test atlandi"); return; }
  volatile uint32_t *a = (uint32_t *)heap_caps_malloc(n, MALLOC_CAP_SPIRAM); if (!a) { sonuc("PSRAM ayirma", false); return; }
  size_t w = n / 4, hata = 0; for (size_t i = 0; i < w; i++) a[i] = i * 2654435761UL; for (size_t i = 0; i < w; i++) if (a[i] != (uint32_t)(i * 2654435761UL)) hata++;
  heap_caps_free((void *)a); Serial.printf("PSRAM %u bayt, hata %u\n", (unsigned)n, (unsigned)hata); sonuc("PSRAM desen", hata == 0);
}
static void ledTesti() {
  Serial.println("USR LED 6 kez yanip sonmeli (gozle dogrula)");
  pinMode(PIN_LED_USER, OUTPUT);
  for (int i = 0; i < 12; i++) { digitalWrite(PIN_LED_USER, !(i & 1)); delay(200); }
  pinMode(PIN_LED_USER, INPUT);
}
static void bootTesti() {
  Serial.println("10 sn icinde BOOT'a basip birak"); pinMode(PIN_BOOT, INPUT);
  bool bosta = digitalRead(PIN_BOOT), basildi = false, birakildi = false; uint32_t t = millis();
  while (millis() - t < 10000 && !birakildi) { bool v = digitalRead(PIN_BOOT); if (!v) basildi = true; else if (basildi) { delay(20); birakildi = digitalRead(PIN_BOOT); } delay(2); }
  sonuc("BOOT butonu", bosta && basildi && birakildi);
}
// pinMode CAGRILMAZ: reset sonrasi varsayilan giris + ic cekme (45/46 asagi) korunur, yoksa pin bosta kalir
static void strapOku() { for (uint8_t p : STRAP_PINS) Serial.printf("GPIO%u (strapping) = %d\n", p, digitalRead(p)); }
static bool yon(uint8_t cikis, uint8_t giris) {
  bool ok = true; pinMode(giris, INPUT_PULLDOWN); pinMode(cikis, OUTPUT);
  digitalWrite(cikis, HIGH); delay(2); ok &= digitalRead(giris) == HIGH;
  pinMode(giris, INPUT_PULLUP); digitalWrite(cikis, LOW); delay(2); ok &= digitalRead(giris) == LOW;
  pinMode(cikis, INPUT); pinMode(giris, INPUT); return ok;
}
static void loopback() {
  Serial.println("Jig takili olmali; basliklarda baska cihaz OLMAMALI. Devam icin 'E' gonder.");
  uint32_t t = millis(); while (!Serial.available() && millis() - t < 15000) delay(10);
  if (Serial.read() != 'E') { Serial.println("iptal"); return; }
  int kalan = 0;
  for (auto &c : LOOP_PAIRS) { bool a = yon(c[0], c[1]), b = yon(c[1], c[0]); if (!(a && b)) kalan++; Serial.printf("GPIO%u <-> GPIO%u : %s\n", c[0], c[1], a && b ? "GECTI" : "KALDI"); }
  // komsu cift kisa devresi: bir cift surulurken digerleri dusuk kalmali
  int kisa = 0;
  for (auto &c : LOOP_PAIRS) {
    for (auto &d : LOOP_PAIRS) if (d[0] != c[0]) { pinMode(d[0], INPUT_PULLDOWN); pinMode(d[1], INPUT_PULLDOWN); }
    pinMode(c[1], INPUT); pinMode(c[0], OUTPUT); digitalWrite(c[0], HIGH); delay(2);
    for (auto &d : LOOP_PAIRS) if (d[0] != c[0] && (digitalRead(d[0]) || digitalRead(d[1]))) { kisa++; Serial.printf("KISA? GPIO%u cifti -> GPIO%u cifti\n", c[0], d[0]); }
    pinMode(c[0], INPUT);
  }
  sonuc("GPIO loopback (26 pin)", kalan == 0); sonuc("ciftler arasi kisa devre yok", kisa == 0);
}
static void wifiTesti() {
  WiFi.mode(WIFI_STA); int n = WiFi.scanNetworks();
  int iyi = -127; for (int i = 0; i < n; i++) iyi = max(iyi, (int)WiFi.RSSI(i));
  Serial.printf("Wi-Fi ag sayisi %d, en guclu RSSI %d dBm\n", n, iyi); sonuc("Wi-Fi tarama", n > 0); WiFi.scanDelete(); WiFi.mode(WIFI_OFF);
}
static void bleTesti() {
  BLEDevice::init("MakerNano32"); BLEScan *s = BLEDevice::getScan(); s->setActiveScan(true);
  BLEScanResults *r = s->start(5, false); int n = r ? r->getCount() : 0;
  Serial.printf("BLE cihaz sayisi %d\n", n); sonuc("BLE tarama", n > 0); s->clearResults(); BLEDevice::deinit(false);
}
// 3V3 rayinda osiloskopla olcum icin: acik AP + yayin UDP darbeleri, 60 sn
static void rfYuku() {
  Serial.println("60 sn RF yuk darbesi; osiloskop 3V3-GND"); WiFi.mode(WIFI_AP); WiFi.softAP("MakerNano32-yuk"); WiFi.setTxPower(WIFI_POWER_19_5dBm);
  NetworkUDP u; u.begin(4210); static uint8_t d[1400]; uint32_t t = millis(), k = 0;
  while (millis() - t < 60000) { u.beginPacket(IPAddress(192, 168, 4, 255), 4210); u.write(d, sizeof d); if (u.endPacket()) k++; if ((k & 63) == 0) delay(5); yield(); }
  u.stop(); WiFi.softAPdisconnect(true); WiFi.mode(WIFI_OFF); Serial.printf("gonderilen paket %lu; reset olmadiysa ray dayandi\n", (unsigned long)k);
}
static void menu() { Serial.println("\ni bilgi | f flash | p PSRAM | l LED | b BOOT | s strapping oku | g GPIO loopback (jig) | w Wi-Fi | e BLE | y RF yuk | ? menu"); }
void setup() { Serial.begin(115200); uint32_t t = millis(); while (!Serial && millis() - t < 3000) delay(10); bilgi(); menu(); }
void loop() {
  if (!Serial.available()) { delay(5); return; }
  switch (Serial.read()) {
    case 'i': bilgi(); break; case 'f': flashTesti(); break; case 'p': psramTesti(); break; case 'l': ledTesti(); break; case 'b': bootTesti(); break; case 's': strapOku(); break;
    case 'g': loopback(); break; case 'w': wifiTesti(); break; case 'e': bleTesti(); break; case 'y': rfYuku(); break; case '?': menu(); break; default: break;
  }
}
