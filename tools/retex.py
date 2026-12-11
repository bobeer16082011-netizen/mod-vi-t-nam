#!/usr/bin/env python3
"""Dung lai texture cho mo hinh co san (giu nguyen hinh khoi): lay mau trung binh tung mat tu texture cu,
roi xep UV khong chong cheo vao texture moi, to lai co do bong, vien sang, nhieu nhe (bbgen). Texture dong
(nau soi) duoc giu so khung hinh va cac mat doi mau giua khung se co song va bot.
Dung: python3 tools/retex.py block/noi_nau_soi_pho block/noi_nau ...   (ten mo hinh khong co .json)
"""
import json
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbgen  # noqa: E402

ASSETS = os.path.join(HERE, "..", "src", "main", "resources", "assets", "vn4")


def tex_file(ref):
    return os.path.join(ASSETS, "textures", ref.split(":", 1)[-1] + ".png")


def region_color(arr, uv, frame, size):
    """Mau trung binh (r,g,b,a) cua vung uv (don vi 0..16) o khung hinh frame; arr co chieu cao size*frames."""
    th, tw = arr.shape[:2]
    fh = size
    u0, v0, u1, v1 = uv
    x0, x1 = sorted((u0, u1))
    y0, y1 = sorted((v0, v1))
    a = int(np.floor(x0 / 16 * tw + 1e-6))
    b = max(a + 1, int(np.ceil(x1 / 16 * tw - 1e-6)))
    c = int(np.floor(y0 / 16 * fh + 1e-6)) + frame * fh
    d = max(c + 1, int(np.ceil(y1 / 16 * fh - 1e-6)) + frame * fh)
    reg = arr[max(0, c):min(th, d), max(0, a):min(tw, b)].reshape(-1, 4).astype(float)
    if reg.size == 0:
        return (128, 128, 128, 255)
    al = reg[:, 3]
    if al.mean() < 128:
        return (0, 0, 0, 0)
    w = al / max(al.sum(), 1e-6)
    rgb = (reg[:, :3] * w[:, None]).sum(0)
    return (int(rgb[0]), int(rgb[1]), int(rgb[2]), 255)


def retex(name, seed_extra=0):
    path = os.path.join(ASSETS, "models", name + ".json")
    j = json.load(open(path, encoding="utf-8"))
    base = os.path.basename(name)
    textures = j["textures"]
    own_var = None
    for var, ref in textures.items():
        if var != "particle" and os.path.basename(ref) == base:
            own_var = var
    if own_var is None:
        raise RuntimeError("khong tim thay texture rieng cua " + name)
    ref = textures[own_var]
    img = Image.open(tex_file(ref)).convert("RGBA")
    arr = np.array(img)
    tw, th = img.size
    frames = max(1, th // tw)
    fsize = tw
    els = j["elements"]
    defs, mapping = [], []
    for idx, e in enumerate(els):
        own = {d: fd for d, fd in e["faces"].items() if fd.get("texture") == "#" + own_var}
        if not own:
            continue
        colors, dyn = {}, {}
        for d, fd in own.items():
            uv = fd.get("uv") or [0, 0, 16, 16]
            cols = [region_color(arr, uv, f, fsize) for f in range(frames)]
            colors[d] = cols
            dyn[d] = frames > 1 and len({c[:3] for c in cols}) > 1
        skip = [d for d in bbgen.DIRS if d not in own]
        rot = None
        r = e.get("rotation")
        if r and r.get("angle", 0):
            rot = (r["axis"], r["angle"])
        defs.append(("e%d" % idx, e["from"], e["to"], bbgen.CMat(colors, dyn), rot, skip))
        mapping.append(idx)
    seed = sum(ord(c) * (i + 1) for i, c in enumerate(name)) + seed_extra
    new_els, newimg, size, scale = bbgen.build(defs, seed, None, frames=frames, tex_ref="#" + own_var)
    built = {int(e["name"][1:]): e for e in new_els}
    out_els = []
    for idx, e in enumerate(els):
        if idx in built:
            ne = dict(e)
            faces = {d: fd for d, fd in e["faces"].items() if fd.get("texture") != "#" + own_var}
            for d, fd in built[idx]["faces"].items():
                nf = dict(e["faces"][d]) if d in e["faces"] else {}
                nf.update(fd)
                nf.pop("rotation", None)
                faces[d] = nf
            if not faces:
                continue
            ne["faces"] = faces
            out_els.append(ne)
        else:
            out_els.append(e)
    j["elements"] = out_els
    return j, newimg, ref, size, scale, frames


def apply(name):
    j, newimg, ref, size, scale, frames = retex(name)
    with open(os.path.join(ASSETS, "models", name + ".json"), "w", encoding="utf-8") as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
        f.write("\n")
    newimg.save(tex_file(ref))
    print("  %-34s texture %dx%d x%d khung  ti le %.2f" % (name, size, size, frames, scale))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        apply(n)
