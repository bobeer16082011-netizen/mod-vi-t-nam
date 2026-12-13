#!/usr/bin/env python3
"""Nhap mo hinh da dung va to mau trong Blockbench (xuat bang BB4.export) vao mod.
   python3 tools/bbimport.py ten  -> doc tools/bb/ten.bb, kiem tra tong kiem, ghi mo hinh + texture + icon."""
import json
import math
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import furn  # noqa: E402

L = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
D = ["north", "east", "south", "west", "up", "down"]


DIRS = ["north", "east", "south", "west", "up", "down"]
OPP = {"north": "south", "south": "north", "east": "west", "west": "east", "up": "down", "down": "up"}


def rj(v):
    return math.floor(v + 0.5)


def r3(v):
    v = rj(v * 1000) / 1000
    return int(v) if v == int(v) else v


def fr(c, d):
    f, t = c["f"], c["t"]
    if d == "north":
        return 2, f[2], [[f[0], t[0]], [f[1], t[1]]]
    if d == "south":
        return 2, t[2], [[f[0], t[0]], [f[1], t[1]]]
    if d == "west":
        return 0, f[0], [[f[2], t[2]], [f[1], t[1]]]
    if d == "east":
        return 0, t[0], [[f[2], t[2]], [f[1], t[1]]]
    if d == "down":
        return 1, f[1], [[f[0], t[0]], [f[2], t[2]]]
    return 1, t[1], [[f[0], t[0]], [f[2], t[2]]]


def hid(c, d, allc):
    if c["r"]:
        return False
    ax, p, r = fr(c, d)
    s = -1 if d in ("north", "west", "down") else 1
    out = p + s * 1e-4
    for o in allc:
        if o is c or o["r"]:
            continue
        if out < o["f"][ax] - 1e-9 or out > o["t"][ax] + 1e-9:
            continue
        ok = True
        for k in range(2):
            ai = (2 if k == 0 else 1) if ax == 0 else ((0 if k == 0 else 2) if ax == 1 else (0 if k == 0 else 1))
            if o["f"][ai] > r[k][0] + 1e-6 or o["t"][ai] < r[k][1] - 1e-6:
                ok = False
                break
        if ok:
            return True
    return False


def pack(items, S):
    o = sorted(items, key=lambda a: (-a["h"], -a["w"]))
    x = y = rh = 0
    for it in o:
        if it["w"] > S:
            return False
        if x + it["w"] > S:
            x = 0
            y += rh
            rh = 0
        if y + it["h"] > S:
            return False
        it["x"], it["y"] = x, y
        x += it["w"]
        rh = max(rh, it["h"])
    return True


def layout(defs, S0=32, k32=10, kmin=5, maxS=128):
    """Cong lai dung thuat toan BB4.build trong Blockbench (tools/bb/bb4.js) de tai tao UV va hop."""
    cs = [{"n": d[0], "f": d[1], "t": d[2], "m": d[3], "r": d[4] if len(d) > 4 and d[4] else 0, "s": d[5] if len(d) > 5 and d[5] else ""} for d in defs]
    S, ok = S0, False
    while not ok and S <= maxS:
        kk = 20
        while kk >= (k32 if S == 32 else kmin) and not ok:
            sc = kk / 20
            items = []
            for ci, c in enumerate(cs):
                for d in DIRS:
                    if d[0] in c["s"] or hid(c, d, cs):
                        continue
                    ax, p, r = fr(c, d)
                    w, h = r[0][1] - r[0][0], r[1][1] - r[1][0]
                    items.append({"c": ci, "d": d, "w": max(1, rj(w * S / 16 * sc)), "h": max(1, rj(h * S / 16 * sc))})
            ok = pack(items, S)
            kk -= 1
        if not ok:
            S *= 2
    assert ok, "khong vua"
    u = 16 / S
    els = []
    for ci, c in enumerate(cs):
        uv = []
        for d in DIRS:
            it = next((i for i in items if i["c"] == ci and i["d"] == d), None)
            uv.append(0 if not it else [r3(v * S / 16) for v in (it["x"] * u, it["y"] * u, (it["x"] + it["w"]) * u, (it["y"] + it["h"]) * u)])
        ro = 0
        if c["r"]:
            ro = [c["r"][0], c["r"][1]] + [r3(v) for v in c["r"][2:5]]
        els.append([c["n"], [r3(v) for v in c["f"]], [r3(v) for v in c["t"]], ro, uv])
    return S, els


def decode(px, S):
    out = []
    for ch, n in re.findall(r"([A-Za-z])(\d*)", px):
        out.extend([ch] * (int(n) if n else 1))
    assert len(out) == S * S, (len(out), S * S)
    return out


def run(name):
    lines = open(os.path.join(HERE, "bb", name + ".bb"), encoding="utf-8").read().rstrip("\n").split("\n")
    if lines[0].startswith("BB3"):  # xuat tung dong co tong kiem rieng
        head = dict(kv.split("=") for kv in lines[0].split()[1:])
        assert sum(ord(c) for c in lines[1]) == int(head["HK"]), "dong tieu de chep sai"
        d = json.loads(lines[1])
        px, bad = "", []
        for ln in lines[2:]:
            i, sm, t = ln.split(":", 2)
            if sum(ord(c) for c in t) != int(sm):
                bad.append(int(i))
            px += t
        assert not bad, "dong texture chep sai: %s" % bad
        d["px"] = px
    else:
        raw = "\n".join(lines).split("\n", 1)
        head = dict(kv.split("=") for kv in raw[0].split(";"))
        chk = int(head["CHK"])
        body = raw[1].strip()
        assert sum(ord(c) for c in body) == chk, "tong kiem sai: %d != %d (chep sai)" % (sum(ord(c) for c in body), chk)
        d = json.loads(body)
    S = d["S"]
    if "els" not in d:  # xuat gon: hinh hop/UV tai tao tu tools/bb/<ten>.defs.json, doi chieu tong kiem voi Blockbench
        defs = json.load(open(os.path.join(HERE, "bb", name + ".defs.json"), encoding="utf-8"))
        S2, els = layout(defs, 32)
        assert S2 == S, "kich thuoc texture khac: %d vs %d" % (S2, S)
        ej = json.dumps(els, separators=(",", ":"), ensure_ascii=False)
        assert sum(ord(c) for c in ej) == int(head["ECK"]) and len(els) == int(head["N"]), "hinh hop/UV khac Blockbench: %d vs %s" % (sum(ord(c) for c in ej), head["ECK"])
        d["els"] = els
    pal = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4, 6)) for h in d["pal"]]
    img = Image.new("RGBA", (S, S))
    img.putdata([pal[L.index(c)] for c in decode(d["px"], S)])
    tdir = os.path.join(furn.RES, "assets/%s/textures/block/m" % furn.NS)
    os.makedirs(tdir, exist_ok=True)
    img.save(os.path.join(tdir, name + ".png"))
    els = []
    for nm, f, t, ro, uvs in d["els"]:
        e = {"name": nm, "from": f, "to": t}
        if ro:
            e["rotation"] = {"origin": ro[2:5], "axis": "xyz"[ro[0]], "angle": ro[1]}
        faces = {}
        for dr, uv in zip(D, uvs):
            if uv:
                faces[dr] = {"uv": [round(v * 16 / S, 4) for v in uv], "texture": "#0"}
        e["faces"] = faces
        els.append(e)
    mp = os.path.join(furn.RES, "assets/%s/models/block/%s.json" % (furn.NS, name))
    old = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    model = {"parent": old.get("parent", "block/block"), "textures": {"0": "%s:block/m/%s" % (furn.NS, name), "particle": "%s:block/m/%s" % (furn.NS, name)}, "elements": els}
    for k, v in old.items():
        if k not in model:
            model[k] = v
    furn.jw(mp, model)
    ip = os.path.join(furn.RES, "assets/%s/textures/item/icon/%s.png" % (furn.NS, name))
    furn.icon_of(model).save(ip)
    print(name, "S=%d" % S, "cubes=%d" % len(els), "mau=%d" % len(pal))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        run(n)
