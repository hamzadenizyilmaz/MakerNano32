// MakerNano32 rev1.2 pinleri (rev0.4 ile ayni). Kaynak: Documentation/source/site_pinout_rev0.1.csv
#pragma once
#include <stdint.h>
static const uint8_t PIN_LED_USER = 4;   // aktif yuksek, 1k seri
static const uint8_t PIN_BOOT     = 0;   // aktif dusuk, 10k cekme
// Baslik uzerinde KOMSU pin ciftleri; jigde her cift 1k direncle birlestirilir (cakismada akim < 3.3 mA)
static const uint8_t LOOP_PAIRS[][2] = {
  {5,6},{7,15},{16,17},{18,8},{9,10},{11,12},            // J1
  {43,44},{1,2},{42,41},{40,39},{38,37},{36,35},{48,47}  // J2
};
// Yalniz okunur, asla surulmez (acilis ayari pinleri)
static const uint8_t STRAP_PINS[] = {0,3,45,46};
// 26 cift pini + 4 strapping + GPIO4 = 31 farkli GPIO
