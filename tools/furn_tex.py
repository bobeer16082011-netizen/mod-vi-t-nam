#!/usr/bin/env python3
"""Ve texture 16x16 cho do noi that (go, tre, son mai, may, vai, gom...). Tu thiet ke, khong sao chep.
Moi texture lap duoc lien tuc (tile). Tra ve dict ten -> anh PIL RGBA.
"""
import math
import random

from PIL import Image


def hexc(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def new(base):
    im = Image.new("RGBA", (16, 16), base)
    return im, im.load()


def planks(pal, seed, boards=2):
    """Van go nam ngang: nhieu tam van, vach toi o moi khe, vet van nhat/dam."""
    rng = random.Random(seed)
    im, px = new(pal[1])
    for _ in range(26):
        y, x, ln = rng.randrange(16), rng.randrange(16), rng.randint(3, 8)
        t = rng.choice((0, 2, 2, 3))
        for i in range(ln):
            px[(x + i) % 16, y] = pal[t]
    h = 16 // boards
    for b in range(boards):
        y0 = b * h
        for x in range(16):
            px[x, y0] = pal[0]
            px[x, (y0 + 1) % 16] = pal[2]
        # mat dinh (nut go) moi tam
        nx = rng.randrange(2, 14)
        px[nx, (y0 + h // 2) % 16] = pal[0]
        px[(nx + 1) % 16, (y0 + h // 2) % 16] = pal[0]
    return im


def bamboo(pal, seed, stalks=2):
    """Than tre doc: moi cay 8px rong, hai mep toi, vet sang, mat tre cach 8px."""
    rng = random.Random(seed)
    im, px = new(pal[1])
    w = 16 // stalks
    for s in range(stalks):
        x0 = s * w
        for y in range(16):
            px[x0, y] = pal[0]
            px[x0 + w - 1, y] = pal[0]
            px[x0 + 1, y] = pal[3]
            px[x0 + 2, y] = pal[2]
            px[x0 + w - 2, y] = pal[0] if w > 4 else pal[1]
            if rng.random() < 0.25:
                px[x0 + rng.randrange(3, max(4, w - 2)), y] = pal[2]
        off = (s * 5) % 16
        for k in (0, 8):
            ny = (off + k) % 16
            for x in range(x0, x0 + w):
                px[x, ny] = pal[0]
                px[x, (ny + 1) % 16] = pal[3]
    return im


def lacquer(pal, seed):
    """Son mai bong: nen dong mau, vet bong cheo nhe, vien toi."""
    rng = random.Random(seed)
    im, px = new(pal[1])
    for y in range(16):
        for x in range(16):
            if (x + y) % 16 in (3, 4, 5):
                px[x, y] = pal[2]
            if rng.random() < 0.08:
                px[x, y] = pal[0]
    for i in range(16):
        px[i, 0] = pal[0]
        px[i, 15] = pal[0]
        px[0, i] = pal[0]
        px[15, i] = pal[0]
    return im


def rattan(pal, seed):
    """May dan o ban co 4x4: o ngang va o doc xen ke."""
    im, px = new(pal[1])
    for cy in range(4):
        for cx in range(4):
            horiz = (cx + cy) % 2 == 0
            for j in range(4):
                for i in range(4):
                    x, y = cx * 4 + i, cy * 4 + j
                    edge = i in (0,) or j in (0,)
                    if horiz:
                        px[x, y] = pal[0] if j == 0 else (pal[2] if j == 1 else pal[1])
                    else:
                        px[x, y] = pal[0] if i == 0 else (pal[2] if i == 1 else pal[1])
                    if edge and (i + j) == 0:
                        px[x, y] = pal[0]
    return im


def mat(pal, seed):
    """Chieu coi: soi ngang 2px, chi doc moi 4px."""
    rng = random.Random(seed)
    im, px = new(pal[1])
    for y in range(16):
        for x in range(16):
            if y % 2 == 0:
                px[x, y] = pal[2]
            if x % 4 == 0:
                px[x, y] = pal[0]
            if rng.random() < 0.06:
                px[x, y] = pal[3]
    return im


def cloth(pal, trim, seed):
    """Vai do co hoa van chu thap vang nho."""
    rng = random.Random(seed)
    im, px = new(pal[1])
    for y in range(16):
        for x in range(16):
            if (x + y) % 2 == 0 and rng.random() < 0.5:
                px[x, y] = pal[2]
    for cx in (3, 11):
        for cy in (3, 11):
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                px[cx + dx, cy + dy] = trim
    for i in range(16):
        px[i, 0] = pal[0]
        px[i, 15] = pal[0]
    return im


def porcelain(seed):
    """Gom trang ve xanh: nen trang, hai dai xanh, song nuoc o giua."""
    white = [hexc("#c9d2dc"), hexc("#e9eef2"), hexc("#f8fafc")]
    blue = [hexc("#1f467f"), hexc("#2f62a8"), hexc("#5b8fd0")]
    im, px = new(white[1])
    for x in range(16):
        for y in (0, 1, 14, 15):
            px[x, y] = blue[1]
        px[x, 2] = blue[0]
        px[x, 13] = blue[0]
    # song nuoc
    for x in range(16):
        y = 7 + (1 if (x // 2) % 2 == 0 else 0)
        px[x, y] = blue[1]
        px[x, y + 1] = blue[0]
        if (x // 2) % 2 == 1:
            px[x, y - 1] = blue[2]
    for y in range(16):
        px[0, y] = tuple(max(0, c - 18) for c in px[0, y][:3]) + (255,)
    return im


def clay(pal, seed):
    rng = random.Random(seed)
    im, px = new(pal[1])
    for _ in range(40):
        x, y = rng.randrange(16), rng.randrange(16)
        px[x, y] = rng.choice((pal[0], pal[2]))
    for x in range(16):
        px[x, 0] = pal[0]
        px[x, 7] = pal[2]
        px[x, 8] = pal[0]
    return im


def leaves(pal, seed):
    rng = random.Random(seed)
    im, px = new(pal[1])
    for _ in range(70):
        x, y = rng.randrange(16), rng.randrange(16)
        px[x, y] = rng.choice((pal[0], pal[2], pal[2], pal[3]))
    return im


def soil(seed):
    rng = random.Random(seed)
    pal = [hexc("#3a2616"), hexc("#4b3220"), hexc("#5e4029")]
    im, px = new(pal[1])
    for _ in range(60):
        px[rng.randrange(16), rng.randrange(16)] = rng.choice(pal)
    return im


def metal(pal, seed):
    rng = random.Random(seed)
    im, px = new(pal[1])
    for y in range(16):
        for x in range(16):
            if (x - y) % 8 == 0:
                px[x, y] = pal[2]
            if rng.random() < 0.05:
                px[x, y] = pal[0]
    return im


def book(color, seed):
    """Gay sach: mau dac, hai dai vang o tren va duoi."""
    c = hexc(color)
    dark = tuple(max(0, v - 40) for v in c[:3]) + (255,)
    lite = tuple(min(255, v + 30) for v in c[:3]) + (255,)
    gold = hexc("#e2b83a")
    im, px = new(c)
    for y in range(16):
        for x in range(16):
            if x % 5 == 0:
                px[x, y] = dark
            if x % 5 == 1:
                px[x, y] = lite
    return im


def paper(seed):
    rng = random.Random(seed)
    pal = [hexc("#d8caa0"), hexc("#ece1bd"), hexc("#f6efd7")]
    im, px = new(pal[1])
    for y in range(0, 16, 2):
        for x in range(16):
            px[x, y] = pal[2]
    for _ in range(10):
        px[rng.randrange(16), rng.randrange(16)] = pal[0]
    return im


def flame(seed):
    rng = random.Random(seed)
    im, px = new(hexc("#f6c62c"))
    for y in range(16):
        for x in range(16):
            r = y / 15.0
            px[x, y] = hexc("#ffe27a") if r < 0.35 else (hexc("#f6a21e") if r < 0.7 else hexc("#e2661a"))
            if rng.random() < 0.1:
                px[x, y] = hexc("#fff3b0")
    return im


def bronze(seed):
    rng = random.Random(seed)
    pal = [hexc("#2f4a3c"), hexc("#4f7a5a"), hexc("#7a9a6a"), hexc("#a88a4a")]
    im, px = new(pal[1])
    for _ in range(70):
        px[rng.randrange(16), rng.randrange(16)] = rng.choice((pal[0], pal[2], pal[2], pal[3]))
    for y in (3, 4, 11, 12):
        for x in range(16):
            px[x, y] = pal[0] if y in (3, 11) else pal[2]
    return im


def flag():
    """Co do sao vang: mot sao o (4,4) cho mat bac, mot sao o (12,4) cho mat nam."""
    from PIL import ImageDraw
    red, yel = hexc("#cf2a1f"), hexc("#ffe21a")
    im = Image.new("RGBA", (16, 16), red)
    d = ImageDraw.Draw(im)
    for cx in (4, 12):
        pts = []
        for i in range(10):
            ang = math.radians(-90 + i * 36)
            rad = 3.2 if i % 2 == 0 else 1.35
            pts.append((cx + 0.5 + rad * math.cos(ang), 4.5 + rad * math.sin(ang)))
        d.polygon(pts, fill=yel)
    return im


def jade(seed):
    rng = random.Random(seed)
    pal = [hexc("#3c8c6a"), hexc("#62b890"), hexc("#8fd8b4"), hexc("#d4f2e2")]
    im, px = new(pal[1])
    for _ in range(60):
        px[rng.randrange(16), rng.randrange(16)] = rng.choice((pal[0], pal[2], pal[2]))
    for _ in range(6):
        px[rng.randrange(16), rng.randrange(16)] = pal[3]
    return im


def fruit(base, seed):
    c = hexc(base)
    rng = random.Random(seed)
    dark = tuple(max(0, v - 36) for v in c[:3]) + (255,)
    lite = tuple(min(255, v + 34) for v in c[:3]) + (255,)
    im, px = new(c)
    for _ in range(40):
        px[rng.randrange(16), rng.randrange(16)] = rng.choice((dark, lite))
    return im


def lantern_paper(base, rib, seed):
    """Giay dan long den: nen sang, gan doc toi hon, vien nhe."""
    c = hexc(base)
    dark = hexc(rib)
    lite = tuple(min(255, v + 28) for v in c[:3]) + (255,)
    rng = random.Random(seed)
    im, px = new(c)
    for y in range(16):
        for x in range(16):
            if x % 4 == 0:
                px[x, y] = dark
            elif x % 4 == 1:
                px[x, y] = lite
            if rng.random() < 0.05:
                px[x, y] = lite
    return im


def tone(im, mul=0.80, sat=0.92):
    """Lam toi va bot ruc nhe (dung cho ca bo texture noi that)."""
    out = im.copy()
    px = out.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            gray = 0.3 * r + 0.59 * g + 0.11 * b
            r = gray + (r - gray) * sat
            g = gray + (g - gray) * sat
            b = gray + (b - gray) * sat
            px[x, y] = (int(max(0, min(255, r * mul))), int(max(0, min(255, g * mul))),
                        int(max(0, min(255, b * mul))), a)
    return out


WOOD = [hexc("#5a3718"), hexc("#7d5026"), hexc("#9c6b36"), hexc("#b98748")]
WOOD_DARK = [hexc("#2b180b"), hexc("#43281a"), hexc("#5a3a26"), hexc("#6d4a32")]
BAMBOO_G = [hexc("#42601c"), hexc("#678f2e"), hexc("#86ac45"), hexc("#a8c966")]
BAMBOO_Y = [hexc("#8a6a20"), hexc("#c29b3a"), hexc("#d9b857"), hexc("#ecd27f")]
RED = [hexc("#6c1411"), hexc("#9c2019"), hexc("#bf3a2a")]
CLOTH_R = [hexc("#7e1519"), hexc("#b3262c"), hexc("#c94040")]
CLOTH_Y = [hexc("#8c6212"), hexc("#d9a521"), hexc("#efc545")]
RATTAN = [hexc("#7a5420"), hexc("#c89a52"), hexc("#e1bb74")]
MAT = [hexc("#8c7a45"), hexc("#c9b574"), hexc("#ddcc8f"), hexc("#b3a05c")]
CLAY = [hexc("#6e3322"), hexc("#a4553a"), hexc("#bf6c4c")]
LEAF = [hexc("#1f4a1c"), hexc("#2f6e2a"), hexc("#43902f"), hexc("#69b447")]
BRASS = [hexc("#7a5410"), hexc("#c0902c"), hexc("#e9c564")]
GOLD = hexc("#e8b93a")


def all_textures():
    t = {}
    t["go_h"] = planks(WOOD, 11)
    t["go_v"] = t["go_h"].transpose(Image.TRANSPOSE)
    t["mun_h"] = planks(WOOD_DARK, 12)
    t["mun_v"] = t["mun_h"].transpose(Image.TRANSPOSE)
    t["tre_v"] = bamboo(BAMBOO_G, 13)
    t["tre_h"] = t["tre_v"].transpose(Image.TRANSPOSE)
    t["trekho_v"] = bamboo(BAMBOO_Y, 14)
    t["trekho_h"] = t["trekho_v"].transpose(Image.TRANSPOSE)
    t["son"] = lacquer(RED, 15)
    t["may"] = rattan(RATTAN, 16)
    t["chieu"] = mat(MAT, 17)
    t["vai_do"] = cloth(CLOTH_R, GOLD, 18)
    t["gom"] = porcelain(20)
    t["dat_nung"] = clay(CLAY, 21)
    t["la"] = leaves(LEAF, 22)
    t["dat"] = soil(23)
    t["dong"] = metal(BRASS, 24)
    t["sach_do"] = book("#a32a2a", 25)
    t["sach_xanh"] = book("#2b5a8a", 26)
    t["sach_luc"] = book("#3b7a3f", 27)
    t["sach_nau"] = book("#7a4a22", 28)
    t["giay"] = paper(29)
    t["lua"] = flame(30)
    t["dongco"] = bronze(31)
    t["co"] = flag()
    t["ngoc"] = jade(32)
    t["qua_vang"] = fruit("#e6c42a", 33)
    t["qua_cam"] = fruit("#e8801c", 34)
    t["qua_luc"] = fruit("#7aa83a", 35)
    t["qua_hong"] = fruit("#d6407a", 36)
    t["qua_do"] = fruit("#c9302c", 37)
    # toi hon mot chut so voi ban dau (lua, co va long den giu nguyen vi la do phat sang/co)
    keep = {"lua", "co"}
    t = {k: (v if k in keep else tone(v)) for k, v in t.items()}
    t["long_do"] = lantern_paper("#d8321f", "#8e1a10", 41)
    t["long_vang"] = lantern_paper("#f2c32e", "#b8861a", 42)
    return t


if __name__ == "__main__":
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ref/tex"
    os.makedirs(out, exist_ok=True)
    for k, v in all_textures().items():
        v.save(os.path.join(out, k + ".png"))
    print("ok", len(all_textures()))
