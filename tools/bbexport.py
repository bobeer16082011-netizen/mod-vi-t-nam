#!/usr/bin/env python3
"""Xuat mo hinh khoi (models/block/<ten>.json + textures/block/m/<ten>.png) thanh doan JS gon de nap vao Blockbench:
VN2.p(ten, S, [[tu,den,xoay|0,[uv x6]],...], png_base64). Dung de xem dung mo hinh that trong viewport Blockbench."""
import base64
import io
import json
import os
import sys

from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources", "assets", "vn4")
D = ["north", "east", "south", "west", "up", "down"]


def f(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def export(name):
    m = json.load(open(os.path.join(ROOT, "models/block", name + ".json")))
    img = Image.open(os.path.join(ROOT, "textures/block/m", name + ".png")).convert("RGBA")
    S = img.size[0]
    if img.size[0] != img.size[1]:
        S = img.size[0]
    q = img.quantize(colors=48, method=Image.FASTOCTREE, dither=Image.NONE)
    bio = io.BytesIO()
    q.save(bio, "PNG", optimize=True)
    b64 = base64.b64encode(bio.getvalue()).decode().replace("/", "~")
    els = []
    for e in m["elements"]:
        r = e.get("rotation")
        rr = 0 if not r else [("xyz".index(r["axis"])), f(r["angle"])] + [f(v) for v in r["origin"]]
        uvs = [[f(v) for v in e["faces"][d]["uv"]] if d in e["faces"] else 0 for d in D]
        els.append([[f(v) for v in e["from"]], [f(v) for v in e["to"]], rr, uvs])
    return "VN2.p(%s,%d,%s,%s)" % (json.dumps(name), S, json.dumps(els, separators=(",", ":")), json.dumps(b64))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        print(export(n))
