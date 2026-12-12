#!/usr/bin/env python3
"""To mau phong cach pixel-art cho mo hinh bbgen: moi vat lieu la bang 4 muc (toi, vua, sang, diem sang) trong bbpal.json,
mat nao cung bat dau tu muc theo huong anh sang (tren sang, tay/duoi toi), them hoa van (van go, mat tre, soi may...),
vien sang o canh tren/trai, vien toi canh duoi/phai chi khi mat du lon (>=4 texel). Ban JS tuong ung (cung thu tu goi rnd) nam trong
phien Blockbench de xem truoc; hai ban phai cho cung ket qua."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PAL = {k: [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in v] for k, v in json.load(open(os.path.join(HERE, "bbpal.json"))).items()}
PAT = {"go": "grain", "gomun": "grain", "canh": "grain", "tre": "trepole", "trekho": "tretam", "trevang": "trepole", "trenut": "clay", "tretam": "tretam", "day": "rope", "son": "gloss", "sonvang": "inlay",
       "vang": "metal", "nhuy": "metal", "may": "weave", "chieu": "weave", "gom": "porcelain", "la": "leaf", "hoa": "petal",
       "mai": "petal", "dat": "clay", "datnung": "clay", "dattoi": "clay", "sat": "metal", "vai": "cloth", "vaixanh": "cloth",
       "vaitrang": "cloth", "giay": "plain", "ngoc": "gloss", "dongco": "patina", "dong": "metal", "lua": "flame", "co": "flag", "mattrong": "trong", "tresan": "weave", "sach_do": "cloth", "sach_luc": "cloth",
       "sach_nau": "cloth", "sach_xanh": "cloth", "kinh": "plain", "hoa2": "petal", "hoa3": "petal", "mai2": "petal", "mai3": "petal",
       "cam": "clay", "chuoi": "plain", "buoi": "clay", "xoai": "plain", "hong": "plain", "do": "plain", "thom": "clay", "trang": "plain",
       "den": "plain", "thit": "clay", "tim": "plain", "xam": "clay", "kem": "plain", "da": "plain"}
BASE = {"up": 2, "north": 1, "east": 1, "south": 1, "west": 0, "down": 0}
STAR = ["....X....", "....X....", "...XXX...", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", "..XXXXX..", ".XXX.XXX.", ".XX...XX."]


def has(mat):
    return mat in PAL


def lk(v):
    return -1 if v < 0.2 else (1 if v > 0.9 else 0)


def paint(px, x0, y0, w, h, mat, dr, rnd):
    pal = PAL[mat]
    pat = PAT.get(mat, "plain")
    rows = [rnd() for _ in range(h)]
    cols = [rnd() for _ in range(w)]
    for j in range(h):
        for i in range(w):
            u = rnd()
            idx = BASE[dr]
            d = 0
            use = pal
            sp = None
            if pat == "grain":
                d = lk(cols[i]) if h > w else lk(rows[j])
                if u < 0.06:
                    d -= 1
            elif pat == "trepole":
                if w <= 3 and h <= 3:
                    d = -1 if (i in (0, w - 1) or j in (0, h - 1)) else -2 if (w >= 2 and h >= 2) else 0
                    idx = 2
                else:
                    lat, span = (i, w) if h >= w else (j, h)
                    if span >= 3:
                        idx = 3 if lat == 0 else (1 if lat == span - 1 else 2)
                        if span >= 4 and lat == span - 2:
                            idx = 1
                    else:
                        idx = 2 if lat == 0 else 1
                    if u < 0.05:
                        d = -1
            elif pat == "tretam":
                lat, span = (j, h) if w >= h else (i, w)
                if span >= 2:
                    idx = 3 if lat == 0 else (0 if lat == span - 1 else 2)
                else:
                    idx = 2
                if u < 0.07 and 0 < lat < span - 1:
                    d = -1
            elif pat == "rope":
                d = -1 if (i + j) % 3 == 0 else (1 if (i + j) % 3 == 1 else 0)
            elif pat == "bamboo":
                n = (j if h >= w else i) % 6
                d = -1 if n == 0 else (1 if n == 1 else 0)
                if u < 0.04:
                    d += 1
                elif u > 0.94:
                    d -= 1
            elif pat == "gloss":
                if w >= 4 and h >= 4 and (i + j) % 7 == 0 and j <= h // 2:
                    d = 1
                if u < 0.04:
                    d = -1
            elif pat == "metal":
                d = 1 if (i + 2 * j) % 5 == 0 else 0
                if u < 0.05:
                    d -= 1
                elif u > 0.94:
                    d += 1
            elif pat == "weave":
                d = 1 if (((i >> 1) + j) % 2 == 0) else 0
                if u < 0.04:
                    d -= 1
            elif pat == "cloth":
                d = 1 if (i + j) % 2 else 0
                if u < 0.06:
                    d -= 1
            elif pat == "clay":
                d = -1 if u < 0.15 else (1 if u > 0.9 else 0)
            elif pat == "leaf":
                d = -1 if u < 0.25 else (1 if u > 0.75 else 0)
                if j == h // 2 and h >= 4:
                    d -= 1
            elif pat == "petal":
                d = 1 if u > 0.8 else (-1 if u < 0.12 else 0)
            elif pat == "plain":
                d = 1 if u > 0.93 else 0
            elif pat == "patina":
                d = -1 if u < 0.2 else (1 if u > 0.8 else 0)
                if u > 0.96:
                    sp = (150, 170, 120)
            elif pat == "porcelain":
                f = (j + 0.5) / h
                if dr not in ("up", "down") and (0.3 < f < 0.46 or 0.74 < f < 0.86):
                    use = PAL["xanh"]
                elif dr not in ("up", "down") and h >= 5 and 0.46 <= f <= 0.74 and (i + j) % 4 == 0:
                    use = PAL["xanh"]
                    d = 1
                if u > 0.95:
                    d += 1
            elif pat == "inlay":
                if dr == "up" and w >= 6 and h >= 6:
                    dx, dy = abs(i - (w - 1) / 2), abs(j - (h - 1) / 2)
                    if i == 1 or j == 1 or i == w - 2 or j == h - 2:
                        use, d = PAL["vang"], 0
                    elif w >= 8 and dx + dy <= 1.6:
                        use, d = PAL["vang"], 1
                    elif w >= 8 and 2.4 <= dx + dy <= 3.1:
                        use, d = pal, -1
                else:
                    if u < 0.04:
                        d = -1
                    if w >= 4 and h >= 4 and (i + j) % 7 == 0 and j <= h // 2:
                        d = 1
            elif pat == "trong":
                cx, cy = (w - 1) / 2, (h - 1) / 2
                dx, dy = i - cx, j - cy
                r = math.hypot(dx, dy)
                R = w / 2
                if dr == "up" and w >= 6:
                    ang = math.atan2(dy, dx) / (math.pi / 4)
                    near = abs(ang - round(ang)) * max(r, 0.01)
                    idx, d = 1, 0
                    if r < 1.4:
                        use, idx = PAL["vang"], 2
                    elif near < 0.55 and r < R * 0.56:
                        use, idx = PAL["dong"], 3
                    elif R * 0.62 < r < R * 0.74:
                        idx = 3 if (i + j) % 2 == 0 else 1
                        use = PAL["dong"]
                    elif R * 0.8 < r < R * 0.9:
                        use, idx = PAL["dong"], 2
                    elif u < 0.1:
                        d = -1
                else:
                    d = -1 if u < 0.15 else (1 if u > 0.88 else 0)
            elif pat == "flame":
                f = (j + 0.5) / h
                idx = 3 if f < 0.3 else (2 if f < 0.6 else 1)
                if u < 0.12:
                    d = -1
            elif pat == "flag":
                if dr in ("north", "south") and w >= 5 and h >= 4 and STAR[(j * 9) // h][(i * 9) // w] == "X":
                    use, idx, d = PAL["sao"], 2, 0
                elif u < 0.06:
                    d = -1
            if pat in ("trepole", "tretam"):
                d += BASE[dr] - 1
            if w >= 4 and h >= 4 and pat != "flame":
                if dr in ("up", "down"):
                    if i == 0 or j == 0:
                        d += 1
                    if i == w - 1 or j == h - 1:
                        d -= 1
                else:
                    if j == 0:
                        d += 1
                    if j == h - 1:
                        d -= 1
            idx = max(0, min(3, idx + d))
            c = sp or use[idx]
            px[y0 + j, x0 + i] = (c[0], c[1], c[2], 255)
