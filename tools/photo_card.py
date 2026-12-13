"""BCM daily prayer cards on real landscape photos (free Unsplash license).
Usage: python3 tools/photo_card.py PHOTO_DIR OUT_DIR [date ...]
PHOTO_DIR holds one photo per date named YYYY-MM-DD.jpg (see tools/prayer-photos.json for sources).
"""
import json, os, sys
from datetime import date
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.expanduser('~/.fonts/')
W, H = 1080, 1350
GOLD = (232, 190, 92); PEARL = (244, 240, 230); NAVY = (5, 11, 31)
EMB = Image.open(os.path.join(ROOT, 'img/emblem.png')).convert('RGBA')

def font(n, s): return ImageFont.truetype(F + n, s)

def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def cover(im):
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

def grade(im, vtop=780):
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.05)
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    # vignette
    r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    a *= (1 - .35 * np.clip(r - .55, 0, 1) ** 1.4)[..., None]
    # top and bottom shades for type, in brand navy
    t = np.zeros(H, np.float32)
    top = np.clip(1 - yy[:, 0] / 470, 0, 1) ** 1.6 * .78
    b0 = vtop - 230
    bot = np.clip((yy[:, 0] - b0) / (vtop + 60 - b0), 0, 1) ** 1.3 * .88
    t = np.maximum(top, bot)[:, None, None]
    a = a * (1 - t) + np.array(NAVY, np.float32) * t
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def shadow_text(base, xy, text, fnt, fill, blur=6, alpha=150, spacing=0):
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((xy[0], xy[1] + 2), text, font=fnt, fill=(0, 0, 0, alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(base).text(xy, text, font=fnt, fill=fill)

def spaced(d, y, text, fnt, fill, track):
    w = sum(d.textlength(c, font=fnt) for c in text) + track * (len(text) - 1)
    x = (W - w) / 2
    for c in text:
        d.text((x, y), c, font=fnt, fill=fill); x += d.textlength(c, font=fnt) + track
    return w

def make(r, photo, out):
    probe = ImageDraw.Draw(Image.new('RGB', (W, H)))
    size = 46
    while True:
        fv = font('BodoniModa-Medium.ttf', size)
        vlines = wrap(probe, '\u201c' + r['verse'] + '\u201d', fv, W - 170)
        if len(vlines) * int(size * 1.34) <= 320 or size <= 30: break
        size -= 2
    vtop = H - 236 - len(vlines) * int(size * 1.34)
    im = grade(cover(Image.open(photo).convert('RGB')), vtop).convert('RGBA')
    d = ImageDraw.Draw(im)
    dd = date.fromisoformat(r['date'])
    lab = 'DAILY PRAYER  ·  ' + (dd.strftime('%A, %B ') + str(dd.day)).upper()
    spaced(d, 64, lab, font('HankenGrotesk-SemiBold.ttf', 24), GOLD, 4)
    y = 104
    if r.get('occasion'):
        fo = font('HankenGrotesk-Regular.ttf', 25)
        for l in wrap(d, r['occasion'], fo, W - 200):
            d.text(((W - d.textlength(l, font=fo)) / 2, y), l, font=fo, fill=PEARL); y += 32
    y += 18
    ft = font('BodoniModa-Italic.ttf', 84)
    for l in wrap(d, r['title'], ft, W - 150):
        shadow_text(im, ((W - d.textlength(l, font=ft)) / 2, y), l, ft, (255, 255, 255, 255)); y += 96
    # thin gold rule under title
    d = ImageDraw.Draw(im)
    d.line([(W / 2 - 38, y + 18), (W / 2 + 38, y + 18)], fill=GOLD, width=2)
    # verse
    size = 46
    while True:
        fv = font('BodoniModa-Medium.ttf', size)
        lines = wrap(d, '“' + r['verse'] + '”', fv, W - 170)
        lh = int(size * 1.34); hgt = len(lines) * lh
        if hgt <= 320 or size <= 30: break
        size -= 2
    yv = H - 236 - hgt
    for l in lines:
        shadow_text(im, ((W - d.textlength(l, font=fv)) / 2, yv), l, fv, PEARL + (255,), blur=5, alpha=120); yv += lh
    d = ImageDraw.Draw(im)
    spaced(d, yv + 14, r['ref'].upper() + '  (KJV)', font('HankenGrotesk-SemiBold.ttf', 27), GOLD, 3)
    # footer: emblem on pearl pill + name
    fn = font('HankenGrotesk-SemiBold.ttf', 22)
    name = 'BELIEVERS CHOICE MINISTRIES'
    nw = sum(d.textlength(c, font=fn) for c in name) + 3 * (len(name) - 1)
    pw, ph = 118, 52; tot = pw + 18 + nw; px = (W - tot) / 2; py = H - 104
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=12, fill=(247, 243, 234))
    e = EMB.copy(); e.thumbnail((pw - 20, ph - 12))
    im.alpha_composite(e, (int(px + (pw - e.width) / 2), int(py + (ph - e.height) / 2)))
    x = px + pw + 18
    for c in name:
        d.text((x, py + 14), c, font=fn, fill=PEARL); x += d.textlength(c, font=fn) + 3
    im.convert('RGB').save(out, quality=90, optimize=False, progressive=True)

if __name__ == '__main__':
    pdir, odir = sys.argv[1], sys.argv[2]; want = set(sys.argv[3:])
    rows = [r for r in json.load(open(os.path.join(ROOT, 'tools/daily-prayers-draft.json'))) if r['date'] >= '2026-12-14']
    os.makedirs(odir, exist_ok=True)
    for r in rows:
        if want and r['date'] not in want: continue
        make(r, os.path.join(pdir, r['date'] + '.jpg'), os.path.join(odir, 'BCM-Daily-Prayer-%s.jpg' % r['date']))
        print(r['date'])
