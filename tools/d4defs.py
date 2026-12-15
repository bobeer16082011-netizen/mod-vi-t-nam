#!/usr/bin/env python3
"""Dot 4 nhom B: dung defs (hinh khoi giu nguyen) tu mo hinh JSON cu, mau theo d4cfg.MAP, mat decal tach rieng.
   python3 tools/d4defs.py ten --scan   -> liet ke cac mau cu
   (d4gen.gen goi build(ten) de ghi tools/bb/<ten>.defs.json / .pal.json / .decals.json / .xf4.json)"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d4cfg  # noqa: E402
import d4decal  # noqa: E402
import dishdump  # noqa: E402
import zfight  # noqa: E402

D = ["north", "east", "south", "west", "up", "down"]
R = os.path.join(dishdump.RES, "models")
DECAL_KEYS = ("c", "d", "g")


def old_xf(name):
    """Phep bien doi khoi -> vat pham (v' = 8 + (v-8)*s + t), suy ra tu hai mo hinh CU, chi tinh MOT LAN."""
    fp = os.path.join(HERE, "bb", name + ".xf4.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    blk = json.load(open(os.path.join(R, "block/%s.json" % name), encoding="utf-8"))["elements"]
    itm = json.load(open(os.path.join(R, "item/%s.json" % name), encoding="utf-8"))["elements"]
    lo_b = [min(e["from"][i] for e in blk) for i in range(3)]
    hi_b = [max(e["to"][i] for e in blk) for i in range(3)]
    lo_i = [min(e["from"][i] for e in itm) for i in range(3)]
    hi_i = [max(e["to"][i] for e in itm) for i in range(3)]
    s = (hi_i[0] - lo_i[0]) / (hi_b[0] - lo_b[0])
    assert abs(s - (hi_i[2] - lo_i[2]) / (hi_b[2] - lo_b[2])) < 1e-3, "ti le x/z khac nhau"
    t = [lo_i[i] - (8 + (lo_b[i] - 8) * s) for i in range(3)]
    r = {"s": round(s, 6), "t": [round(v, 5) for v in t]}
    json.dump(r, open(fp, "w"))
    return r


def scan(name):
    m, ims = dishdump.load(name)
    cnt = Counter()
    for i, e in enumerate(m["elements"]):
        for d, f in e["faces"].items():
            k = f["texture"][1:]
            if k in DECAL_KEYS:
                continue
            cnt[dishdump.swatch(ims[k], f["uv"], ims[k].size[0])] += 1
    return cnt


def build(name):
    old_xf(name)
    cfg = d4cfg.MAP[name]
    cmap, over = cfg["map"], cfg.get("el", {})
    m, ims = dishdump.load(name)
    out, miss = [], set()
    for i, e in enumerate(m["elements"]):
        cols, dec = {}, []
        for d, f in e["faces"].items():
            k = f["texture"][1:]
            if k in DECAL_KEYS:
                dec.append(d)
            else:
                cols[d] = dishdump.swatch(ims[k], f["uv"], ims[k].size[0])

        def pick(c):
            if c not in cmap:
                miss.add(c)
                return "plain"
            return cmap[c]
        sides = [cols[d] for d in D[:4] if d in cols]
        sc = Counter(sides).most_common(1)[0][0] if sides else (cols.get("up") or cols.get("down"))
        up, dn = cols.get("up", sc), cols.get("down", sc)
        side_m, up_m, dn_m = pick(sc), pick(up), pick(dn)
        cn, cs_, ce, cw = cols.get("north"), cols.get("south"), cols.get("east"), cols.get("west")
        ns_m = pick(cn) if (cn and cn == cs_ and cn != sc) else side_m
        ew_m = pick(ce) if (ce and ce == cw and ce != sc) else side_m
        if side_m == up_m == dn_m == ns_m == ew_m:
            mat = side_m
        elif ns_m == ew_m == side_m:
            mat = "%s|%s|%s" % (side_m, up_m, dn_m)
        else:
            mat = "|".join([side_m, up_m, dn_m, ns_m, ew_m])
        if str(i) in over:
            mat = over[str(i)]
        sk = "".join(d[0] for d in D if d not in e["faces"] or d in dec)
        if e["from"][1] <= 0.001 and "d" not in sk:
            sk += "d"
        r = e.get("rotation")
        rot = 0
        if r:
            ox, oy, oz = r["origin"]
            ang = r["angle"]
            rot = ["xyz".index(r["axis"]), int(ang) if float(ang).is_integer() else ang, ox, oy, oz]
        nm = "%s%d" % (mat.split("|")[0], i)
        row = [nm, [round(v, 4) for v in e["from"]], [round(v, 4) for v in e["to"]], mat, rot]
        if sk:
            row.append(sk)
        out.append((row, dec))
    assert not miss, "mau chua co trong d4cfg.MAP[%s]: %s" % (name, sorted(miss))
    defs = [r for r, _ in out]
    # manifest decal: ten khoi lay theo chi so khoi cu (khoi khong doi thu tu)
    man = []
    for key, fn, _grp, faces, cube in d4decal.JOBS.get(name, []):
        cn = defs[cube][0] if isinstance(cube, int) else cube
        have = out[cube][1] if isinstance(cube, int) else None
        assert have is None or sorted(have) == sorted(faces), (name, cube, have, faces)
        man.append({"cube": cn, "faces": faces, "tex": key})
    defs, left = zfight.fix(defs)
    for lf in left:
        print("CANH BAO khong tu sua duoc z-fight:", lf)
    return defs, man


if __name__ == "__main__":
    for n in sys.argv[1:]:
        if n.startswith("--"):
            continue
        print(n, dict(scan(n)))
