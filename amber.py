import sys
import numpy as np
from PIL import Image, ImageOps

W, H = 120, 160  # doubled to 240x320 on the screen
src = Image.open(sys.argv[1]).convert("L")
img = ImageOps.fit(src, (W, H))
img = ImageOps.autocontrast(img)
g = np.asarray(img, dtype=np.float32) / 255.0

# 4x4 Bayer ordered dither, 5 brightness levels
bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6],
                  [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
t = np.tile(bayer, (H // 4, W // 4))
levels = 5
q = np.clip(np.floor(g * (levels - 1) + t), 0, levels - 1) / (levels - 1)

# dark brown -> bright amber
dark = np.array([20, 8, 0])
bright = np.array([255, 170, 30])
rgb = dark + q[..., None] * (bright - dark)

r, gr, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
c565 = ((r.astype(int) >> 3) << 11) | ((gr.astype(int) >> 2) << 5) | (b.astype(int) >> 3)

with open("image.h", "w") as f:
    f.write(f"#define IMG_W {W}\n#define IMG_H {H}\n")
    f.write("const uint16_t img[] PROGMEM = {\n")
    f.write(",".join(f"0x{v:04X}" for v in c565.flatten()))
    f.write("\n};\n")
print("wrote image.h")