# 描いた絵と画面を HP 用の画像にする: python3 assets.py <画面の置き場>
import os, sys, glob
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); W = H + '/work/'; P = H + '/../../public/'; SC = sys.argv[1].rstrip('/') + '/'; HOME = os.path.expanduser('~/')
def sv(im, p, q=82): os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, quality=q, method=6)
def mask(n, r): m = Image.new('L', (n * 4, n * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, n * 4 - 1, n * 4 - 1), r * 4, fill=255); return m.resize((n, n), Image.LANCZOS)
for f in glob.glob(W + '*-wide.png'):
    s = os.path.basename(f)[:-9]; O = P + 'apps/' + s + '/site/'; im = Image.open(f).convert('RGB'); sv(im, O + 'hero.webp', 80); sv(im.resize((960, 540), Image.LANCZOS), O + 'hero-s.webp', 80)
    t = W + s + '-tall.png'
    if os.path.exists(t): sv(Image.open(t).convert('RGB'), O + 'hero-tall.webp', 80)
    for g in sorted(glob.glob(SC + s + '-0*.png')):
        i = Image.open(g).convert('RGB'); k = int(g[-5])
        if (s, k) == ('aillunote', 1): i = i.crop((0, 0, 600, 1090))  # 下にテスト用の広告が写っているので切る
        sv(i, O + 's%d.webp' % k, 90)
    ic = Image.open(P + 'apps/' + s + '.png').convert('RGBA'); a = ic.resize((192, 192), Image.LANCZOS); m = mask(192, 43)
    bg = Image.new('RGBA', a.size, (255, 255, 255, 0)); bg.alpha_composite(a); al = bg.getchannel('A'); bg.putalpha(Image.composite(al, Image.new('L', al.size, 0), m)); bg.save(O + 'icon.png', optimize=True)
for v in ('river', 'wall', 'hand', 'tile'):
    if os.path.exists(W + 'takken-%s.png' % v): sv(Image.open(W + 'takken-%s.png' % v).convert('RGB'), P + 'apps/takken/site/%s.webp' % v)
if os.path.exists(SC + 'cat-main.png'): sv(Image.open(SC + 'cat-main.png').convert('RGB'), P + 'apps/uchinokozukan/site/cat.webp', 90)
T = HOME + 'MahjongReader/src/assets/tiles/'
N = {**{'m%d' % i: 'Man%d' % i for i in range(1, 10)}, **{'p%d' % i: 'Pin%d' % i for i in range(1, 10)}, **{'s%d' % i: 'Sou%d' % i for i in range(1, 10)}, 'ton': 'Ton', 'nan': 'Nan', 'sha': 'Shaa', 'pei': 'Pei', 'haku': 'Haku', 'hatsu': 'Hatsu', 'chun': 'Chun'}
for k, v in N.items():
    if os.path.exists(T + v + '.png'): sv(Image.open(T + v + '.png').convert('RGBA').resize((120, 160), Image.LANCZOS), P + 'brand/tiles/' + k + '.webp', 86)
