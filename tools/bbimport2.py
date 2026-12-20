#!/usr/bin/env python3
"""Nhap mo hinh DA DUNG TRONG BLOCKBENCH (khoi dat bang place_cube, UV + texture ve trong Blockbench).
Khong tinh lai UV hay texture: chi doc du lieu Blockbench tra ve.
  geo.json : danh sach khoi (ten, from, to, xoay) da dat vao Blockbench
  rle      : dong 'PAL ...' roi cac dong 'so:tong:chuoi' (tong kiem tung dong) - anh texture do Blockbench xuat
  uv       : JSON {ten_khoi: 'bac;dong;nam;tay;tren;duoi'}, moi mat 'x1,y1,x2,y2' (diem anh) hoac '-'
  python3 tools/bbimport2.py NAME geo.json file.rle uv.json CS [--dish SHORTNAME] [--no-icon]"""
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import furn  # noqa: E402

L = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
D = ["north", "east", "south", "west", "up", "down"]


def decode(px, n):
    import re
    out = []
    for ch, c in re.findall(r"([A-Za-z])(\d*)", px):
        out.extend([ch] * (int(c) if c else 1))
    assert len(out) == n, (len(out), n)
    return out


def read_rle(path):
    lines = [x for x in open(path, encoding="utf-8").read().split("\n") if x.strip()]
    assert lines[0].startswith("PAL ")
    pal = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4, 6)) for h in lines[0][4:].split(",")]
    px = ""
    for ln in lines[1:]:
        i, s, t = ln.split(":", 2)
        assert sum(map(ord, t)) == int(s), "dong %s chep sai" % i
        px += t
    return pal, px


def run(name, geo, rle, uvf, cs, icon=True, tex_name=None, anim=None):
    cubes = json.load(open(geo))
    uvs = json.load(open(uvf))
    # tong kiem hinh hop: cung cach Blockbench tinh (ten + from + to + xoay), so thuc dang JS
    def js(v):
        return json.dumps([round(x, 3) if x != int(x) else int(x) for x in v], separators=(",", ":"))
    tot = 0
    for e in cubes:
        ro = 0
        if "rot" in e:
            ro = [e["rot"][0], e["rot"][1]] + [round(x, 3) if x != int(x) else int(x) for x in e["origin"]]
        if ro:
            ro = [ro[0], int(ro[1]) if ro[1] == int(ro[1]) else ro[1]] + ro[2:]
        sjs = e["name"] + js(e["from"]) + js(e["to"]) + (json.dumps(ro, separators=(",", ":")) if ro else "0")
        tot += sum(map(ord, sjs))
    assert tot == int(cs), "hinh hop khac Blockbench: %d != %s" % (tot, cs)
    pal, px = read_rle(rle)
    flat = []
    import re
    for ch, c in re.findall(r"([A-Za-z])(\d*)", px):
        flat.extend([ch] * (int(c) if c else 1))
    S = int(round(len(flat) ** 0.5))
    assert S * S == len(flat)
    img = Image.new("RGBA", (S, S))
    img.putdata([pal[L.index(c)] for c in flat])
    tdir = os.path.join(furn.RES, "assets/%s/textures/block/m" % furn.NS)
    os.makedirs(tdir, exist_ok=True)
    mcm = os.path.join(tdir, name + ".png.mcmeta")
    if os.path.exists(mcm):
        os.remove(mcm)
    if anim:
        # anim: tep co cac dong 'PAL ...' (moi khung 1 bang mau, khung dau = khung goc) do Blockbench xuat;
        # diem anh giong het, chi doi bang mau -> ghep thanh dai doc + .mcmeta
        pals = []
        for ln in open(anim, encoding="utf-8").read().split("\n"):
            if ln.startswith("PAL "):
                pals.append([tuple(int(h[i:i + 2], 16) for i in (0, 2, 4, 6)) for h in ln[4:].split(",")])
        assert len(pals) >= 2 and all(len(q) == len(pal) for q in pals)
        strip = Image.new("RGBA", (S, S * len(pals)))
        for k, pq in enumerate(pals):
            fr = Image.new("RGBA", (S, S))
            fr.putdata([pq[L.index(c)] for c in flat])
            strip.paste(fr, (0, k * S))
        strip.save(os.path.join(tdir, name + ".png"))
        seq = [0, 1, 0, 2] if len(pals) >= 3 else [0, 1]
        furn.jw(mcm, {"animation": {"frametime": 4, "interpolate": True, "frames": seq}})
    else:
        img.save(os.path.join(tdir, name + ".png"))
    els = []
    for e in cubes:
        el = {"name": e["name"], "from": e["from"], "to": e["to"]}
        if "rot" in e:
            ang = e["rot"][1]
            el["rotation"] = {"origin": e["origin"], "axis": "xyz"[e["rot"][0]], "angle": int(ang) if ang == int(ang) else ang}
        faces = {}
        for d, f in zip(D, uvs[e["name"]].split(";")):
            if f != "-":
                x1, y1, x2, y2 = [float(v) for v in f.split(",")]
                faces[d] = {"uv": [round(v * 16 / S, 4) for v in (x1, y1, x2, y2)], "texture": "#0"}
        el["faces"] = faces
        els.append(el)
    mp = os.path.join(furn.RES, "assets/%s/models/block/%s.json" % (furn.NS, name))
    old = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    model = {"parent": old.get("parent", "minecraft:block/block"), "textures": {"0": "%s:block/m/%s" % (furn.NS, name), "particle": "%s:block/m/%s" % (furn.NS, name)}, "elements": els}
    for k, v in old.items():
        if k not in model:
            model[k] = v
    furn.jw(mp, model)
    if icon:
        furn.icon_of(model).save(os.path.join(furn.RES, "assets/%s/textures/item/icon/%s.png" % (furn.NS, name)))
    print(name, "S=%d" % S, "cubes=%d" % len(els), "mau=%d" % len(pal))


if __name__ == "__main__":
    a = sys.argv[1:]
    name, geo, rle, uvf, cs = a[:5]
    anim = a[a.index("--anim") + 1] if "--anim" in a else None
    if "--dish" in a:
        import bbimport
        import dishimport
        short = a[a.index("--dish") + 1]
        bbimport.run = lambda nm, chk=None, icon=True: run(nm, geo, rle, uvf, cs, icon=False, anim=anim)
        dishimport.run(short, None)
    else:
        run(name, geo, rle, uvf, cs, icon="--no-icon" not in a, anim=anim)
