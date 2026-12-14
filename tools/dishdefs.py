#!/usr/bin/env python3
"""Sinh tools/bb/<ten>_dat.defs.json tu mo hinh khoi cu cua mon an (hinh dang giu nguyen), mau theo tools/dish_map.json.
   python3 tools/dishdefs.py banh_chung [--force]   (chi chay LAN DAU, truoc khi nhap mo hinh moi)"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dishdump  # noqa: E402

D = ["north", "east", "south", "west", "up", "down"]


def build(name):
    m, ims = dishdump.load(name)
    mp = json.load(open(os.path.join(HERE, "dish_map.json"), encoding="utf-8"))[name]
    cmap, over = mp["map"], mp.get("el", {})
    out, xs, miss = [], [], set()
    for i, e in enumerate(m["elements"]):
        cols = {}
        for d, f in e["faces"].items():
            k = f["texture"][1:]
            cols[d] = dishdump.swatch(ims[k], f["uv"], ims[k].size[0])

        def pick(c):
            if c not in cmap:
                miss.add(c)
                return "plain"
            return cmap[c]
        sides = [cols[d] for d in D[:4] if d in cols]
        sc = Counter(sides).most_common(1)[0][0] if sides else cols.get("up")
        up, dn = cols.get("up", sc), cols.get("down", sc)
        side_m, up_m, dn_m = pick(sc), pick(up), pick(dn)
        mat = side_m if (side_m == up_m == dn_m) else "%s|%s|%s" % (side_m, up_m, dn_m)
        if str(i) in over:
            mat = over[str(i)]
        sk = "".join(d[0] for d in D if d not in e["faces"])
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
        out.append(row)
    assert not miss, "mau chua co trong dish_map: %s" % sorted(miss)
    return out


if __name__ == "__main__":
    n = sys.argv[1]
    p = os.path.join(HERE, "bb", n + "_dat.defs.json")
    if os.path.exists(p) and "--force" not in sys.argv:
        sys.exit("da co %s (dung --force de sinh lai)" % p)
    d = build(n)
    json.dump(d, open(p, "w"), separators=(",", ":"))
    print(n, len(d), "khoi,", len(set(x[3] for x in d)), "vat lieu")


def xf(name):
    """Phep bien doi mo hinh vat pham -> khoi (scale quanh 8, tinh tien y/z), suy ra tu hai mo hinh CU. Luu bb/<ten>_dat.xf.json."""
    R = os.path.join(dishdump.RES, "models")
    blk = json.load(open(os.path.join(R, "block/%s_dat.json" % name), encoding="utf-8"))["elements"]
    itm = json.load(open(os.path.join(R, "item/%s.json" % name), encoding="utf-8"))["elements"]
    lo_b = [min(e["from"][i] for e in blk) for i in range(3)]
    hi_b = [max(e["to"][i] for e in blk) for i in range(3)]
    lo_i = [min(e["from"][i] for e in itm) for i in range(3)]
    hi_i = [max(e["to"][i] for e in itm) for i in range(3)]
    sc = (hi_b[0] - lo_b[0]) / (hi_i[0] - lo_i[0])
    sz = (hi_b[2] - lo_b[2]) / (hi_i[2] - lo_i[2])
    assert abs(sc - sz) < 1e-3, (sc, sz)
    ty = (lo_b[1] - 8 - (lo_i[1] - 8) * sc) / 16
    tz = (lo_b[2] - 8 - (lo_i[2] - 8) * sc) / 16
    assert abs(lo_b[0] - (8 + (lo_i[0] - 8) * sc)) < 1e-2, "lech truc x"
    r = {"sc": round(sc, 6), "ty": round(ty, 6), "tz": round(tz, 6)}
    json.dump(r, open(os.path.join(HERE, "bb", name + "_dat.xf.json"), "w"))
    return r
