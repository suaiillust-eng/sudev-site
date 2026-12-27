# アプリごとの入口の絵: blender -b -P scenes.py -- <slug> <wide|tall> <出力> <幅> <高さ> <細かさ> <画面の置き場>
import sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
a = sys.argv[sys.argv.index('--') + 1:]; SLUG, VIEW, OUT, W, H, SP, SC = a[0], a[1], a[2], int(a[3]), int(a[4]), int(a[5]), a[6].rstrip('/') + '/'
HOME = os.path.expanduser('~'); SUP = '/System/Library/Fonts/Supplemental/'
GEO, HIRA, MIN = SUP + 'Georgia Bold.ttf', '/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc', '/System/Library/Fonts/ヒラギノ明朝 ProN.ttc'
reset()
CAM = dict(wide=((-.62, -4.7, 4.5), (-.54, .02, 0), 45), tall=((.12, -3.3, 5.6), (.10, -1.02, 0), 61))
WOOD = lambda c, n: mat(c, .62, noise=n, nscale=2.2, stretch=(.35, 7, 7))

def tiledir(): return HOME + '/combo-keisan/ConboKeisan/Assets.xcassets/'
TN = {}; BT, TH, TD = .20, .272, .165  # 牌の横・縦・厚み
def tile(n, loc, rot=(0, 0, 0), glass=False, back='#17784a', s=1):
    k = 'g' if glass else back
    if k not in TN:
        if glass: TN[k] = (mat('#d8f5e4', .06, trans=1), None)
        else: TN[k] = (mat('#f4ecd6', .22, coat=.4, sss=.1), mat(back, .25, coat=.4))
    A_, B_ = TN[k]; e = box(BT, TH, TD if glass else TD * .68, .018, loc=loc, rot=rot, m=A_); e.scale = (s,) * 3; f = TD / 2 if glass else TD * .34
    if B_: box(BT, TH, TD * .32, .018, loc=(0, 0, -TD * .5), m=B_, parent=e)
    if n:
        if n not in TN: TN[n] = imat(n, 0, .35, True)
        o = sheet(BT * .84, TH * .86, .01, TN[n], loc=(0, 0, f + .0012), parent=e)
    return e
def tpath(n):
    import glob
    return HOME + '/MahjongReader/src/assets/tiles/' + n + '.png'
def felt(c, n): floor(mat(c, .95, noise=n, nscale=5, bump=.35, bscale=420, sheen=.5))

def combo_keisan():
    floor(mat('#0d3324', .75, noise='#13452f', nscale=4)); random.seed(2)
    rate = [2, 6, 8.8, 7, 3.4, 5.2, 4.1, 9.8, 1.2]; row = ['Pin%d' % i for i in range(1, 10)]; row2 = ['Sou%d' % i for i in range(1, 10)]; row3 = ['Man%d' % i for i in range(1, 10)]; r2 = [3, 7.2, 5, 11.2, 8, 2.6, 8.8, 5, .8]; r3 = [1, 4, 6.5, 7.4, 9, 6, 3, 2, .6]
    def c(v): t = min(1, v / 10); return '#%02x%02x%02x' % tuple(int(p + (q - p) * t) for p, q in zip((52, 200, 110), (238, 60, 40))) if t > .5 or t < .2 else '#e8c23c'
    for j, (ns, rs) in enumerate(((row3, r3), (row, rate), (row2, r2))):
        for i, (n, v) in enumerate(zip(ns, rs)):
            x = -.96 + i * .235; y = .98 - j * .62; tile(tpath(n), (x, y, .085)); h = v * .075; box(.12, .05, h, .012, loc=(x, y + .215, h / 2), m=mat(c(v), .35, emit=.55, coat=.4))
    phone(SC + 'combo-keisan-03.png', (1.44, -.10, 0) if VIEW == 'wide' else (.72, -1.00, 0), (0, 0, -8), scale=.80, emit=.8)
    area((-2.2, 2.8, 4), 1.4, 200, '#fff0d8'); area((3, -3, 4), 3, 45, '#cfe8ff'); world('#1d5540', .5)
    return dict(exposure=.4, focus=(0, .3, .1))

def takken():
    felt('#0f4a24', '#1d6b36'); random.seed(9)
    known = ['Man4', 'Man5', 'Man6']; gl = ['Pin3', 'Pin4', 'Pin5', 'Sou6', 'Sou7', 'Sou8', 'Hatsu', 'Hatsu', 'Man2', 'Man3']
    for i, n in enumerate(gl): e = tile(tpath(n), (-1.02 + i * .222, .86, TH / 2 + .02), (86, 0, 0), True)
    area((-.02, 1.35, .3), .9, 24, '#c9ffd9', (0, .6, .15))
    riv = [['Pei', 'Man9', 'Sou1', 'Haku', 'Pin9', 'Man1'], ['Chun', 'Sou9', 'Pin1', 'Sou2', 'Man8', 'Pin7'], ['Pin2', 'Sou4', 'Nan']]
    for j, r in enumerate(riv):
        for i, n in enumerate(r): tile(tpath(n), (-.52 + i * .208 + random.gauss(0, .004), .36 - j * .285, .085), (0, 0, 180 + random.gauss(0, .8)))
    for i, n in enumerate(known): tile(tpath(n), (1.02 + i * .208, .38, .085), (0, 0, 180))
    e = tile(None, (1.08, -.42, .30), (58, 0, -20), s=1.9); text('読', .19, .006, MIN, .002, loc=(0, 0, .058), m=mat('#15181a', .4), parent=e)
    hd = ['Man3', 'Man4', 'Man5', 'Pin2', 'Pin3', 'Pin4', 'Pin6', 'Pin7', 'Sou3', 'Sou4', 'Sou5', 'Ton', 'Ton']
    for i, n in enumerate(hd): tile(tpath(n), (-1.05 + i * .206, -.98, TH / 2), (72, 0, 0))
    area((.4, 1.8, 4.6), 1.4, 230, '#ffe6bd'); area((-4, 1, 3), 2.4, 50, '#ffb46b'); area((4, -4, 4), 3, 25, '#a8c8ff'); world('#0d2016', .7)
    return dict(exposure=.4, focus=(.1, .1, .1), cams=dict(CAM, wide=((-.60, -4.9, 3.7), (-.52, .0, .02), 43), tall=((.10, -3.6, 5.3), (.10, -1.15, 0), 56)))

def mahjong_league():
    floor(mat('#7c1a22', .85, noise='#98262e', nscale=3, bump=.3, bscale=300, sheen=.6)); g = mat('#e6b34a', .16, 1); tx, ty = (-.34, .42)
    lathe([(0, 0), (.30, 0), (.30, .09), (.26, .12), (.10, .16), (.055, .24), (.05, .36), (.08, .42), (.20, .50), (.33, .68), (.40, .92), (.42, 1.08), (.435, 1.09), (.42, 1.06), (.385, .92), (.31, .70), (.18, .54), (0, .50)], loc=(tx, ty, .16), m=g)
    box(.74, .74, .16, .02, loc=(tx, ty, .08), m=mat('#2a0f0c', .2, coat=.7)); box(.40, .012, .085, .004, loc=(tx, ty - .374, .08), m=g)
    for s in (-1, 1): tube([(tx + s * .39, ty, 1.16), (tx + s * .62, ty, 1.12), (tx + s * .60, ty, .84), (tx + s * .27, ty, .76)], .028, m=g)
    e = tile(HOME + '/MahjongReader/src/assets/tiles/Sou1.png', (.52, .10, TH * .75), (80, 0, -16), back='#c8973f', s=1.5)
    for i, n in enumerate(['Haku', 'Hatsu', 'Chun']): tile(tpath(n), (-1.02 + i * .23, -.36 - i * .03, .085), (0, 0, 14 + i * 6), back='#c8973f')
    for i in range(3):
        b = box(.86, .05, .026, .01, loc=(-.52 + i * .05, -.74 - i * .085, .014), rot=(0, 0, 7 - i * 5), m=mat('#f8f2e2', .3, coat=.4))
        ball(.013, (1, 1, .3), loc=(0, 0, .013), m=mat('#c23b32', .3), parent=b)
    phone(SC + 'mahjong-league-02.png', (1.08, -.42, 0) if VIEW == 'wide' else (.74, -.72, 0), (0, 0, -10), scale=.84)
    area((-2.2, 2.0, 4.2), 1.2, 260, '#ffe2b4'); area((3.4, 1.6, 3), 1.6, 80, '#ffd0a0'); area((2, -4, 4), 3, 40, '#ffffff'); world('#5a2a22', .6)
    return dict(exposure=.35, focus=(.1, .1, .3), cams=dict(CAM, wide=((-.70, -4.9, 4.3), (-.60, .22, .1), 42)))

k = globals()[SLUG.replace('-', '_')](); k.setdefault('cams', CAM)
# 卓見の章に使う寄りの絵（river / wall / hand / tile）
if SLUG == 'takken' and VIEW not in k['cams']:
    p, t, l, f = dict(river=((-.35, -1.6, 1.9), (-.02, .12, .05), 50, 3), wall=((-.75, -1.0, .95), (.0, .80, .16), 48, 2.2), hand=((-1.0, -2.7, 1.05), (.05, -.92, .16), 58, 2), tile=((.45, -2.0, 1.15), (1.04, -.35, .25), 62, 2))[VIEW]
    k.update(cams={VIEW: (p, t, l)}, focus=t, fstop=f * .5)
render(OUT, VIEW, W, H, SP, **k)
