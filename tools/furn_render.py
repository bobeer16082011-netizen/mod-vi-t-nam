#!/usr/bin/env python3
"""Bo ve xem truoc don gian cho mo hinh toan hop (khong xoay phan tu): dung de tu kiem tra hinh dang
va tao icon 2D. Chieu truc giao nhin tu goc dong-bac-tren (thay mat truoc = huong bac, mat dong, mat tren).
Quy uoc UV giong game khi khong ghi uv: moi mat lay texture theo toa do the gioi (lap 16px).
"""
import math

import numpy as np
from PIL import Image

# huong nhin: tu (+x, +y, -z) vao tam
D = np.array([1.0, 0.95, -1.0])
D = D / np.linalg.norm(D)
UP = np.array([0.0, 1.0, 0.0])
RIGHT = np.cross(-np.array([D[0], 0, D[2]]), UP)
RIGHT = RIGHT / np.linalg.norm(RIGHT)
VUP = np.cross(RIGHT, -D)
VUP = VUP / np.linalg.norm(VUP)

SHADE = {"up": 1.0, "north": 0.82, "east": 0.66, "south": 0.7, "west": 0.6, "down": 0.45}


def faces_of(box):
    """box = (x0,y0,z0,x1,y1,z1, texname). Tra ve danh sach (ten mat, goc P0, vecto U, vecto V, texname)."""
    x0, y0, z0, x1, y1, z1, tx = box[:7]
    top = box[7] if len(box) > 7 and box[7] else tx
    out = []
    # chi can 3 mat nhin thay (bac, dong, tren)
    out.append(("north", (x0, y1, z0), (x1 - x0, 0, 0), (0, y0 - y1, 0), tx))
    out.append(("east", (x1, y1, z0), (0, 0, z1 - z0), (0, y0 - y1, 0), tx))
    out.append(("up", (x0, y1, z0), (x1 - x0, 0, 0), (0, 0, z1 - z0), top))
    return out


def uv(face, p):
    x, y, z = p
    if face == "north":
        return 16 - x, 16 - y
    if face == "south":
        return x, 16 - y
    if face == "east":
        return 16 - z, 16 - y
    if face == "west":
        return z, 16 - y
    if face == "up":
        return x, z
    return x, 16 - z


def render(boxes, textures, size=256, margin=0.9):
    """boxes: list (x0,y0,z0,x1,y1,z1,tex[,shade_mul]); textures: dict ten->PIL RGBA 16x16."""
    pts = []
    for b in boxes:
        x0, y0, z0, x1, y1, z1 = b[:6]
        for x in (x0, x1):
            for y in (y0, y1):
                for z in (z0, z1):
                    pts.append((x, y, z))
    P = np.array(pts, dtype=float)
    sx = P @ RIGHT
    sy = P @ VUP
    # khung co dinh theo khoi 16^3 de cac mon cung ti le
    corners = np.array([(x, y, z) for x in (0, 16) for y in (0, 16) for z in (0, 16)], dtype=float)
    cx = (corners @ RIGHT)
    cy = (corners @ VUP)
    minx, maxx, miny, maxy = cx.min(), cx.max(), cy.min(), cy.max()
    scale = size * margin / max(maxx - minx, maxy - miny)
    ox = size / 2 - (minx + maxx) / 2 * scale
    oy = size / 2 + (miny + maxy) / 2 * scale

    img = np.zeros((size, size, 4), dtype=np.uint8)
    zbuf = np.full((size, size), -1e9)
    tex = {k: np.array(v.convert("RGBA")) for k, v in textures.items()}

    def to_screen(p):
        p = np.asarray(p, dtype=float)
        return np.array([p @ RIGHT * scale + ox, oy - p @ VUP * scale])

    for b in boxes:
        for face, p0, U, V, tx in faces_of(b):
            p0 = np.array(p0, dtype=float)
            U = np.array(U, dtype=float)
            V = np.array(V, dtype=float)
            if np.linalg.norm(U) < 1e-6 or np.linalg.norm(V) < 1e-6:
                continue
            quad = [p0, p0 + U, p0 + U + V, p0 + V]
            scr = np.array([to_screen(q) for q in quad])
            xmin = max(0, int(math.floor(scr[:, 0].min())) - 1)
            xmax = min(size - 1, int(math.ceil(scr[:, 0].max())) + 1)
            ymin = max(0, int(math.floor(scr[:, 1].min())) - 1)
            ymax = min(size - 1, int(math.ceil(scr[:, 1].max())) + 1)
            if xmax < xmin or ymax < ymin:
                continue
            # ma tran affine (a,b) -> man hinh
            su = to_screen(p0 + U) - to_screen(p0)
            sv = to_screen(p0 + V) - to_screen(p0)
            M = np.array([[su[0], sv[0]], [su[1], sv[1]]])
            det = np.linalg.det(M)
            if abs(det) < 1e-9:
                continue
            Mi = np.linalg.inv(M)
            xs, ys = np.meshgrid(np.arange(xmin, xmax + 1) + 0.5, np.arange(ymin, ymax + 1) + 0.5)
            s0 = to_screen(p0)
            dx = xs - s0[0]
            dy = ys - s0[1]
            a = Mi[0, 0] * dx + Mi[0, 1] * dy
            bb = Mi[1, 0] * dx + Mi[1, 1] * dy
            m = (a >= 0) & (a < 1) & (bb >= 0) & (bb < 1)
            if not m.any():
                continue
            ii, jj = np.nonzero(m)
            aa = a[m]
            bv = bb[m]
            pts3 = p0[None, :] + aa[:, None] * U[None, :] + bv[:, None] * V[None, :]
            depth = pts3 @ D
            t = tex[tx]
            X = xmin + jj
            Y = ymin + ii
            ok = depth > zbuf[Y, X]
            if not ok.any():
                continue
            X, Y, depth, pts3 = X[ok], Y[ok], depth[ok], pts3[ok]
            u, v = uv(face, (pts3[:, 0], pts3[:, 1], pts3[:, 2]))
            tu = np.floor(u + 1e-6).astype(int) % 16
            tv = np.floor(v + 1e-6).astype(int) % 16
            col = t[tv, tu].astype(float)
            vis = col[:, 3] >= 128
            if not vis.any():
                continue
            X, Y, depth, col = X[vis], Y[vis], depth[vis], col[vis]
            sh = SHADE[face]
            zbuf[Y, X] = depth
            img[Y, X, 0] = (col[:, 0] * sh).astype(np.uint8)
            img[Y, X, 1] = (col[:, 1] * sh).astype(np.uint8)
            img[Y, X, 2] = (col[:, 2] * sh).astype(np.uint8)
            img[Y, X, 3] = 255
    return Image.fromarray(img, "RGBA")


def sheet(items, cell=256, cols=4, bg=(52, 56, 66, 255), pad=6):
    """items: list (ten, anh). Ghep thanh mot tam xem truoc."""
    from PIL import ImageDraw
    rows = (len(items) + cols - 1) // cols
    W = cols * (cell + pad) + pad
    H = rows * (cell + 16 + pad) + pad
    out = Image.new("RGBA", (W, H), bg)
    dr = ImageDraw.Draw(out)
    for i, (name, im) in enumerate(items):
        r, c = divmod(i, cols)
        x = pad + c * (cell + pad)
        y = pad + r * (cell + 16 + pad)
        out.paste(im.resize((cell, cell), Image.NEAREST), (x, y), im.resize((cell, cell), Image.NEAREST))
        dr.text((x + 3, y + cell + 2), name, fill=(235, 235, 235, 255))
    return out


def icon(boxes, textures, px=32, hi=256):
    """Icon 2D: ve lon roi thu nho bang trung binh (giu vien), cat vua khung."""
    big = render(boxes, textures, size=hi, margin=1.15)
    bbox = big.getbbox()
    if bbox is None:
        return Image.new("RGBA", (px, px))
    big = big.crop(bbox)
    w, h = big.size
    s = (px - 2) / max(w, h)
    nw, nh = max(1, round(w * s)), max(1, round(h * s))
    small = big.resize((nw, nh), Image.BOX)
    # lam sac net: nguong anpha
    a = small.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    small.putalpha(a)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    out.paste(small, ((px - nw) // 2, px - nh - 1), small)
    return out


def front(boxes, textures, size=256):
    """Nhin thang tu phia bac (mat truoc): ve cac mat bac, hop gan (z nho) de len tren."""
    s = size / 16.0
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = img.load()
    tex = {k: v.convert("RGBA").load() for k, v in textures.items()}
    for b in sorted(boxes, key=lambda b: -b[2]):
        x0, y0, z0, x1, y1, z1 = b[:6]
        tx = tex[b[6]]
        for X in range(int(x0 * s), int(x1 * s)):
            for Y in range(int((16 - y1) * s), int((16 - y0) * s)):
                if not (0 <= X < size and 0 <= Y < size):
                    continue
                x = X / s
                y = 16 - Y / s
                u = int(math.floor(16 - x)) % 16
                v = int(math.floor(16 - y)) % 16
                c = tx[u, v]
                if c[3] >= 128:
                    px[X, Y] = (int(c[0] * 0.9), int(c[1] * 0.9), int(c[2] * 0.9), 255)
    return img
