# TemPad-Loki
A simple set of programs designed to display any image in a retero pixelateed format like the images in the TemPad in loki season 1 and 2. Best results in wokwi.com.
# TemPad Display
Loki-style amber dithered image display on an ESP32-S3 and an ILI9341 TFT.
## What it does
Converts photos to a grainy amber look with `amber.py`, then reveals
them line by line with a scanline effect on the screen.

## Parts
- ESP32-S3 dev board
- ILI9341 240x320 SPI TFT
- microSD module (wired for later use)

## Wiring
| Signal | ESP32-S3 GPIO |
|---|---|
| TFT CS | 10 |
| TFT D/C | 9 |
| TFT RST | 8 |
| MOSI | 11 |
| SCK | 12 |
| MISO | 13 |
| SD CS | 14 |

TFT VCC and LED go to 3V3, GND to GND.

## Usage
1. `pip install pillow numpy`
2. `python amber.py yourphoto.jpg` (creates `image.h`)
3. Put `image.h` next to `sketch.ino` (by clicking on the upside down triangle and then upload a file) and run it in Wokwi or flash it.
