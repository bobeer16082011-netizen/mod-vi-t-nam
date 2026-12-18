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


def layout(defs, S0=32, k32=10, kmin=3, maxS=128):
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
        if c["r"] and c["r"][1]:
            ro = [c["r"][0], c["r"][1]] + [r3(v) for v in c["r"][2:5]]
        els.append([c["n"], [r3(v) for v in c["f"]], [r3(v) for v in c["t"]], ro, uv])
    return S, els, items, cs


def imul(a, b):
    v = (a * b) & 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def hs(a, b, c):
    h = imul(a, 73856093) ^ imul(b, 19349663) ^ imul(c, 83492791)
    h = imul(h ^ ((h & 0xFFFFFFFF) >> 13), 1274126177)
    return ((h ^ ((h & 0xFFFFFFFF) >> 16)) & 0xFFFFFFFF) % 1000


BASE = {"up": 2, "north": 1, "east": 1, "south": 1, "west": 0, "down": 0}


def paint_face(it, c, e, w, h, frame=0):
    """Cong lai H.paint cua bb4.js: tra ve danh sach mau (hex) theo hang."""
    d = it["d"]
    pat = e[4] if len(e) > 4 else "plain"
    b = BASE[d]
    cap = d in ("up", "down")
    n = min(w, h)
    sd = len(c["n"])
    out = []
    for j in range(h):
        for i in range(w):
            tn = b
            k = i if w <= h else j
            l = j if w <= h else i
            if pat in ("pole", "plank"):
                if cap:
                    if i == 0 or j == 0 or i == w - 1 or j == h - 1:
                        tn = b - 1
                    elif w >= 4 and h >= 4 and i == (w >> 1) and j == (h >> 1):
                        tn = b - 2
                else:
                    if n >= 2:
                        if k == 0:
                            tn = b + 1
                        elif k == n - 1:
                            tn = b - 1
                    if n >= 4 and 0 < k < n - 1 and hs(k, l >> 2, sd) % 4 == 0:
                        tn = b - 1
                    if pat == "plank" and l % 11 == 10 and k > 0:
                        tn = b - 1
            elif pat == "grain":
                g = hs(k, l >> 3, 7) % 5
                if g == 0:
                    tn = b - 1
                elif g == 1 and hs(k, l, 3) % 4 == 0:
                    tn = b + 1
            elif pat == "weave":
                tn = b if (((i >> 1) + j) & 1) else b - 1
            elif pat == "rope":
                tn = b if ((i + j) % 4) < 2 else b - 1
            elif pat == "gloss":
                if i + j <= 1 and w >= 3:
                    tn = b + 1
                elif hs(i, j, sd) % 11 == 0:
                    tn = b - 1
            elif pat == "gan":
                m = w >> 1
                if i == m:
                    tn = b + 1
                elif ((j + abs(i - m)) & 3) == 0:
                    tn = b - 1
            elif pat == "min":
                pass
            elif pat == "dom":
                r = hs(i, j, sd)
                if r % 47 == 0:
                    tn = b - 2
                elif r % 13 == 0:
                    tn = b - 1
                elif r % 17 == 0:
                    tn = b + 1
            elif pat == "bark":
                g = hs(k, 0, sd) % 5
                if g == 0:
                    tn = b - 1
                elif g == 1:
                    tn = b + 1
                if hs(k, l >> 1, sd + 5) % 7 == 0:
                    tn = b - 2
                elif hs(k, l, sd + 9) % 19 == 0:
                    tn = b + 1
            elif pat == "ring":
                X = 2 * i - (w - 1)
                Y = 2 * j - (h - 1)
                s_ = math.isqrt(X * X + Y * Y)
                if s_ <= 1:
                    tn = b - 2
                elif (s_ >> 1) & 1:
                    tn = b - 1
            elif pat == "sui":
                r = hs(i, j, sd + frame * 131)
                if r % 7 == 0:
                    tn = b - 1
                elif r % 5 == 0:
                    tn = b + 1
            elif pat == "lua":
                tp = (h >> 2) + hs(i, frame, sd) % ((h >> 1) + 1)
                eg = min(i, w - 1 - i)
                if eg < 2:
                    tp += (2 - eg) * (h >> 3)
                if j < tp:
                    tn = -9
                else:
                    tn = min(3, ((j - tp) * 4) // max(1, h - tp))
            elif pat == "tua":
                am = (0, 1, 0, -1)[frame & 3]
                X = 2 * i - (w - 1)
                sw = math.floor(am * 2 * j / max(1, h - 1) + 0.5)
                dx = abs(X - 2 * sw)
                ce = math.floor(h * 0.4)
                if j < ce:
                    tn = b if dx <= 1 else -9
                    if tn >= 0 and j == 0:
                        tn = b - 1
                else:
                    if dx <= 3:
                        tn = b + ((i + j) & 1)
                        if dx == 1 and (j & 3) == 0:
                            tn = b - 1
                    else:
                        tn = -9
            elif pat == "hoa":
                R = (w if w < h else h) - 1
                X = 2 * i - (w - 1)
                Y = 2 * j - (h - 1)
                q = X * X + Y * Y
                R2 = R * R
                ax = -X if X < 0 else X
                ay = -Y if Y < 0 else Y
                df = ax - ay if ax > ay else ay - ax
                if q * 100 >= R2 * 100:
                    tn = -9
                elif q * 100 >= R2 * 81:
                    tn = b - 1
                elif q * 100 >= R2 * 56 and q * 100 < R2 * 72:
                    tn = b + 1
                elif q * 100 < R2 * 50 and (ax * 100 <= R * 14 or ay * 100 <= R * 14):
                    tn = b + 1
                elif q * 100 < R2 * 50 and df * 100 <= R * 12:
                    tn = b - 1
            else:
                r = hs(i, j, sd)
                if r % 17 == 0:
                    tn = b + 1
                elif r % 13 == 0:
                    tn = b - 1
            if tn < -5:
                out.append(None)
                continue
            if pat not in ("pole", "plank", "lua", "tua") and w >= 4 and h >= 4:
                if i == 0 or j == 0:
                    tn += 1
                elif i == w - 1 or j == h - 1:
                    tn -= 1
            tn = max(0, min(3, tn))
            out.append(e[tn])
    return out


def simulate(defs, pal, frame=0):
    """Dung lai dung mo hinh + texture nhu BB4.build trong Blockbench. Tra ve (S, els, px_rle, pal_list)."""
    S, els, items, cs = layout(defs, 32)
    grid = [None] * (S * S)
    for it in items:
        c = cs[it["c"]]
        parts = c["m"].split("|")
        d = it["d"]
        pp = parts + [""] * (5 - len(parts))
        if d == "up":
            s = pp[1] or pp[0]
        elif d == "down":
            s = pp[2] or pp[1] or pp[0]
        elif d in ("north", "south"):
            s = pp[3] or pp[0]
        else:
            s = pp[4] or pp[0]
        e = pal.get(s) or pal[parts[0]]
        cols = paint_face(it, c, e, it["w"], it["h"], frame)
        for j in range(it["h"]):
            for i in range(it["w"]):
                grid[(it["y"] + j) * S + it["x"] + i] = cols[j * it["w"] + i]
    plist, idx, s = [], {}, []
    for g in grid:
        key = "t" if g is None else g
        if key not in idx:
            idx[key] = len(plist)
            plist.append("00000000" if g is None else g + "ff")
        s.append(L[idx[key]])
    s = "".join(s)
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        r = j - i
        out.append(s[i] + str(r) if r >= 4 else s[i] * r)
        i = j
    return S, els, "".join(out), plist


def decode(px, S):
    out = []
    for ch, n in re.findall(r"([A-Za-z])(\d*)", px):
        out.extend([ch] * (int(n) if n else 1))
    assert len(out) == S * S, (len(out), S * S)
    return out


def run(name, chk=None, icon=True):
    bbf = os.path.join(HERE, "bb", name + ".bb")
    if chk is not None or not os.path.exists(bbf):
        # che do gon: dung lai tu tools/bb/<ten>.defs.json + .pal.json, doi chieu tong kiem voi so Blockbench tra ve
        defs = json.load(open(os.path.join(HERE, "bb", name + ".defs.json"), encoding="utf-8"))
        pal0 = json.load(open(os.path.join(HERE, "bb", name + ".pal.json"), encoding="utf-8"))
        S, els, px, pl = simulate(defs, pal0)
        ej = json.dumps(els, separators=(",", ":"), ensure_ascii=False)
        got = {"S": S, "N": len(els), "ECK": sum(ord(c) for c in ej), "PCK": sum(ord(c) for c in px + "|" + json.dumps(pl, separators=(",", ":")))}
        if chk is not None:
            want = dict((k, int(v)) for k, v in (kv.split("=") for kv in chk.split()))
            assert got == want, "KHAC Blockbench: dung lai %s, Blockbench tra ve %s" % (got, want)
        d = {"n": name, "S": S, "px": px, "pal": pl, "els": els}
    else:
        d = None
    if d is None:
        lines = open(bbf, encoding="utf-8").read().rstrip("\n").split("\n")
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
            body = raw[1].strip()
            assert sum(ord(c) for c in body) == int(head["CHK"]), "tong kiem sai (chep sai)"
            d = json.loads(body)
        S = d["S"]
        if "els" not in d:
            defs = json.load(open(os.path.join(HERE, "bb", name + ".defs.json"), encoding="utf-8"))
            S2, els, _it, _cs = layout(defs, 32)
            assert S2 == S
            ej = json.dumps(els, separators=(",", ":"), ensure_ascii=False)
            assert sum(ord(c) for c in ej) == int(head["ECK"]) and len(els) == int(head["N"]), "hinh hop/UV khac Blockbench"
            d["els"] = els
    pal = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4, 6)) for h in d["pal"]]
    img = Image.new("RGBA", (S, S))
    img.putdata([pal[L.index(c)] for c in decode(d["px"], S)])
    tdir = os.path.join(furn.RES, "assets/%s/textures/block/m" % furn.NS)
    os.makedirs(tdir, exist_ok=True)
    anp = os.path.join(HERE, "bb", name + ".anim.json")
    if os.path.exists(anp):  # texture dong: moi khung ve lai cung bo cuc voi bang mau doi (vd than hong nhap nhay)
        assert chk is not None, "texture dong can che do --chk"
        an = json.load(open(anp, encoding="utf-8"))
        strip = Image.new("RGBA", (S, S * len(an["frames"])))
        for k, fr in enumerate(an["frames"]):
            pk = dict(pal0)
            pk.update(fr)
            S2, _e2, px2, pl2 = simulate(defs, pk, k)
            assert S2 == S
            pal2 = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4, 6)) for h in pl2]
            fi = Image.new("RGBA", (S, S))
            fi.putdata([pal2[L.index(c)] for c in decode(px2, S)])
            strip.paste(fi, (0, k * S))
        strip.save(os.path.join(tdir, name + ".png"))
        json.dump({"animation": {"frametime": an.get("frametime", 2), "interpolate": True}}, open(os.path.join(tdir, name + ".png.mcmeta"), "w"), indent=2)
    else:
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
    dcp = os.path.join(HERE, "bb", name + ".decals.json")
    if os.path.exists(dcp):  # tem trang tri (chu, sao, luoi...): mat rieng dung texture phu, tao bang tools/d4decal.py
        for dc in json.load(open(dcp, encoding="utf-8")):
            el = [e for e in els if e["name"] == dc["cube"]]
            assert len(el) == 1, "khong thay khoi decal %s" % dc["cube"]
            for fd in dc["faces"]:
                assert fd not in el[0]["faces"], "mat decal trung mat da dan texture chinh"
                el[0]["faces"][fd] = {"uv": dc.get("uv", [0, 0, 16, 16]), "texture": "#" + dc["tex"]}
            model["textures"][dc["tex"]] = "%s:block/m/%s_%s" % (furn.NS, name, dc["tex"])
            src = os.path.join(HERE, "bb", "decal", "%s_%s.png" % (name, dc["tex"]))
            Image.open(src).save(os.path.join(tdir, "%s_%s.png" % (name, dc["tex"])))
    for k, v in old.items():
        if k not in model:
            model[k] = v
    furn.jw(mp, model)
    if icon:
        ip = os.path.join(furn.RES, "assets/%s/textures/item/icon/%s.png" % (furn.NS, name))
        furn.icon_of(model).save(ip)
    open(os.path.join(HERE, "bb", name + ".imported"), "w").write("S=%d cubes=%d\n" % (S, len(els)))
    print(name, "S=%d" % S, "cubes=%d" % len(els), "mau=%d" % len(pal))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--chk" in a:  # python3 tools/bbimport.py ten --chk "S=64 N=65 ECK=.. PCK=.."
        k = a.index("--chk")
        run(a[0], a[k + 1])
    else:
        for n in a:
            run(n)
