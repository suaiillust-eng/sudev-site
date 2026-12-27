# 写真とアプリの画面から、入口の絵を組み立てる: python3 compose.py <画面の置き場>
# 一部だけ作り直すとき: python3 compose.py <画面の置き場> <slug> ...
# できた絵は work/<slug>-wide.png・-tall.png（このあと assets.py）。写真の出どころは photos/README.md
import os, sys
ONLY = sys.argv[2:]
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work/'; SC = sys.argv[1].rstrip('/') + '/'; os.makedirs(W, exist_ok=True)
L = Image.LANCZOS

# ── マイめし: どんぶりを切り抜いて、明るい背景に置く ──
# どんぶりと箸の輪かく（写真を 1420x1240 で切り出して 0.669 倍した座標）
BOWL = [(22,370),(29,300),(58,236),(108,181),(170,135),(250,93),(340,62),(420,46),(490,42),(560,45),(640,58),(720,85),(790,125),(850,180),(890,240),(910,300),(913,355),(904,415),(880,478),(840,537),(790,587),(725,632),(650,665),(570,686),(500,694),(430,692),(350,682),(270,661),(190,622),(120,563),(65,490),(33,425)]
STICK = [((64, 139), (483, 785), 11), ((82, 114), (495, 756), 11)]

def spline(p, n=12):
    o = []
    for i in range(len(p)):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return o

def cutout():
    im = Image.open(H + '/photos/my-meshi.jpg').convert('RGB').crop((280, 360, 1700, 1600)); k = 2 / (1900 / 2840); m = Image.new('L', (2840, 2480), 0); d = ImageDraw.Draw(m)
    d.polygon([(x * k, y * k) for x, y in spline(BOWL)], fill=255)
    for (x, y), (u, v), r in STICK:
        r *= k; n = ((u - x) ** 2 + (v - y) ** 2) ** .5; ox, oy = -(v - y) / n * r, (u - x) / n * r; x, y, u, v = x * k, y * k, u * k, v * k
        d.polygon([(x + ox, y + oy), (u + ox, v + oy), (u - ox, v - oy), (x - ox, y - oy)], fill=255); d.ellipse((x - r, y - r, x + r, y + r), fill=255); d.ellipse((u - r, v - r, u + r, v + r), fill=255)
    m = m.resize(im.size, L).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    im = im.point([min(255, round(255 * (v / 255) ** .74 * 1.06)) for v in range(256)] * 3); im = ImageEnhance.Color(im).enhance(.9); im.putalpha(m); return im

def rr(w, h, r): m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255); return m.resize((w, h), L)
def shade(c, m, pos, blur, a, col=(122, 78, 44)): s = Image.new('L', c.size, 0); s.paste(m.point(lambda v: round(v * a)), pos); c.paste(Image.new('RGB', c.size, col), (0, 0), s.filter(ImageFilter.GaussianBlur(blur)))

def phone(c, shot, x, y, w, col=(0, 0, 0), a=.5):
    s = Image.open(SC + shot + '.png').convert('RGB'); p = round(w * .03); sw = w - p * 2; sh = round(sw * 943 / 431); h = sh + p * 2; m = rr(w, h, round(w * .155))
    shade(c, m, (x, y + round(w * .1)), w * .1, a, col)
    c.paste(Image.new('RGB', (w, h), '#5a5d64'), (x, y), m); c.paste(Image.new('RGB', (w - 4, h - 4), '#15161a'), (x + 2, y + 2), rr(w - 4, h - 4, round(w * .15)))
    s = s.crop((0, 0, s.width, min(s.height, round(s.width * 943 / 431))))
    c.paste(s.resize((sw, sh), L), (x + p, y + p), rr(sw, sh, round(w * .128)))

def back(size, cx, cy, r, inner='#fffaf2', outer='#fbead3'):
    g = Image.radial_gradient('L').point(lambda v: min(255, round(v * 1.42))).resize((r * 2, r * 2), Image.BICUBIC); m = Image.new('L', size, 255); m.paste(g, (cx - r, cy - r))
    return Image.composite(Image.new('RGB', size, outer), Image.new('RGB', size, inner), m)

bowl = cutout() if not ONLY or 'my-meshi' in ONLY else None
for kind, size, (bw, bx, by), ph, bg in () if not bowl else (('wide', (2400, 1350), (1130, 930, 235), (1945, 300, 360), (1500, 560, 1500)), ('tall', (1170, 2000), (930, 70, 190), (750, 640, 300), (585, 620, 1300))):
    c = back(size, *bg); b = bowl.resize((bw, round(bowl.height * bw / bowl.width)), L); a = b.getchannel('A')
    shade(c, a, (bx + round(bw * .015), by + round(bw * .055)), bw * .035, .34); shade(c, a, (bx, by + round(bw * .012)), bw * .008, .38, (84, 48, 24))
    c.paste(b, (bx, by), b); phone(c, 'my-meshi-01', *ph, (122, 78, 44), .42); c.save(W + 'my-meshi-' + kind + '.png')

# ── 写真をそのまま広げる ──
def place(photo, size, w, x, y):
    """写真を幅 w で (x, y) に置く。足りない所は、写真の端の色をのばして埋める"""
    im = photo.resize((w, round(photo.height * w / photo.width)), L); cw, ch = size; c = Image.new('RGB', size)
    c.paste(im, (x, y)); x2, y2 = x + im.width, y + im.height; t, b = max(0, y), min(ch, y2)
    def fill(box, src):
        if box[2] > box[0] and box[3] > box[1]: c.paste(c.crop(src).resize((box[2] - box[0], box[3] - box[1]), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14)), box[:2])
    fill((0, t, x, b), (x, t, x + 6, b)); fill((x2, t, cw, b), (x2 - 6, t, x2, b)); fill((0, 0, cw, y), (0, y, cw, y + 6)); fill((0, y2, cw, ch), (0, y2 - 6, cw, y2)); return c

def fade(c, col, end):
    """縦長の絵: 写真の下の端 end に向けて、ページの色へなめらかに溶かす"""
    m = Image.new('L', (1, c.height)); m.putdata([round(255 * max(0, min(1, (y - end + 320) / 300))) for y in range(c.height)]); c.paste(Image.new('RGB', c.size, col), (0, 0), m.resize(c.size))

# (写真の幅, x, y) と、スマホの (画面, x, y, 幅)。low は縦長の下側の色
P = {
    'tabiato': dict(wide=(2400, 0, -250), tall=(1900, -460, -60), pw=('tabiato-01', 1890, 270, 390), pt=('tabiato-01', 740, 560, 310), low='#0c2c4a'),
    'bodolink': dict(wide=(1800, 740, 70), tall=(1200, -20, 120), pw=('bodolink-04', 1910, 270, 390), pt=('bodolink-04', 740, 560, 310), low='#f2f1f0', tint=(255, 247, 232)),
    'uchinokozukan': dict(wide=(2160, 240, -40), tall=(1500, -330, 40), pw=('uchinokozukan-01', 1930, 330, 370), pt=('uchinokozukan-01', 760, 610, 290), low='#160e07'),
    'aillunote': dict(wide=(2400, 190, 0), tall=(1750, -330, 0), pw=('aillunote-02', 1930, 330, 370), pt=('aillunote-02', 760, 610, 290), low='#040407'),
}
# 合う写真が無いアプリは、画面だけを大きく: 背景の色 2 つと、画面（まん中・左・右）
G = {
    'lexlinka': ('#3a4aa8', '#0a0f32', ('lexlinka-04', 'lexlinka-01', 'lexlinka-03')),
    'setting-tool': ('#1f4bbd', '#03050f', ('setting-tool-03', 'setting-tool-02', 'setting-tool-01')),
    'tomoshibi': ('#8a5722', '#07070f', ('tomoshibi-02', 'tomoshibi-01', 'tomoshibi-03')),
    'cost-timeline': ('#ffffff', '#cdd4f6', ('cost-timeline-01', 'cost-timeline-02', 'cost-timeline-03')),
}
if ONLY: P, G = ({s: d for s, d in x.items() if s in ONLY} for x in (P, G))
for kind, size in (('wide', (2400, 1350)), ('tall', (1170, 2000))):
    k = kind == 'wide'
    for s, d in P.items():
        ph = Image.open(H + '/photos/' + s + '.jpg').convert('RGB'); c = place(ph, size, *d[kind])
        if not k: fade(c, d['low'], d['tall'][2] + round(d['tall'][0] * ph.height / ph.width))
        if 'tint' in d: c = ImageChops.multiply(c, Image.new('RGB', size, d['tint']))
        phone(c, *d['pw' if k else 'pt']); c.save(W + s + '-' + kind + '.png')
    for s, (a, b, (m, l, r)) in G.items():
        c = back(size, *((1680, 640, 1250) if k else (585, 620, 1000)), a, b)
        for f in ((l, 1040, 330, 350), (r, 1960, 330, 350), (m, 1455, 200, 440)) if k else ((l, 110, 330, 300), (r, 760, 330, 300), (m, 395, 210, 380)): phone(c, *f, (0, 0, 0), .28 if s == 'cost-timeline' else .55)
        c.save(W + s + '-' + kind + '.png')
