#!/usr/bin/env python3
"""Ve xem truoc mo hinh Minecraft (JSON) bat ky: co uv, xoay phan tu, lat uv, alpha, texture dong (lay khung dau).
Dung de so sanh truoc/sau khi dung lai texture. Chieu truc giao nhin tu dong-bac-tren.
Dung: python3 tools/jrender.py <ten mo hinh>... [-o anh.png] [--assets thu_muc]
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources", "assets", "vn4")

D = np.array([1.0, 0.95, -1.0])
D = D / np.linalg.norm(D)
RIGHT = np.cross(-np.array([D[0], 0, D[2]]), np.array([0.0, 1.0, 0.0]))
RIGHT = RIGHT / np.linalg.norm(RIGHT)
VUP = np.cross(RIGHT, -D)
VUP = VUP / np.linalg.norm(VUP)
LIGHT = np.array([0.35, 0.8, -0.5])
LIGHT = LIGHT / np.linalg.norm(LIGHT)

NORMALS = {"north": (0, 0, -1), "south": (0, 0, 1), "east": (1, 0, 0), "west": (-1, 0, 0), "up": (0, 1, 0),
           "down": (0, -1, 0)}


def load_model(path_rel, assets=ASSETS):
    """path_rel: 'block/x' hoac 'item/x' (khong .json). Tra ve dict da gop parent (chi lay elements + textures)."""
    p = os.path.join(assets, "models", path_rel + ".json")
    j = json.load(open(p, encoding="utf-8"))
    out = {"elements": j.get("elements"), "textures": dict(j.get("textures", {}))}
    par = j.get("parent", "")
    if par and not par.startswith("minecraft:"):
        ns, _, rest = par.partition(":")
        if not _:
            rest = ns
        pm = load_model(rest, assets)
        if out["elements"] is None:
            out["elements"] = pm["elements"]
        tx = dict(pm["textures"])
        tx.update(out["textures"])
        out["textures"] = tx
    return out


def tex_path(ref, assets=ASSETS):
    rest = ref.split(":", 1)[-1]
    return os.path.join(assets, "textures", rest + ".png")


_cache = {}


def load_tex(ref, assets=ASSETS):
    p = tex_path(ref, assets)
    if p not in _cache:
        im = Image.open(p).convert("RGBA")
        w, h = im.size
        if h > w:
            im = im.crop((0, 0, w, w))
        _cache[p] = np.array(im)
    return _cache[p]


def default_uv(face, f, t):
    x0, y0, z0 = f
    x1, y1, z1 = t
    return {
        "north": [16 - x1, 16 - y1, 16 - x0, 16 - y0],
        "south": [x0, 16 - y1, x1, 16 - y0],
        "east": [16 - z1, 16 - y1, 16 - z0, 16 - y0],
        "west": [z0, 16 - y1, z1, 16 - y0],
        "up": [x0, z0, x1, z1],
        "down": [x0, 16 - z1, x1, 16 - z0],
    }[face]


def face_quad(face, f, t):
    """Tra ve (P0, U, V): P0 la goc uv (u0,v0), U la huong tang u, V huong tang v (toa do the gioi, chua xoay)."""
    x0, y0, z0 = f
    x1, y1, z1 = t
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    if face == "north":
        return (x1, y1, z0), (-dx, 0, 0), (0, -dy, 0)
    if face == "south":
        return (x0, y1, z1), (dx, 0, 0), (0, -dy, 0)
    if face == "east":
        return (x1, y1, z1), (0, 0, -dz), (0, -dy, 0)
    if face == "west":
        return (x0, y1, z0), (0, 0, dz), (0, -dy, 0)
    if face == "up":
        return (x0, y1, z0), (dx, 0, 0), (0, 0, dz)
    return (x0, y0, z1), (dx, 0, 0), (0, 0, -dz)


def rot_matrix(axis, ang):
    a = math.radians(ang)
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def sample_param(a, b, rot):
    """Tham so hien thi (a,b) -> tham so goc (a_s,b_s) khi mat xoay texture theo chieu kim dong ho."""
    rot = int(rot) % 360
    if rot == 90:
        return b, 1 - a
    if rot == 180:
        return 1 - a, 1 - b
    if rot == 270:
        return 1 - b, a
    return a, b


def render_model(model, size=256, assets=ASSETS, margin=0.86, view=None):
    els = model["elements"] or []
    tex = model["textures"]

    def resolve(v):
        seen = 0
        while v and v.startswith("#") and seen < 6:
            v = tex.get(v[1:])
            seen += 1
        return v

    lo = np.array([0.0, 0.0, 0.0])
    hi = np.array([16.0, 16.0, 16.0])
    for e in els:
        lo = np.minimum(lo, np.array(e["from"], float))
        hi = np.maximum(hi, np.array(e["to"], float))
    corners = np.array([(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])], float)
    cx, cy = corners @ RIGHT, corners @ VUP
    scale = size * margin / max(cx.max() - cx.min(), cy.max() - cy.min())
    ox = size / 2 - (cx.min() + cx.max()) / 2 * scale
    oy = size / 2 + (cy.min() + cy.max()) / 2 * scale

    def scr(p):
        p = np.asarray(p, float)
        return np.array([p @ RIGHT * scale + ox, oy - p @ VUP * scale])

    img = np.zeros((size, size, 4), np.uint8)
    zb = np.full((size, size), -1e9)
    for e in els:
        f, t = e["from"], e["to"]
        R = None
        org = None
        r = e.get("rotation")
        if r and r.get("angle", 0):
            R = rot_matrix(r["axis"], r["angle"])
            org = np.array(r["origin"], float)
        for face, fd in e["faces"].items():
            ref = resolve(fd.get("texture"))
            if not ref:
                continue
            T = load_tex(ref, assets)
            th, tw = T.shape[:2]
            p0, U, V = face_quad(face, f, t)
            p0, U, V = np.array(p0, float), np.array(U, float), np.array(V, float)
            n = np.array(NORMALS[face], float)
            if R is not None:
                p0 = (R @ (p0 - org)) + org
                U = R @ U
                V = R @ V
                n = R @ n
            if n @ D <= 1e-6:
                continue
            if np.linalg.norm(U) < 1e-9 or np.linalg.norm(V) < 1e-9:
                continue
            uv = fd.get("uv") or default_uv(face, f, t)
            s0 = scr(p0)
            su, sv = scr(p0 + U) - s0, scr(p0 + V) - s0
            M = np.array([[su[0], sv[0]], [su[1], sv[1]]])
            if abs(np.linalg.det(M)) < 1e-9:
                continue
            Mi = np.linalg.inv(M)
            quad = np.array([s0, s0 + su, s0 + su + sv, s0 + sv])
            x_lo, x_hi = max(0, int(quad[:, 0].min()) - 1), min(size - 1, int(quad[:, 0].max()) + 1)
            y_lo, y_hi = max(0, int(quad[:, 1].min()) - 1), min(size - 1, int(quad[:, 1].max()) + 1)
            if x_hi < x_lo or y_hi < y_lo:
                continue
            xs, ys = np.meshgrid(np.arange(x_lo, x_hi + 1) + 0.5, np.arange(y_lo, y_hi + 1) + 0.5)
            dx, dy = xs - s0[0], ys - s0[1]
            a = Mi[0, 0] * dx + Mi[0, 1] * dy
            b = Mi[1, 0] * dx + Mi[1, 1] * dy
            m = (a >= 0) & (a < 1) & (b >= 0) & (b < 1)
            if not m.any():
                continue
            ii, jj = np.nonzero(m)
            aa, bb = a[m], b[m]
            pts = p0[None, :] + aa[:, None] * U[None, :] + bb[:, None] * V[None, :]
            depth = pts @ D
            X, Y = x_lo + jj, y_lo + ii
            ok = depth > zb[Y, X]
            if not ok.any():
                continue
            aa, bb, X, Y, depth = aa[ok], bb[ok], X[ok], Y[ok], depth[ok]
            rot = fd.get("rotation", 0)
            if rot:
                aa, bb = (lambda r_: (np.where(r_ == 90, bb, np.where(r_ == 180, 1 - aa, np.where(r_ == 270, 1 - bb, aa))),
                                      np.where(r_ == 90, 1 - aa, np.where(r_ == 180, 1 - bb, np.where(r_ == 270, aa, bb)))))(int(rot) % 360)
            u = uv[0] + aa * (uv[2] - uv[0])
            v = uv[1] + bb * (uv[3] - uv[1])
            tu = np.clip(np.floor(u / 16 * tw).astype(int), 0, tw - 1)
            tv = np.clip(np.floor(v / 16 * th).astype(int), 0, th - 1)
            col = T[tv, tu].astype(float)
            vis = col[:, 3] >= 128
            if not vis.any():
                continue
            sh = float(np.clip(0.62 + 0.45 * (n @ LIGHT), 0.35, 1.0))
            X, Y, depth, col = X[vis], Y[vis], depth[vis], col[vis]
            zb[Y, X] = depth
            img[Y, X, :3] = np.clip(col[:, :3] * sh, 0, 255).astype(np.uint8)
            img[Y, X, 3] = 255
    return Image.fromarray(img, "RGBA")


def sheet(images, labels, cell=256, cols=4, bg=(52, 56, 66, 255), pad=6):
    rows = (len(images) + cols - 1) // cols
    W = cols * (cell + pad) + pad
    H = rows * (cell + pad + 14) + pad
    S = Image.new("RGBA", (W, H), bg)
    d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(images, labels)):
        x = pad + (i % cols) * (cell + pad)
        y = pad + (i // cols) * (cell + pad + 14)
        S.alpha_composite(im.resize((cell, cell), Image.NEAREST), (x, y + 14))
        d.text((x + 2, y), lb, fill=(235, 235, 235, 255))
    return S


def main():
    args = sys.argv[1:]
    out = "/tmp/jr.png"
    assets = ASSETS
    names = []
    i = 0
    while i < len(args):
        if args[i] == "-o":
            out = args[i + 1]
            i += 2
        elif args[i] == "--assets":
            assets = args[i + 1]
            i += 2
        else:
            names.append(args[i])
            i += 1
    ims = []
    for n in names:
        ims.append(render_model(load_model(n if "/" in n else "block/" + n, assets), 256, assets))
    sheet(ims, names).save(out)
    print(out)


if __name__ == "__main__":
    main()
