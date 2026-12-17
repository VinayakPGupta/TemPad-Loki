#include <SPI.h>
#include <Adafruit_GFX.h>
#include <Adafruit_ILI9341.h>
#include "image.h"

#define TFT_CS 10
#define TFT_DC 9
#define TFT_RST 8

Adafruit_ILI9341 tft(&SPI, TFT_DC, TFT_CS, TFT_RST);
uint16_t buf[240 * 2];

uint16_t dim(uint16_t c) {  // scanline: darken to 60%
  uint16_t r = ((c >> 11) & 31) * 6 / 10;
  uint16_t g = ((c >> 5) & 63) * 6 / 10;
  uint16_t b = (c & 31) * 6 / 10;
  return (r << 11) | (g << 5) | b;
}

void setup() {
  SPI.begin(12, 13, 11, TFT_CS);  // SCK, MISO, MOSI, CS
  tft.begin();
  tft.setRotation(0);
  tft.fillScreen(ILI9341_BLACK);

  // reveal the image line by line
  for (int y = 0; y < IMG_H; y++) {
    for (int x = 0; x < IMG_W; x++) {
      uint16_t c = pgm_read_word(&img[y * IMG_W + x]);
      buf[2 * x] = buf[2 * x + 1] = c;                       // row 1
      buf[240 + 2 * x] = buf[240 + 2 * x + 1] = dim(c);      // row 2 (scanline)
    }
    tft.drawRGBBitmap(0, y * 2, buf, 240, 2);
    delay(8);
  }
}

void loop() {}