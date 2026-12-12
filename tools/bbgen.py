#!/usr/bin/env python3
"""Dung mo hinh khoi tu danh sach hop (cube) kieu Blockbench:
  - moi mo hinh co MOT texture rieng 32x32 (mo hinh phuc tap thi 64x64), UV tu chia khong chong cheo;
  - to mau co do bong theo huong mat, vien sang o canh tren/trai, vien toi o canh duoi/phai, van go/mây/gom;
  - mat bi che (sat hop khac, hoac day cham dat) bo di; mat day lon thu nho (khong nhin thay).
Hop: (ten, [x0,y0,z0], [x1,y1,z1], vat_lieu, xoay=(truc,goc) hoac None, bo_mat=[...] hoac None).
Vat lieu: ten thu tuc (MAT) hoac "T:ben/tren" lay hoa van tu o texture 16x16 cua furn_tex.
Goc xoay trong game chi cho -45, -22.5, 0, 22.5, 45 nen se duoc lam tron.
Tu thiet ke, khong dung texture hay mo hinh cua mod nao khac.
"""
import math

import numpy as np
from PIL import Image

import bbpaint

MAT = {
    "go": dict(base=(124, 78, 42), grain=1),
    "gomun": dict(base=(68, 42, 26), grain=1),
    "canh": dict(base=(86, 54, 34), grain=1),
    "son": dict(base=(146, 30, 24), gloss=1),
    "sonvang": dict(base=(146, 30, 24), gloss=1, inlay=1),
    "vang": dict(base=(206, 156, 52), metal=1),
    "may": dict(base=(196, 150, 86), weave=1),
    "gom": dict(base=(226, 232, 236), porcelain=1),
    "la": dict(base=(62, 116, 52), leaf=1),
    "hoa": dict(base=(238, 142, 172), petal=1),
    "nhuy": dict(base=(240, 200, 70), metal=1),
    "dat": dict(base=(164, 86, 60), clay=1),
    "datnung": dict(base=(150, 84, 52), clay=1),
    "dattoi": dict(base=(70, 46, 34), clay=1),
    "vai": dict(base=(150, 28, 32), cloth=1),
    "dongco": dict(base=(78, 128, 104), patina=1),
    "co": dict(base=(206, 32, 28), flag=1),
}
SH = {"up": 1.14, "north": 1.0, "south": 0.97, "east": 0.88, "west": 0.84, "down": 0.6}
DIRS = ("north", "east", "south", "west", "up", "down")
SNAP = (-45.0, -22.5, 0.0, 22.5, 45.0)


def lcg(seed):
    s = [seed & 0xFFFFFFFF]

    def nxt():
        s[0] = (s[0] * 1664525 + 1013904223) & 0xFFFFFFFF
        return s[0] / 4294967296.0
    return nxt


def cl(v):
    return 0 if v < 0 else 255 if v > 255 else int(round(v))


def snap(a):
    return min(SNAP, key=lambda s: abs(s - a))


class CMat:
    """Vat lieu mau phang theo tung mat: colors[huong] = danh sach (r,g,b,a) theo khung hinh; dyn[huong] = mat co doi mau giua cac khung
    (mat nuoc soi) thi them song va bot."""

    def __init__(self, colors, dyn):
        self.colors, self.dyn = colors, dyn


class Cube:
    def __init__(self, d):
        self.name, self.f, self.t, self.mat = d[0], list(map(float, d[1])), list(map(float, d[2])), d[3]
        self.rot = d[4] if len(d) > 4 else None
        self.skip = d[5] if len(d) > 5 and d[5] else []
        if self.rot:
            self.rot = (self.rot[0], snap(float(self.rot[1])))
            if self.rot[1] == 0:
                self.rot = None

    def dims(self, dr):
        dx, dy, dz = (self.t[i] - self.f[i] for i in range(3))
        if dr in ("north", "south"):
            return dx, dy
        if dr in ("east", "west"):
            return dz, dy
        return dx, dz


def covers(a0, a1, b0, b1):
    return a0 <= b0 + 1e-4 and a1 >= b1 - 1e-4


def hidden(c, dr, cubes):
    if dr in c.skip:
        return True
    if c.rot:
        return False
    if dr == "down" and c.f[1] <= 0.001:
        return True
    for o in cubes:
        if o is c or o.rot:
            continue
        f, t = c.f, c.t
        if dr == "north" and abs(o.t[2] - f[2]) < 1e-4 and covers(o.f[0], o.t[0], f[0], t[0]) and covers(o.f[1], o.t[1], f[1], t[1]):
            return True
        if dr == "south" and abs(o.f[2] - t[2]) < 1e-4 and covers(o.f[0], o.t[0], f[0], t[0]) and covers(o.f[1], o.t[1], f[1], t[1]):
            return True
        if dr == "west" and abs(o.t[0] - f[0]) < 1e-4 and covers(o.f[2], o.t[2], f[2], t[2]) and covers(o.f[1], o.t[1], f[1], t[1]):
            return True
        if dr == "east" and abs(o.f[0] - t[0]) < 1e-4 and covers(o.f[2], o.t[2], f[2], t[2]) and covers(o.f[1], o.t[1], f[1], t[1]):
            return True
        if dr == "down" and abs(o.t[1] - f[1]) < 1e-4 and covers(o.f[0], o.t[0], f[0], t[0]) and covers(o.f[2], o.t[2], f[2], t[2]):
            return True
        if dr == "up" and abs(o.f[1] - t[1]) < 1e-4 and covers(o.f[0], o.t[0], f[0], t[0]) and covers(o.f[2], o.t[2], f[2], t[2]):
            return True
    return False


def pack(items, W, H, smin=0.3):
    s = 1.0
    while s > smin:
        rects = [dict(f=f, w=max(1, int(math.floor(f["w"] * s + 0.5))), h=max(1, int(math.floor(f["h"] * s + 0.5)))) for f in items]
        rects.sort(key=lambda r: (-r["h"], -r["w"]))
        x = y = rowh = 0
        ok = True
        for r in rects:
            if x + r["w"] > W:
                x, y, rowh = 0, y + rowh, 0
            if y + r["h"] > H:
                ok = False
                break
            r["x"], r["y"] = x, y
            x += r["w"]
            rowh = max(rowh, r["h"])
        if ok:
            return rects, s
        s -= 0.05
    return None, 0


def paint_face(px, x0, y0, w, h, mat, dr, rnd, tiles, frame=0):
    rowk = [1 + (rnd() - 0.5) * 0.18 for _ in range(h)]
    colk = [1 + (rnd() - 0.5) * 0.18 for _ in range(w)]
    if isinstance(mat, str) and "|" in mat:  # "ben|tren": vat lieu cho mat ben, vat lieu cho mat tren/duoi
        a, _, b = mat.partition("|")
        mat = b if dr in ("up", "down") else a
    if isinstance(mat, str) and bbpaint.has(mat):
        bbpaint.paint(px, x0, y0, w, h, mat, dr, rnd)
        return
    tile = None
    ox = oy = 0
    cm = mat if isinstance(mat, CMat) else None
    if cm is not None:
        m = {}
    elif mat.startswith("T:"):
        side, _, top = mat[2:].partition("/")
        tname = (top or side) if dr in ("up", "down") else side
        tile = np.array(tiles[tname].convert("RGBA"))
        ox, oy = int(rnd() * 16), int(rnd() * 16)
        m = {}
    else:
        m = MAT[mat]
    for j in range(h):
        for i in range(w):
            k = SH[dr]
            if cm is not None:
                lst = cm.colors[dr]
                c = lst[min(frame, len(lst) - 1)]
                col = (int(c[0]), int(c[1]), int(c[2]))
                alpha = int(c[3])
                k *= 0.95 + rnd() * 0.1
                if cm.dyn.get(dr):
                    k *= 1.0 + 0.10 * math.sin(i * 0.9 + j * 0.7 + frame * 0.9)
                    if ((i * 7 + j * 13 + frame * 5 + i * j) % 17) == 0:
                        k *= 1.28
            elif tile is not None:
                c = tile[(oy + j) % 16, (ox + i) % 16]
                col = (int(c[0]), int(c[1]), int(c[2]))
                alpha = int(c[3])
                k *= 0.92 + rnd() * 0.08
            else:
                col = m["base"]
                alpha = 255
            if w >= 3 or h >= 3:
                if j == 0:
                    k *= 1.2
                if j == h - 1:
                    k *= 0.78
                if i == 0:
                    k *= 1.07
                if i == w - 1:
                    k *= 0.88
            elif w >= 2 and h >= 2:
                if j == 0:
                    k *= 1.1
                if j == h - 1:
                    k *= 0.88
            if m.get("grain"):
                k *= colk[i] if h > w else rowk[j]
                if rnd() < 0.08:
                    k *= 0.82
            if m.get("gloss"):
                if (i + j) % 6 == 0:
                    k *= 1.2
                if rnd() < 0.05:
                    k *= 0.9
            if m.get("metal"):
                k *= 0.9 + rnd() * 0.22
                if (i + j) % 4 == 0:
                    k *= 1.18
            if m.get("weave"):
                k *= 1.12 if ((i >> 1) + (j >> 1)) % 2 else 0.86
            if m.get("clay"):
                k *= 0.92 + rnd() * 0.16
            if m.get("cloth"):
                k *= 1.08 if (i + j) % 2 else 0.94
            if m.get("patina"):
                k *= 0.88 + rnd() * 0.26
                if rnd() < 0.1:
                    col = (150, 170, 120)
            if m.get("flag") and dr in ("north", "south") and w >= 5 and h >= 4:
                if STAR7[(j * 9) // h][(i * 9) // w] == "X":
                    col, k = (255, 222, 40), 1.0
            if m.get("leaf"):
                k *= 0.86 + rnd() * 0.3
                if j == h // 2:
                    k *= 0.8
            if m.get("petal"):
                k *= 0.94 + rnd() * 0.14
                if dr == "up":
                    col = (250, 190, 205)
            if m.get("inlay") and dr == "up" and w >= 6 and h >= 6:
                dx, dy = abs(i - (w - 1) / 2), abs(j - (h - 1) / 2)
                if i == 1 or j == 1 or i == w - 2 or j == h - 2:
                    col, k = (214, 168, 60), 1.05
                elif w >= 8 and dx + dy <= 1.6:
                    col, k = (214, 168, 60), 1.0
                elif w >= 8 and 2.4 <= dx + dy <= 3.1:
                    col, k = (110, 20, 16), 1.0
            if m.get("porcelain"):
                f = (j + 0.5) / h
                if dr not in ("up", "down") and (0.3 < f < 0.46 or 0.74 < f < 0.86):
                    col = (38, 86, 156)
                if dr not in ("up", "down") and h >= 5 and 0.46 <= f <= 0.74 and (i + j) % 4 == 0:
                    col = (96, 140, 204)
                k *= 0.96 + rnd() * 0.06
            px[y0 + j, x0 + i] = (cl(col[0] * k), cl(col[1] * k), cl(col[2] * k), alpha)


STAR7 = ["....X....", "....X....", "...XXX...", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", "..XXXXX..", ".XXX.XXX.", ".XX...XX."]


def in_star(px, py, rad):
    """Diem (px,py) (goc o tam, don vi theo mat) co nam trong sao nam canh ban kinh rad (rad tinh theo chieu rong mat)."""
    pts = []
    for n in range(10):
        a = -math.pi / 2 + n * math.pi / 5
        r = rad if n % 2 == 0 else rad * 0.382
        pts.append((r * math.cos(a), r * math.sin(a) * 1.1))
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def fnum(v):
    v = round(float(v), 4)
    return int(v) if v == int(v) else v


def build(defs, seed, tiles=None, sizes=(32, 64, 128), minscale=0.74, tex_ref="#0", frames=1):
    """Tra ve (elements, anh RGBA, kich thuoc, ti le)."""
    cubes = [Cube(d) for d in defs]
    items = []
    for ci, c in enumerate(cubes):
        for dr in DIRS:
            if hidden(c, dr, cubes):
                continue
            w, h = c.dims(dr)
            if w < 1e-4 or h < 1e-4:
                continue
            if c.mat == "co" and dr in ("north", "south"):
                w, h = w * 2, h * 2
            if dr == "down" and w * h > 9:
                w, h = min(w, 3), min(h, 3)
            items.append(dict(c=ci, dr=dr, w=w, h=h))
    chosen = None
    for S in sizes:
        rects, s = pack(items, S, S)
        if rects and (s >= minscale or S == sizes[-1]):
            chosen = (S, rects, s)
            break
    if not chosen:
        raise RuntimeError("khong du cho UV: %d mat" % len(items))
    S, rects, s = chosen
    px = np.zeros((S * frames, S, 4), np.uint8)
    for fr in range(frames):
        rnd = lcg(seed)
        for r in rects:
            c = cubes[r["f"]["c"]]
            paint_face(px, r["x"], r["y"] + fr * S, r["w"], r["h"], c.mat, r["f"]["dr"], rnd, tiles, fr)
    uvs = {}
    for r in rects:
        uvs[(r["f"]["c"], r["f"]["dr"])] = [r["x"] * 16.0 / S, r["y"] * 16.0 / S, (r["x"] + r["w"]) * 16.0 / S,
                                            (r["y"] + r["h"]) * 16.0 / S]
    els = []
    for ci, c in enumerate(cubes):
        faces = {}
        for dr in DIRS:
            if (ci, dr) in uvs:
                faces[dr] = {"uv": [fnum(v) for v in uvs[(ci, dr)]], "texture": tex_ref}
        if not faces:
            continue
        e = {"name": c.name, "from": [fnum(v) for v in c.f], "to": [fnum(v) for v in c.t]}
        if c.rot:
            ctr = [fnum((c.f[i] + c.t[i]) / 2) for i in range(3)]
            e["rotation"] = {"origin": ctr, "axis": c.rot[0], "angle": c.rot[1]}
        e["faces"] = faces
        els.append(e)
    return els, Image.fromarray(px, "RGBA"), S, s


def model_json(els, tex_ref_path, hand=True):
    return {"parent": "minecraft:block/block", "textures": {"0": tex_ref_path, "particle": tex_ref_path}, "elements": els}


# ------------------------------------------------------------------ ham ho tro dung hop
def octa(name, cx, cz, y0, y1, L, mat, skip=None):
    """Khoi tru 8 canh (xap xi hinh tru) tu 4 hop xoay 0/90/45/-45, dai L. Lech nhe chieu cao de khong nhap nhay mat."""
    wd = L * 0.41421
    out = []
    for i, (ax, rot) in enumerate(((0, None), (1, None), (0, ("y", 45)), (0, ("y", -45)))):
        e = 0.003 * i
        if ax == 0:
            f, t = [cx - L / 2, y0 + e, cz - wd / 2], [cx + L / 2, y1 - e, cz + wd / 2]
        else:
            f, t = [cx - wd / 2, y0 + e, cz - L / 2], [cx + wd / 2, y1 - e, cz + L / 2]
        out.append(("%s_%d" % (name, i), f, t, mat, rot, skip))
    return out


TILEMAP = {"go_h": "go", "go_v": "go", "mun_h": "gomun", "mun_v": "gomun", "tre_h": "tre", "tre_v": "tre", "trekho_h": "trekho",
           "trekho_v": "trekho", "may": "tresan", "chieu": "chieu", "son": "son", "dong": "dong", "dongco": "dongco", "gom": "gom",
           "giay": "giay", "ngoc": "ngoc", "qua_cam": "cam", "qua_do": "do", "qua_hong": "hong", "qua_luc": "buoi", "qua_vang": "chuoi",
           "sach_do": "sach_do", "sach_luc": "sach_luc", "sach_nau": "sach_nau", "sach_xanh": "sach_xanh", "vai_do": "vai", "dat": "dat",
           "dat_nung": "datnung", "la": "la", "co": "co", "long_do": "son", "long_vang": "vang", "lua": "lua", "dat_toi": "dattoi"}


def boxes_to_defs(boxes):
    """Doi hop cu (ten gach texture) sang hop moi dung bang mau pixel-art (bbpal.json)."""
    out = []
    for i, b in enumerate(boxes):
        side = TILEMAP.get(b[6], "go")
        top = TILEMAP.get(b[7], side) if len(b) > 7 and b[7] else side
        out.append(("b%d" % i, list(b[:3]), list(b[3:6]), side if side == top else side + "|" + top, None, None))
    return out
