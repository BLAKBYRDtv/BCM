"""Light versions of the BCM logo for dark backgrounds: navy parts become pearl, gold stays as is.
Usage: python3 tools/logo_light.py SRC.png OUT.png WIDTH"""
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
a = np.asarray(Image.open(src).convert('RGBA')).astype(float)
r, g, b, al = [a[..., i] for i in range(4)]
mx = a[..., :3].max(-1)
cool = np.clip((b - r + 40) / 30, 0, 1)          # blue, or grey with no gold in it
dark = np.clip((175 - r) / 50, 0, 1)             # leave the white glow of the cross alone
black = np.clip((62 - mx) / 22, 0, 1)            # near-black edge specks
brown = np.zeros(r.shape)                      # one stray brown fleck beside the spine of the book
yy, xx = np.mgrid[0:r.shape[0], 0:r.shape[1]]
box = (xx > 606) & (xx < 645) & (yy > 388) & (yy < 420)
if r.shape[0] == 600: brown[box & (r < 200) & (al > 60) & (g < r * .72)] = 1
n = np.maximum(np.maximum(cool * dark, black), brown)
n = np.maximum(n, np.asarray(Image.fromarray((n * 255).astype('uint8')).filter(ImageFilter.MedianFilter(5))) / 255.)
L = np.clip((.2 * r + .4 * g + .4 * b) / 95, 0, 1)[..., None]
pearl = np.array([214, 221, 237]) * (1 - L) + 255 * L
a[..., :3] = a[..., :3] * (1 - n[..., None]) + pearl * n[..., None]
im = Image.fromarray(a.clip(0, 255).astype('uint8'), 'RGBA')
im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, optimize=True)
