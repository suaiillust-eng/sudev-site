# ストアの画像（public/apps/<slug>/0N.webp）から、スマホの画面だけを切り出す: python3 screens.py <画面の置き場>
import os, sys, glob, shutil
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/../../public/apps/'; O = sys.argv[1].rstrip('/') + '/'; os.makedirs(O, exist_ok=True)
# 画面の上端と下端（ストアの画像を差し替えて枠の位置が変わったら直す）
T = {'my-meshi': (300, 1243), 'lexlinka': (300, 1243), 'bodolink': (300, 1243), 'tabiato': (300, 1243), 'cost-timeline': (300, 1243), 'combo-keisan': (295, 1239), 'setting-tool': (295, 1239), 'mahjong-league': (295, 1239)}
for a, (t, b) in T.items():
    for f in sorted(glob.glob(P + a + '/0*.webp')):
        n = os.path.basename(f)[:2]; d = 25 if (a, n) == ('bodolink', '03') else 0
        Image.open(f).convert('RGB').crop((87, t + d, 518, b + d)).save(O + a + '-' + n + '.png')
# うちの子図鑑は白い余白の内側を探す
nz = lambda p: sum(p) < 755
for f in sorted(glob.glob(P + 'uchinokozukan/0*.webp')):
    im = Image.open(f).convert('RGB'); W, h = im.size
    xs = [x for x in range(W) if sum(nz(im.getpixel((x, y))) for y in range(420, 1150, 7)) > 25]
    c = [y for y in range(270, h) if sum(nz(im.getpixel((x, y))) for x in range(min(xs) + 3, max(xs) - 3, 9)) > 10]
    im.crop((min(xs) + 1, min(c) + 1, max(xs), max(c))).save(O + 'uchinokozukan-' + os.path.basename(f)[:2] + '.png')
# 画面そのままの画像
for a in ('aillunote', 'tomoshibi'):
    for f in sorted(glob.glob(P + a + '/0*.webp')): Image.open(f).convert('RGB').save(O + a + '-' + os.path.basename(f)[:2] + '.png')
for f in glob.glob(H + '/cats/*.png'): shutil.copy(f, O)
