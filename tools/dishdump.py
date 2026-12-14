#!/usr/bin/env python3
"""In ra cac khoi cua mon an *_dat cung mau cu (lay tu o UV trong texture cu). python3 tools/dishdump.py ten_khong_dat"""
import json
import os
import sys
from collections import Counter
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "src/main/resources/assets/vn4")
D2 = ["north", "east", "south", "west", "up", "down"]


def swatch(im, uv, S):
    x0, y0, x1, y1 = [v * S / 16 for v in uv]
    px = []
    for y in range(int(y0), max(int(y0) + 1, int(round(y1)))):
        for x in range(int(x0), max(int(x0) + 1, int(round(x1)))):
            if 0 <= x < S and 0 <= y < S:
                px.append(im.getpixel((x, y)))
    if not px:
        return None
    c = Counter(px).most_common(1)[0][0]
    return "%02x%02x%02x" % c[:3] if c[3] else "alpha"


def load(name):
    m = json.load(open(os.path.join(RES, "models/block/%s_dat.json" % name), encoding="utf-8"))
    tex = m["textures"]
    ims = {}
    for k, v in tex.items():
        if k != "particle":
            ims[k] = Image.open(os.path.join(RES, "textures/%s.png" % v.split(":")[1])).convert("RGBA")
    return m, ims


def dump(name):
    m, ims = load(name)
    print("==", name, "textures", {k: v for k, v in m["textures"].items() if k != "particle"})
    cnt = Counter()
    for i, e in enumerate(m["elements"]):
        cols = {}
        for d, f in e["faces"].items():
            k = f["texture"][1:]
            sw = swatch(ims[k], f["uv"], ims[k].size[0])
            cols[d] = sw
            cnt[sw] += 1
        side = [cols.get(d) for d in D2[:4] if d in cols]
        r = e.get("rotation")
        print("%2d f=%s t=%s %s side=%s up=%s dn=%s" % (i, [round(v, 2) for v in e["from"]], [round(v, 2) for v in e["to"]],
              ("rot=%s%s" % (r["axis"], r["angle"])) if r else "", "/".join(sorted(set(s for s in side if s))), cols.get("up"), cols.get("down")))
    print("colors:", dict(cnt))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        dump(n)
