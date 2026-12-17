#!/usr/bin/env python3
"""Dot 4: ve texture trang tri MOI (tem chu, lich, cau doi, sao co, luoi ban) - nen do tuoi, chu/vien vang, KHONG dung den thuan.
   python3 tools/d4decal.py            -> ghi tools/bb/decal/<mo hinh>_<khoa>.png + tools/bb/<mo hinh>.decals.json
   python3 tools/d4decal.py --js ten   -> in cac lenh BB4.decal(...) de gan tem vao Blockbench"""
import base64
import io
import json
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bb", "decal")
FONT = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

RED = (224, 36, 42)
RED_HI = (244, 62, 58)
RED_LO = (186, 24, 32)
RED_DK = (150, 16, 26)
GOLD = (246, 200, 80)
GOLD_HI = (255, 240, 138)
GOLD_MID = (224, 176, 48)
GOLD_LO = (184, 134, 28)
SHADOW = (106, 12, 20)


def hsh(a, b, c=0):
    h = (a * 73856093) ^ (b * 19349663) ^ (c * 83492791)
    h &= 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return (h ^ (h >> 16)) % 1000


def field(w, h, seed=1):
    """Nen do: sang o goc tren-trai, toi dan ve duoi-phai, co cham giay nhe."""
    im = Image.new("RGB", (w, h), RED)
    px = im.load()
    for y in range(h):
        for x in range(w):
            c = RED
            r = hsh(x, y, seed)
            if r % 23 == 0:
                c = RED_HI
            elif r % 19 == 0:
                c = RED_LO
            px[x, y] = c
    return im


def border(im, gold=True):
    """Vien: 2px vang ngoai, 1px do dam, 1px vang manh, o vuong vang o 4 goc."""
    w, h = im.size
    px = im.load()

    def ring(i, col_tl, col_br):
        for x in range(i, w - i):
            px[x, i] = col_tl
            px[x, h - 1 - i] = col_br
        for y in range(i, h - i):
            px[i, y] = col_tl
            px[w - 1 - i, y] = col_br
    ring(0, GOLD_HI, GOLD_MID)
    ring(1, GOLD, GOLD_LO)
    ring(2, RED_DK, RED_DK)
    ring(3, GOLD_MID, GOLD_LO)
    for (cx, cy) in ((6, 6), (w - 9, 6), (6, h - 9), (w - 9, h - 9)):
        for y in range(cy, cy + 3):
            for x in range(cx, cx + 3):
                px[x, y] = GOLD


def shift(m, dx, dy):
    w, h = len(m[0]), len(m)
    return [[(m[y - dy][x - dx] if 0 <= x - dx < w and 0 <= y - dy < h else False) for x in range(w)] for y in range(h)]


def paint_mask(im, m, ox, oy, shadow=True):
    """To mask vang: 2 lop sang o mep tren-trai, dam o mep duoi-phai, bong do sam ben duoi-phai."""
    px = im.load()
    w, h = len(m[0]), len(m)
    sl = shift(m, 1, 1)
    ul = shift(m, -1, -1)
    for y in range(h):
        for x in range(w):
            X, Y = ox + x, oy + y
            if not (0 <= X < im.size[0] and 0 <= Y < im.size[1]):
                continue
            if m[y][x]:
                if not (y > 0 and x > 0 and m[y - 1][x - 1]):
                    px[X, Y] = GOLD_HI
                elif not ul[y][x]:
                    px[X, Y] = GOLD_MID
                else:
                    px[X, Y] = GOLD
            elif shadow and sl[y][x]:
                px[X, Y] = SHADOW


def glyph_mask(ch, w, h, size, idx=3, ss=8, font=None, thr=120):
    f = ImageFont.truetype(font or FONT, size * ss, index=idx)
    big = Image.new("L", (w * ss, h * ss), 0)
    d = ImageDraw.Draw(big)
    bb = d.textbbox((0, 0), ch, font=f)
    d.text(((w * ss - (bb[2] - bb[0])) // 2 - bb[0], (h * ss - (bb[3] - bb[1])) // 2 - bb[1]), ch, font=f, fill=255)
    sm = big.resize((w, h), Image.BOX)
    p = sm.load()
    return [[p[x, y] >= thr for x in range(w)] for y in range(h)]


SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"


def chu(ch):
    """Chu can doi: net dam (Sans Black), can giua theo bbox that tren truc ngang va doc, an do o giua phia duoi."""
    im = field(64, 96, 3)
    border(im)
    px = im.load()
    W, H = 56, 58
    m = glyph_mask(ch, W, H, 52, font=SANS, thr=100)
    xs = [x for x in range(W) if any(m[y][x] for y in range(H))]
    ys = [y for y in range(H) if any(m[y])]
    ox = 32 - (xs[0] + xs[-1] + 1) // 2 + (xs[0] + xs[-1] + 1) % 2 * 0
    oy = 38 - (ys[0] + ys[-1] + 1) // 2
    paint_mask(im, m, ox, oy)
    for x in range(14, 51):  # duong ke vang ngan cach, doi xung qua x=32
        px[x, 68] = GOLD_MID
        px[x, 69] = GOLD_LO
    for dx in range(-3, 4):  # hinh thoi giua duong ke
        for dy in range(-3, 4):
            if abs(dx) + abs(dy) <= 3:
                px[32 + dx, 68 + dy] = GOLD_HI if dy <= 0 else GOLD
    for y in range(75, 86):  # an do (con dau) o giua phia duoi
        for x in range(27, 38):
            px[x, y] = RED_DK if (x in (27, 37) or y in (75, 85)) else RED_LO
    for y in range(77, 84):
        for x in range(29, 36):
            px[x, y] = GOLD_LO if (x in (29, 35) or y in (77, 83)) else RED_LO
    return im


DIG = {
    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
}


def digits(s, sc, gap):
    cols = []
    for ch in s:
        g = DIG[ch]
        cols.append([[g[y // sc][x // sc] == "1" for x in range(3 * sc)] for y in range(5 * sc)])
    h = 5 * sc
    w = sum(3 * sc for _ in cols) + gap * (len(cols) - 1)
    m = [[False] * w for _ in range(h)]
    x0 = 0
    for c in cols:
        for y in range(h):
            for x in range(3 * sc):
                m[y][x0 + x] = c[y][x]
        x0 += 3 * sc + gap
    return m


def lich():
    im = field(32, 40, 5)
    border(im)
    px = im.load()
    for x in range(5, 27):  # day phan cach duoi tieu de
        px[x, 15] = GOLD_LO
    m1 = digits("11", 2, 2)
    paint_mask(im, m1, (32 - len(m1[0])) // 2, 4, shadow=True)
    m2 = digits("20", 3, 2)
    paint_mask(im, m2, (32 - len(m2[0])) // 2, 18, shadow=True)
    return im


def cau_doi(text):
    im = field(24, 88, 7)
    px = im.load()
    for i, (a, b) in enumerate(((GOLD_HI, GOLD_MID), (GOLD, GOLD_LO), (RED_DK, RED_DK))):
        for x in range(i, 24 - i):
            px[x, i] = a
            px[x, 87 - i] = b
        for y in range(i, 88 - i):
            px[i, y] = a
            px[23 - i, y] = b
    for k, ch in enumerate(text):
        m = glyph_mask(ch, 16, 16, 15)
        paint_mask(im, m, 4, 4 + 16 * k)
    return im


def star(w=34, h=31):
    im = Image.new("RGB", (w, h), RED)
    px = im.load()
    for y in range(h):
        for x in range(w):
            c = RED
            if y < 1 or x < 1:
                c = RED_HI
            elif y >= h - 1 or x >= w - 1:
                c = RED_LO
            else:
                r = hsh(x, y, 9)
                if x % 7 == 0 and r % 3 == 0:
                    c = RED_LO
                elif r % 29 == 0:
                    c = RED_HI
            px[x, y] = c
    ss = 8
    big = Image.new("L", (w * ss, h * ss), 0)
    d = ImageDraw.Draw(big)
    cx, cy, ro, ri = w * ss / 2, h * ss / 2 + 0.6 * ss, 11.5 * ss, 4.6 * ss
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = ro if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=255)
    sm = big.resize((w, h), Image.BOX).load()
    m = [[sm[x, y] >= 128 for x in range(w)] for y in range(h)]
    paint_mask(im, m, 0, 0, shadow=False)
    return im


def bct_c():
    w, h = 46, 10
    im = Image.new("RGB", (w, h), (92, 56, 26))
    px = im.load()
    for x in range(w):
        px[x, 0], px[x, 1] = GOLD_HI, GOLD
        px[x, h - 2], px[x, h - 1] = GOLD_MID, GOLD_LO
    key = ["XXXXXXX.", "X.....X.", "X.XXX.X.", "X.X...X.", "X.XXXXX.", "X......."]
    for x in range(w):
        if 19 <= x <= 26:
            continue
        for y in range(6):
            if key[y][x % 8] == "X":
                px[x, 2 + y] = GOLD if y else GOLD_HI
    for (x, y) in ((22, 2), (23, 2), (21, 3), (22, 3), (23, 3), (24, 3), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4), (25, 4),
                   (21, 5), (22, 5), (23, 5), (24, 5), (22, 6), (23, 6)):
        px[x, y] = GOLD
    px[22, 2] = GOLD_HI
    px[23, 2] = GOLD_HI
    px[22, 4] = RED
    px[23, 4] = RED
    return im


def bct_g():
    im = Image.new("RGB", (16, 16), (170, 36, 28))
    px = im.load()
    for cy in (1, 6, 11):
        for cx in (1, 6, 11):
            for y in range(cy, cy + 4):
                for x in range(cx, cx + 4):
                    c = (214, 168, 100)
                    if x == cx or y == cy:
                        c = (238, 204, 140)
                    if x == cx + 3 or y == cy + 3:
                        c = (160, 122, 72)
                    px[x, y] = c
    for i in range(16):
        px[i, 0] = (206, 56, 40)
        px[0, i] = (206, 56, 40)
        px[i, 15] = (130, 22, 20)
        px[15, i] = (130, 22, 20)
    return im


JOBS = {
    "chu_phuc": [("d", lambda: chu("福"), "chu", ["north", "south"], 2)],
    "chu_loc": [("d", lambda: chu("祿"), "chu", ["north", "south"], 2)],
    "chu_tho": [("d", lambda: chu("壽"), "chu", ["north", "south"], 2)],
    "lich": [("d", lich, "lich", ["north"], 4)],
    "cau_doi": [("l", lambda: cau_doi("新春納餘慶"), "cau_doi", ["north", "south"], 1), ("r", lambda: cau_doi("佳節號長春"), "cau_doi", ["north", "south"], 4)],
    "co_dat": [("s", star, "co_dat", ["north", "south"], "vai_co")],
    "ban_che_tao": [("c", bct_c, None, ["north"], 12), ("c", None, None, ["south"], 13), ("g", bct_g, None, ["up"], 37)],
}


def build():
    os.makedirs(OUT, exist_ok=True)
    for name, jobs in JOBS.items():
        man = []
        for key, fn, _grp, faces, cube in jobs:
            if fn is not None:
                fn().convert("RGB").save(os.path.join(OUT, "%s_%s.png" % (name, key)))
            man.append({"cube": cube, "faces": faces, "tex": key})
        json.dump(man, open(os.path.join(HERE, "bb", name + ".decals.idx.json"), "w"))
        print(name, [m["tex"] for m in man])


def js(name):
    man = json.load(open(os.path.join(HERE, "bb", name + ".decals.json"), encoding="utf-8"))
    out = []
    for dc in man:
        im = Image.open(os.path.join(OUT, "%s_%s.png" % (name, dc["tex"]))).convert("RGB")
        b = io.BytesIO()
        im.save(b, "PNG", optimize=True)
        url = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
        out.append("BB4.decal(%s,%s,%s.split(\"~\").join(\"/\"),%s)" % (json.dumps(dc["cube"]), json.dumps(dc["faces"]), json.dumps(url.replace("/", "~")).replace("data:image~png", "data:image~png"), json.dumps(dc["tex"])))
    return "(function(){return [" + ",".join(out) + "].join(',');})()"


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--js":
        print(js(sys.argv[2]))
    else:
        build()
