#!/usr/bin/env python3
"""X などにリンクを貼ったときのカードの画像（1200x630）を、アプリごとに作る。
    python3 scripts/generate-cards.py [データ雀の画面の置き場（play-store/raw）]
- データ雀: public/apps/data-jong/site/card.png（引数を渡したときだけ作り直す）
- ほかのアプリ: public/apps/<slug>/card.jpg（専用の HP の入口の絵に、名前と一言を載せる。絵がまだ無いアプリは、アイコンと 1 枚目の画面。名前と一言は src/data/apps.ts から読む）
"""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = R + '/public'
F = lambda w, s: ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W%d.ttc' % w, s)
W, H = 1200, 630; YEL = (255, 214, 10); WHITE = (255, 255, 255)

def grad(a, b):
    im = Image.new('RGB', (1, H))
    for y in range(H): im.putpixel((0, y), tuple(round(p + (q - p) * y / H) for p, q in zip(a, b)))
    return im.resize((W, H)).convert('RGBA')

def rounded(im, r):
    m = Image.new('L', (im.width * 4, im.height * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), r * 4, fill=255)
    o = im.convert('RGBA'); m = m.resize(im.size, Image.LANCZOS)
    o.putalpha(m); return o

def put(c, im, x, y, r):
    s = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle((x, y + 12, x + im.width, y + im.height + 12), r, fill=(0, 0, 0, 140))
    c.alpha_composite(s.filter(ImageFilter.GaussianBlur(24))); lay = Image.new('RGBA', c.size, (0, 0, 0, 0)); lay.paste(im, (x, y)); c.alpha_composite(lay)

def data_jong(raw):
    c = grad((14, 64, 38), (6, 34, 20)); d = ImageDraw.Draw(c)
    ic = Image.open(P + '/apps/data-jong/site/icon.png').convert('RGBA').resize((132, 132), Image.LANCZOS); put(c, ic, 64, 92, 31)
    d.text((222, 112), 'データ雀', font=F(8, 74), fill=WHITE)
    for y, a, b in ((292, '豊富なデータ', 'が取れる'), (374, '点棒不要', '・点数表示機能付き')):
        f = F(8, 51); d.text((64, y), a, font=f, fill=YEL); d.text((64 + d.textlength(a, font=f), y), b, font=f, fill=WHITE)
    d.text((66, 486), 'iPhone・Android 対応', font=F(6, 32), fill=(214, 236, 224))
    s = Image.open(raw + '/detail-top.png').convert('RGB'); ImageDraw.Draw(s).ellipse((510, 38, 570, 98), fill=(8, 8, 8))
    w = 356; s = s.resize((w, round(2400 * w / 1080)), Image.LANCZOS); b = 9
    ph = rounded(Image.new('RGB', (w + b * 2, s.height + b * 2), (22, 24, 26)), 39); ph.alpha_composite(rounded(s, 31), (b, b)); put(c, ph, 776, 66, 39)
    c.convert('RGB').save(P + '/apps/data-jong/site/card.png', optimize=True)

def wrap(d, t, f, w):
    out, cur = [], ''
    for ch in re.findall(r'[A-Za-z0-9]+|[ァ-ヶー]+|.', t):
        if d.textlength(cur + ch, font=f) > w and ch not in '、。・）」ー': out.append(cur); cur = ch
        else: cur += ch
    return out + [cur]

def app_card(slug, name, tagline, icon, accent, shot):
    ac = tuple(int(accent[i:i + 2], 16) for i in (1, 3, 5)); mix = lambda k: tuple(round(x * k + y * (1 - k)) for x, y in zip(ac, (12, 14, 20)))
    c = grad(mix(.42), mix(.10)); d = ImageDraw.Draw(c); im = Image.open(P + shot).convert('RGB') if shot else None; wide = im and im.width > im.height
    tw = 600 if not wide else 1070
    ic = Image.open(P + icon).convert('RGBA').resize((150, 150), Image.LANCZOS); a = ic.getchannel('A'); q = rounded(ic, 34)
    q.putalpha(Image.composite(a, Image.new('L', a.size, 0), q.getchannel('A'))); y = 118 if not wide else 58; c.alpha_composite(q, (70, y)); y += 178
    if wide:
        d.text((250, 64), name, font=F(8, 70), fill=WHITE); d.text((254, 158), tagline, font=F(6, 30), fill=(228, 232, 238))
        s = im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS); put(c, rounded(s, 18), 220, 240, 18)
    else:
        z = 76
        while max(d.textlength(l, font=F(8, z)) for l in wrap(d, name, F(8, z), tw)) > tw or len(wrap(d, name, F(8, z), tw)) > 2: z -= 4
        for l in wrap(d, name, F(8, z), tw): d.text((70, y), l, font=F(8, z), fill=WHITE); y += round(z * 1.25)
        y += 14
        for l in wrap(d, tagline, F(6, 33), tw): d.text((72, y), l, font=F(6, 33), fill=(228, 232, 238)); y += 50
        if im: s = im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS); put(c, rounded(s, 26), 766, 58, 26)
    d.text((72, 562), 'SULab', font=F(7, 26), fill=(200, 206, 214))
    c.convert('RGB').save('%s/apps/%s/card.jpg' % (P, slug), quality=88, optimize=True)

LIGHT = {'my-meshi': ((255, 247, 235), (90, 52, 30)), 'bodolink': ((242, 234, 218), (34, 43, 74)), 'cost-timeline': ((205, 212, 246), (31, 38, 80))}
SHADE = {'tabiato': (12, 44, 74), 'uchinokozukan': (22, 14, 7), 'lexlinka': (10, 15, 50), 'combo-keisan': (5, 28, 19), 'setting-tool': (3, 5, 16), 'takken': (12, 40, 14), 'mahjong-league': (80, 14, 16), 'aillunote': (4, 4, 7), 'tomoshibi': (7, 7, 15)}
LINES = {'setting-tool': ['設定判別', 'ツール'], 'uchinokozukan': ['うちの子', '図鑑'], 'cost-timeline': ['Cost', 'Timeline'], 'tomoshibi': ['ともしび', 'の森']}

def hero_card(slug, name, tagline, icon):
    """専用の HP の入口の絵を使ったカード"""
    im = Image.open('%s/apps/%s/site/hero.webp' % (P, slug)).convert('RGB'); im = im.resize((1240, 698), Image.LANCZOS).crop((40, 34, 1240, 664)).convert('RGBA')
    sh, fg = LIGHT.get(slug) or (SHADE.get(slug, (12, 14, 20)), WHITE); m = Image.new('L', (W, 1))
    for x in range(W): m.putpixel((x, 0), round(235 * max(0, min(1, (700 - x) / 420))))
    lay = Image.new('RGBA', (W, H), sh + (255,)); lay.putalpha(m.resize((W, H))); im.alpha_composite(lay); d = ImageDraw.Draw(im)
    ic = Image.open('%s/apps/%s/site/icon.png' % (P, slug)).convert('RGBA').resize((104, 104), Image.LANCZOS); ls = LINES.get(slug, [name]); z = 84
    while max(d.textlength(l, font=F(8, z)) for l in ls) > 440: z -= 2
    tl = wrap(d, tagline, F(6, 27), 400); y = (H - (104 + 26 + round(z * 1.2) * len(ls) + 18 + 42 * len(tl))) // 2
    im.alpha_composite(ic, (64, y)); y += 130
    for l in ls: d.text((62, y), l, font=F(8, z), fill=fg); y += round(z * 1.2)
    y += 18
    for l in tl: d.text((64, y), l, font=F(6, 27), fill=fg); y += 42
    im.convert('RGB').save('%s/apps/%s/card.jpg' % (P, slug), quality=88, optimize=True)

if len(sys.argv) > 1: data_jong(sys.argv[1].rstrip('/'))
src = open(R + '/src/data/apps.ts', encoding='utf8').read(); src = src[src.index('export const apps: App[]'):src.index('export const appBySlug')]
for b in re.split(r"\n  \{\n", src)[1:]:
    g = lambda k: (re.search(r"^    %s:\s*'([^']*)'" % k, b, re.M) or [None, ''])[1]
    shot = re.search(r"screenshots: \[\s*\{ src: '([^']+)'", b)
    if g('slug') == 'data-jong': continue
    if os.path.exists('%s/apps/%s/site/hero.webp' % (P, g('slug'))): hero_card(g('slug'), g('name'), g('tagline'), g('icon')); print(g('slug'))
    else: app_card(g('slug'), g('name'), g('tagline'), g('icon'), g('accent'), shot and shot[1]); print(g('slug'))
