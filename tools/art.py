"""Procedural calm scenes for BCM daily prayer cards (cairo)."""
import math, random
import cairocffi as cairo

W, H = 1080, 1350

def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def vgrad(ctx, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for off, col in stops:
        c = hexrgb(col) if isinstance(col, str) else col
        g.add_color_stop_rgba(off, *(c if len(c) == 4 else (*c, 1)))
    ctx.set_source(g); ctx.rectangle(0, y0, W, y1 - y0); ctx.fill()

def glow(ctx, x, y, r, col, a=0.9):
    c = hexrgb(col)
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(0.35, *c, a * 0.45); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def disc(ctx, x, y, r, col, a=1):
    ctx.set_source_rgba(*hexrgb(col), a); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()

def hill(ctx, base, amp, col, seed, a=1, freq=1.0, top=None):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    ctx.move_to(0, H)
    for x in range(0, W + 9, 8):
        t = x / W
        y = base - amp * (0.55 * math.sin(t * 3.1 * freq + ph[0]) + 0.3 * math.sin(t * 7.3 * freq + ph[1]) + 0.15 * math.sin(t * 13 * freq + ph[2]))
        ctx.line_to(x, y)
    ctx.line_to(W, H); ctx.close_path()
    if top:
        g = cairo.LinearGradient(0, base - amp, 0, H)
        g.add_color_stop_rgba(0, *hexrgb(top), a); g.add_color_stop_rgba(1, *hexrgb(col), a)
        ctx.set_source(g)
    else:
        ctx.set_source_rgba(*hexrgb(col), a)
    ctx.fill()

def mist(ctx, y, h, a=0.35, col='#ffffff'):
    c = hexrgb(col)
    g = cairo.LinearGradient(0, y - h, 0, y + h)
    g.add_color_stop_rgba(0, *c, 0); g.add_color_stop_rgba(0.5, *c, a); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.rectangle(0, y - h, W, 2 * h); ctx.fill()

def stars(ctx, n, seed, ymax, col='#fff6dc'):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, ymax) ** 1.0
        r = rnd.choice([0.8, 1, 1.2, 1.6, 2.2])
        disc(ctx, x, y, r, col, rnd.uniform(0.35, 0.95))

def trees(ctx, base, n, seed, col, hmin=60, hmax=160, a=1):
    rnd = random.Random(seed)
    ctx.set_source_rgba(*hexrgb(col), a)
    for _ in range(n):
        x = rnd.uniform(-20, W + 20); h = rnd.uniform(hmin, hmax); w = h * rnd.uniform(0.28, 0.38)
        ctx.move_to(x, base - h); ctx.line_to(x - w, base + 4); ctx.line_to(x + w, base + 4); ctx.close_path()
    ctx.fill()
    ctx.rectangle(0, base, W, H - base); ctx.fill()

def water(ctx, y0, top, bot, sunx=None, suncol=None, seed=1):
    vgrad(ctx, [(0, top), (1, bot)], y0, H)
    rnd = random.Random(seed)
    if sunx is not None:
        c = hexrgb(suncol)
        for i in range(70):
            yy = y0 + 6 + (i ** 1.35) * 2.2
            if yy > H: break
            wdt = rnd.uniform(20, 120) * (1 + i / 40)
            ctx.set_source_rgba(*c, max(0.05, 0.55 - i * 0.008))
            ctx.rectangle(sunx - wdt / 2 + rnd.uniform(-18, 18), yy, wdt, rnd.uniform(1.5, 3.5)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.06)
    for i in range(40):
        yy = rnd.uniform(y0, H); x = rnd.uniform(0, W)
        ctx.rectangle(x, yy, rnd.uniform(40, 200), 1.2); ctx.fill()

PAL = {
 'dawn':  dict(sky=['#24345f', '#6e5a8a', '#e9a77a', '#f6d7a0'], sun='#fff1c9', h=['#3b3a5c', '#2a2c48', '#1b1d33', '#10122a']),
 'gold':  dict(sky=['#1c2b57', '#5c5585', '#d79a62', '#f5cf8e'], sun='#ffe8b0', h=['#4a3f55', '#33304a', '#211f38', '#121028']),
 'day':   dict(sky=['#4f7fb3', '#86b0d6', '#cfe2ef', '#f4ead2'], sun='#fffaf0', h=['#6f8f7a', '#4e6f5c', '#365443', '#243b2f']),
 'dusk':  dict(sky=['#0e1638', '#3a2d5c', '#a8607a', '#f0a868'], sun='#ffd9a0', h=['#2c2440', '#1e1a33', '#141226', '#0b0a1a']),
 'night': dict(sky=['#050b1f', '#0b1a42', '#1b2d63', '#2d3f78'], sun='#fff3d0', h=['#0e1430', '#0a0f26', '#070b1d', '#050816']),
}

def scene_hills(ctx, p, seed, sun=True, sy=560):
    vgrad(ctx, [(0, p['sky'][0]), (0.45, p['sky'][1]), (0.78, p['sky'][2]), (1, p['sky'][3])], 0, 900)
    vgrad(ctx, [(0, p['sky'][3]), (1, p['h'][3])], 900, H)
    if sun:
        glow(ctx, 540, sy, 420, p['sun'], 0.55); disc(ctx, 540, sy, 58, p['sun'])
    hill(ctx, 760, 70, p['h'][0], seed, freq=0.8)
    mist(ctx, 770, 60, 0.18)
    hill(ctx, 860, 60, p['h'][1], seed + 1, freq=1.1)
    hill(ctx, 960, 50, p['h'][2], seed + 2, freq=1.4)
    hill(ctx, 1060, 40, p['h'][3], seed + 3, freq=1.7)

def scene_lake(ctx, p, seed):
    vgrad(ctx, [(0, p['sky'][0]), (0.5, p['sky'][1]), (0.85, p['sky'][2]), (1, p['sky'][3])], 0, 800)
    glow(ctx, 540, 700, 380, p['sun'], 0.5); disc(ctx, 540, 700, 52, p['sun'])
    hill(ctx, 790, 40, p['h'][1], seed, freq=0.9)
    water(ctx, 800, p['sky'][3], p['h'][3], 540, p['sun'], seed)
    mist(ctx, 805, 45, 0.35)

def scene_mountains(ctx, p, seed):
    vgrad(ctx, [(0, p['sky'][0]), (0.55, p['sky'][1]), (1, p['sky'][3])], 0, 950)
    vgrad(ctx, [(0, p['sky'][3]), (1, p['h'][3])], 950, H)
    glow(ctx, 760, 520, 330, p['sun'], 0.45); disc(ctx, 760, 520, 44, p['sun'])
    rnd = random.Random(seed)
    for i, (base, amp, col) in enumerate([(820, 260, p['h'][0]), (900, 200, p['h'][1]), (990, 150, p['h'][2]), (1080, 90, p['h'][3])]):
        ctx.move_to(0, H); x = 0; y = base
        ctx.line_to(0, base)
        while x < W:
            x += rnd.uniform(60, 150); y = base - rnd.uniform(0.2, 1) * amp
            ctx.line_to(x, y)
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*hexrgb(col), 1); ctx.fill()
        mist(ctx, base - 10, 50, 0.12 + 0.04 * i)

def scene_forest(ctx, p, seed):
    vgrad(ctx, [(0, p['sky'][0]), (0.6, p['sky'][2]), (1, p['sky'][3])], 0, 900)
    vgrad(ctx, [(0, p['sky'][3]), (1, p['h'][3])], 900, H)
    glow(ctx, 540, 640, 380, p['sun'], 0.55)
    trees(ctx, 820, 34, seed, p['h'][0], 80, 200, 0.85)
    mist(ctx, 820, 70, 0.25)
    trees(ctx, 930, 26, seed + 1, p['h'][1], 120, 260)
    trees(ctx, 1060, 16, seed + 2, p['h'][2], 180, 360)
    # path
    g = cairo.LinearGradient(0, 860, 0, H); g.add_color_stop_rgba(0, *hexrgb(p['sun']), 0.5); g.add_color_stop_rgba(1, *hexrgb(p['sky'][3]), 0.35)
    ctx.set_source(g); ctx.move_to(530, 860); ctx.curve_to(600, 1000, 380, 1150, 300, H); ctx.line_to(760, H); ctx.curve_to(640, 1150, 620, 980, 550, 860); ctx.close_path(); ctx.fill()

def scene_stars(ctx, p, seed, town=True):
    vgrad(ctx, [(0, '#03071a'), (0.6, '#0b1a42'), (1, '#24386e')], 0, 1050)
    vgrad(ctx, [(0, '#24386e'), (1, '#050816')], 1050, H)
    stars(ctx, 320, seed, 900)
    glow(ctx, 540, 360, 260, '#fff3d0', 0.35)
    # bright star
    ctx.set_source_rgba(1, 0.97, 0.85, 0.95)
    for ang in range(0, 360, 45):
        L = 120 if ang % 90 == 0 else 50
        a = math.radians(ang); ctx.move_to(540, 360); ctx.line_to(540 + math.cos(a) * L, 360 + math.sin(a) * L)
    ctx.set_line_width(3); ctx.stroke(); disc(ctx, 540, 360, 9, '#ffffff')
    hill(ctx, 1040, 30, '#0b1230', seed)
    if town:
        rnd = random.Random(seed)
        x = 40
        while x < W - 40:
            w = rnd.uniform(40, 90); h = rnd.uniform(40, 110)
            ctx.set_source_rgba(*hexrgb('#070b1f'), 1); ctx.rectangle(x, 1080 - h, w, h + 300); ctx.fill()
            ctx.move_to(x - 6, 1080 - h); ctx.line_to(x + w / 2, 1080 - h - 34); ctx.line_to(x + w + 6, 1080 - h); ctx.fill()
            if rnd.random() < 0.7:
                disc(ctx, x + w / 2, 1080 - h + 28, 5, '#ffd98a', 0.9); glow(ctx, x + w / 2, 1080 - h + 28, 26, '#ffd98a', 0.35)
            x += w + rnd.uniform(10, 40)
        ctx.set_source_rgba(*hexrgb('#050816'), 1); ctx.rectangle(0, 1078, W, H); ctx.fill()

def scene_candle(ctx, p, seed):
    vgrad(ctx, [(0, '#050b1f'), (1, '#0f1d45')], 0, H)
    # window frame
    ctx.set_source_rgba(*hexrgb('#1a2a5a'), 1); ctx.rectangle(260, 170, 560, 700); ctx.fill()
    vgrad_win = cairo.LinearGradient(0, 190, 0, 850); vgrad_win.add_color_stop_rgba(0, *hexrgb('#0b1640'), 1); vgrad_win.add_color_stop_rgba(1, *hexrgb('#24386e'), 1)
    ctx.set_source(vgrad_win); ctx.rectangle(285, 195, 510, 650); ctx.fill()
    ctx.save(); ctx.rectangle(285, 195, 510, 650); ctx.clip(); stars(ctx, 60, seed, 840); ctx.restore()
    ctx.set_source_rgba(*hexrgb('#1a2a5a'), 1); ctx.rectangle(530, 195, 20, 650); ctx.fill(); ctx.rectangle(285, 510, 510, 20); ctx.fill()
    # sill
    ctx.set_source_rgba(*hexrgb('#2a3a70'), 1); ctx.rectangle(220, 870, 640, 34); ctx.fill()
    glow(ctx, 540, 760, 520, '#ffcf7a', 0.45)
    # candle
    g = cairo.LinearGradient(490, 0, 590, 0); g.add_color_stop_rgb(0, *hexrgb('#e9dcc0')); g.add_color_stop_rgb(0.5, *hexrgb('#fff7e6')); g.add_color_stop_rgb(1, *hexrgb('#cbbd9e'))
    ctx.set_source(g); ctx.rectangle(495, 700, 90, 172); ctx.fill()
    ctx.set_source_rgba(0.2, 0.15, 0.1, 1); ctx.rectangle(538, 686, 4, 16); ctx.fill()
    glow(ctx, 540, 650, 160, '#ffd98a', 0.8)
    ctx.set_source_rgba(1, 0.86, 0.5, 1); ctx.move_to(540, 600); ctx.curve_to(568, 640, 560, 686, 540, 690); ctx.curve_to(520, 686, 512, 640, 540, 600); ctx.fill()
    ctx.set_source_rgba(1, 1, 0.92, 1); ctx.move_to(540, 640); ctx.curve_to(552, 660, 550, 684, 540, 686); ctx.curve_to(530, 684, 528, 660, 540, 640); ctx.fill()
    vgrad(ctx, [(0, (0.02, 0.04, 0.12, 0)), (1, (0.02, 0.04, 0.12, 1))], 900, H)

def scene_rays(ctx, p, seed):
    vgrad(ctx, [(0, p['sky'][0]), (0.45, p['sky'][1]), (0.78, p['sky'][2]), (1, p['sky'][3])], 0, 900)
    vgrad(ctx, [(0, p['sky'][3]), (1, p['h'][3])], 900, H)
    for ang in range(-40, 45, 9):
        a = math.radians(90 + ang)
        g = cairo.LinearGradient(540, 300, 540 + math.cos(a) * 900, 300 + math.sin(a) * 900)
        g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.20); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
        ctx.set_source(g)
        ctx.move_to(540, 300); ctx.line_to(540 + math.cos(a - 0.035) * 1400, 300 + math.sin(a - 0.035) * 1400)
        ctx.line_to(540 + math.cos(a + 0.035) * 1400, 300 + math.sin(a + 0.035) * 1400); ctx.close_path(); ctx.fill()
    rnd = random.Random(seed)
    for _ in range(9):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(220, 380)
        for k in range(6):
            glow(ctx, x + rnd.uniform(-140, 140), y + rnd.uniform(-25, 25), rnd.uniform(70, 140), '#f7efe0', 0.22)
    glow(ctx, 540, 300, 300, '#fff6dc', 0.6)
    hill(ctx, 820, 60, p['h'][0], seed, freq=0.8)
    mist(ctx, 830, 60, 0.18)
    hill(ctx, 920, 50, p['h'][1], seed + 1, freq=1.1)
    hill(ctx, 1020, 45, p['h'][2], seed + 2, freq=1.4)
    hill(ctx, 1120, 35, p['h'][3], seed + 3, freq=1.7)

def scene_church(ctx, p, seed):
    scene_hills(ctx, p, seed, sun=True, sy=520)
    # small brick chapel silhouette with cross, warm windows
    x0, base = 380, 880
    ctx.set_source_rgba(*hexrgb('#2a1a20'), 1)
    ctx.rectangle(x0, base - 150, 320, 150); ctx.fill()
    ctx.move_to(x0 - 20, base - 150); ctx.line_to(x0 + 160, base - 250); ctx.line_to(x0 + 340, base - 150); ctx.close_path(); ctx.fill()
    ctx.rectangle(x0 + 155, base - 330, 10, 90); ctx.fill(); ctx.rectangle(x0 + 130, base - 305, 60, 10); ctx.fill()
    for wx in (x0 + 50, x0 + 240):
        ctx.set_source_rgba(1, 0.82, 0.5, 0.95); ctx.rectangle(wx, base - 110, 30, 50); ctx.fill()
        glow(ctx, wx + 15, base - 85, 50, '#ffd98a', 0.4)
    ctx.set_source_rgba(1, 0.86, 0.6, 0.95); ctx.rectangle(x0 + 140, base - 90, 40, 90); ctx.fill()
    glow(ctx, x0 + 160, base - 40, 110, '#ffd98a', 0.35)
    hill(ctx, 940, 18, p['h'][3], seed + 9)

def scene_dove(ctx, p, seed):
    vgrad(ctx, [(0, '#6f9bc7'), (0.6, '#bcd5ea'), (1, '#f3ead6')], 0, H)
    rnd = random.Random(seed)
    for _ in range(8):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(700, 1200)
        for k in range(7):
            glow(ctx, x + rnd.uniform(-160, 160), y + rnd.uniform(-30, 30), rnd.uniform(90, 170), '#ffffff', 0.35)
    glow(ctx, 540, 520, 360, '#ffffff', 0.45)
    # simple dove
    ctx.set_source_rgba(1, 1, 1, 0.97)
    cx, cy = 540, 520
    ctx.move_to(cx - 30, cy); ctx.curve_to(cx - 160, cy - 140, cx - 260, cy - 90, cx - 300, cy - 30); ctx.curve_to(cx - 200, cy - 40, cx - 110, cy + 10, cx - 30, cy + 20); ctx.fill()
    ctx.move_to(cx + 10, cy); ctx.curve_to(cx + 120, cy - 170, cx + 240, cy - 150, cx + 290, cy - 90); ctx.curve_to(cx + 190, cy - 60, cx + 100, cy + 10, cx + 20, cy + 20); ctx.fill()
    ctx.move_to(cx - 80, cy + 10); ctx.curve_to(cx - 20, cy - 20, cx + 80, cy - 10, cx + 110, cy + 10); ctx.curve_to(cx + 60, cy + 50, cx - 40, cy + 50, cx - 80, cy + 10); ctx.fill()
    ctx.move_to(cx - 80, cy + 10); ctx.line_to(cx - 150, cy + 30); ctx.line_to(cx - 140, cy - 5); ctx.fill()
    disc(ctx, cx + 120, cy + 2, 22, '#ffffff')
    ctx.set_source_rgba(0.85, 0.65, 0.3, 1); ctx.move_to(cx + 140, cy); ctx.line_to(cx + 162, cy + 6); ctx.line_to(cx + 140, cy + 10); ctx.fill()

SCENES = {'hills': scene_hills, 'lake': scene_lake, 'mountains': scene_mountains, 'forest': scene_forest,
          'stars': scene_stars, 'candle': scene_candle, 'rays': scene_rays, 'church': scene_church, 'dove': scene_dove}

def pick(idea, occasion):
    s = (idea + ' ' + occasion).lower()
    if 'dove' in s: return 'dove', 'day'
    if 'candle' in s or 'lamp' in s or 'clock' in s or 'candlelight' in s: return 'candle', 'night'
    if 'star' in s or 'night sky' in s or 'nativity' in s: return 'stars', 'night'
    if 'church' in s or 'chapel' in s or 'steeple' in s or 'doors' in s or 'cross' in s: return 'church', 'gold'
    if 'lake' in s or 'water' in s or 'river' in s or 'beach' in s or 'spring' in s or 'stream' in s or 'lighthouse' in s: return 'lake', 'dawn'
    if 'mountain' in s or 'eagle' in s or 'hills' in s and 'rolling' not in s: return 'mountains', 'gold'
    if 'forest' in s or 'path' in s or 'trees' in s or 'tree' in s or 'road' in s or 'gate' in s or 'garden' in s: return 'forest', 'gold'
    if 'clouds' in s or 'sunlight' in s or 'light' in s or 'sky' in s or 'hands' in s: return 'rays', 'dawn'
    return 'hills', 'dawn'

def render(scene, pal, seed, path):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    SCENES[scene](ctx, PAL[pal], seed)
    surf.write_to_png(path)
