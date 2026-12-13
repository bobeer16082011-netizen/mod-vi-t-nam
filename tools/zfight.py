#!/usr/bin/env python3
"""Kiem tra va tu sua Z-fighting cho mo hinh Blockbench (tools/bb/<ten>.defs.json).
   Hai mat CUNG HUONG, CUNG MAT PHANG (lech < MIN), chong len nhau -> nhap nhay.
   Cach sua (nhu 'inflate -0.02'): lui mat cua khoi LON hon vao trong de cach mat khoi nho hon dung SEP.
   python3 tools/zfight.py ten [--fix]"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbimport  # noqa: E402

MIN = 0.0199   # khoang cach toi thieu giua hai mat phang cung huong (don vi model)
SEP = 0.02
EPS_AREA = 0.01


def corners(c, d):
    f, t = c["f"], c["t"]
    if d == "north":
        q = [(f[0], f[1], f[2]), (t[0], f[1], f[2]), (t[0], t[1], f[2]), (f[0], t[1], f[2])]
    elif d == "south":
        q = [(f[0], f[1], t[2]), (t[0], f[1], t[2]), (t[0], t[1], t[2]), (f[0], t[1], t[2])]
    elif d == "west":
        q = [(f[0], f[1], f[2]), (f[0], f[1], t[2]), (f[0], t[1], t[2]), (f[0], t[1], f[2])]
    elif d == "east":
        q = [(t[0], f[1], f[2]), (t[0], f[1], t[2]), (t[0], t[1], t[2]), (t[0], t[1], f[2])]
    elif d == "down":
        q = [(f[0], f[1], f[2]), (t[0], f[1], f[2]), (t[0], f[1], t[2]), (f[0], f[1], t[2])]
    else:
        q = [(f[0], t[1], f[2]), (t[0], t[1], f[2]), (t[0], t[1], t[2]), (f[0], t[1], t[2])]
    return q


NORM = {"north": (0, 0, -1), "south": (0, 0, 1), "west": (-1, 0, 0), "east": (1, 0, 0), "down": (0, -1, 0), "up": (0, 1, 0)}


def rot(p, r):
    ax, ang = r[0], math.radians(r[1])
    o = r[2:5]
    v = [p[i] - o[i] for i in range(3)]
    a, b = [(1, 2), (2, 0), (0, 1)][ax]
    ca, sa = math.cos(ang), math.sin(ang)
    va, vb = v[a], v[b]
    v[a] = va * ca - vb * sa
    v[b] = va * sa + vb * ca
    return tuple(v[i] + o[i] for i in range(3))


def rotn(n, r):
    return rot(tuple(n), [r[0], r[1], 0, 0, 0])


def face3d(c, d):
    q = corners(c, d)
    n = NORM[d]
    if c["r"]:
        q = [rot(p, c["r"]) for p in q]
        n = rotn(n, c["r"])
    return q, n


def basis(n):
    h = (1, 0, 0) if abs(n[0]) < 0.9 else (0, 1, 0)
    e1 = [n[1] * h[2] - n[2] * h[1], n[2] * h[0] - n[0] * h[2], n[0] * h[1] - n[1] * h[0]]
    l = math.sqrt(sum(v * v for v in e1))
    e1 = [v / l for v in e1]
    e2 = [n[1] * e1[2] - n[2] * e1[1], n[2] * e1[0] - n[0] * e1[2], n[0] * e1[1] - n[1] * e1[0]]
    return e1, e2


def clip(subject, clipper):
    def inside(p, a, b):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= -1e-12

    def inter(p1, p2, a, b):
        x1, y1, x2, y2 = p1[0], p1[1], p2[0], p2[1]
        x3, y3, x4, y4 = a[0], a[1], b[0], b[1]
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(den) < 1e-14:
            return p2
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

    out = subject
    for i in range(len(clipper)):
        a, b = clipper[i], clipper[(i + 1) % len(clipper)]
        inp, out = out, []
        if not inp:
            break
        s = inp[-1]
        for e in inp:
            if inside(e, a, b):
                if not inside(s, a, b):
                    out.append(inter(s, e, a, b))
                out.append(e)
            elif inside(s, a, b):
                out.append(inter(s, e, a, b))
            s = e
    return out


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def ccw(p):
    s = sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))
    return p if s >= 0 else p[::-1]


def conflicts(defs):
    S, els, items, cs = bbimport.layout(defs, 32)
    fl = []
    for it in items:
        c = cs[it["c"]]
        q, n = face3d(c, it["d"])
        e1, e2 = basis(n)
        p2 = ccw([(sum(p[i] * e1[i] for i in range(3)), sum(p[i] * e2[i] for i in range(3))) for p in q])
        off = sum(q[0][i] * n[i] for i in range(3))
        fl.append({"c": it["c"], "d": it["d"], "n": n, "off": off, "q": q, "e": (e1, e2), "ar": area(p2), "name": c["n"], "rot": bool(c["r"])})
    out = []
    for i in range(len(fl)):
        for j in range(i + 1, len(fl)):
            a, b = fl[i], fl[j]
            if a["c"] == b["c"]:
                continue
            if sum(a["n"][k] * b["n"][k] for k in range(3)) < 0.999:
                continue
            if abs(a["off"] - b["off"]) >= MIN:
                continue
            e1, e2 = a["e"]
            pa = ccw([(sum(p[k] * e1[k] for k in range(3)), sum(p[k] * e2[k] for k in range(3))) for p in a["q"]])
            pb = ccw([(sum(p[k] * e1[k] for k in range(3)), sum(p[k] * e2[k] for k in range(3))) for p in b["q"]])
            ov = clip(pa, pb)
            if len(ov) >= 3 and area(ov) > EPS_AREA:
                out.append((a, b, area(ov)))
    return out, cs


AXN = {"north": 2, "south": 2, "west": 0, "east": 0, "down": 1, "up": 1}


def fix(defs, maxit=12):
    """Lui mat cua khoi lon hon vao trong de hai mat cach nhau >= SEP. Chi sua khoi khong xoay hoac xoay quanh Y voi mat len/xuong."""
    defs = [list(d) for d in defs]
    left = []
    for _ in range(maxit):
        cf, cs = conflicts(defs)
        if not cf:
            return defs, []
        left = []
        moved = set()
        for a, b, ov in cf:
            big, small = (a, b) if a["ar"] > b["ar"] + 1e-9 else ((b, a) if b["ar"] > a["ar"] + 1e-9 else (a, b) if a["c"] > b["c"] else (b, a))
            d = big["d"]
            ax = AXN[d]
            r = defs[big["c"]][4] if len(defs[big["c"]]) > 4 else 0
            if r and not (r[0] == 1 and d in ("up", "down")):
                left.append((big["name"], d, small["name"]))
                continue
            key = (big["c"], d)
            if key in moved:
                continue
            moved.add(key)
            sgn = 1 if d in ("up", "south", "east") else -1
            # vi tri mat phang can dat: cach mat nho SEP ve phia trong cua khoi lon
            target = small["off"] - sgn * SEP
            cur = big["off"]
            delta = target - cur
            idx = 2 if sgn > 0 else 1  # 2 = 'to', 1 = 'from'
            v = list(defs[big["c"]][idx])
            v[ax] = round(v[ax] + delta, 4)
            defs[big["c"]][idx] = v
        if left and not moved:
            break
    return defs, left


if __name__ == "__main__":
    name = sys.argv[1]
    p = os.path.join(HERE, "bb", name + ".defs.json")
    defs = json.load(open(p, encoding="utf-8"))
    cf, cs = conflicts(defs)
    print(name, "cap mat z-fight:", len(cf))
    for a, b, ov in cf[:40]:
        print("   %-22s %-5s | %-22s %-5s  dien tich %.2f  lech %.4f" % (a["name"], a["d"], b["name"], b["d"], ov, abs(a["off"] - b["off"])))
    if "--fix" in sys.argv:
        nd, left = fix(defs)
        json.dump(nd, open(p, "w"), separators=(",", ":"))
        cf2, _ = conflicts(nd)
        print("  sau sua:", len(cf2), "cap con lai;", "khong sua duoc tu dong:", left[:10])
