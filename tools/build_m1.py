#!/usr/bin/env python3
"""Muc 1: ghep cac mo hinh dung trong Blockbench (tools/bb/m1/*.json + *.png) vao mod.

Noi nau cao thanh (dong/mo nap, ban ha thap tren bep ke gach), gach ke bep, kieng 3 chan,
noi dat dat tren nap noi, nieu ca kho 9x6x9, blockstate. Chay lai nhieu lan van ra cung ket qua:
mo hinh mon an va noi dat goc duoc chep sang tools/bb/m1/goc o lan chay dau.
Chay: python3 tools/build_m1.py
"""
import copy
import glob
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "bb", "m1")
GOC = os.path.join(SRC, "goc")
A = os.path.join(ROOT, "src/main/resources/assets/vn4")
BLOCK = os.path.join(A, "models", "block")
STATES = os.path.join(A, "blockstates")
TEX = os.path.join(A, "textures", "block", "m")
FACINGS = ["north", "east", "south", "west"]
DROP_PX = [0.0, 5.3, 10.5, 8.0, 1.5]  # giong FoodDatBlock.DROP_PX


def rd(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def wr(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


def goc(rel):
    """Ban goc cua mot tep trong assets (chep lai o lan chay dau)."""
    dst = os.path.join(GOC, rel.replace("/", "__"))
    if not os.path.exists(dst):
        os.makedirs(GOC, exist_ok=True)
        shutil.copy(os.path.join(A, rel), dst)
    return rd(dst)


def r4(v):
    return round(float(v), 4)


def bb_elements(name, key, groups=None):
    """Khoi xuat tu Blockbench -> phan tu mo hinh Java."""
    d = rd(os.path.join(SRC, name + ".json"))
    k = 16.0 / d["tw"]
    out = []
    for c in d["cubes"]:
        if groups and c["g"] not in groups:
            continue
        e = {"name": c["n"], "from": [r4(v) for v in c["from"]], "to": [r4(v) for v in c["to"]]}
        rot = c.get("rot") or [0, 0, 0]
        for i, a in enumerate(rot):
            if a:
                e["rotation"] = {"angle": a, "axis": "xyz"[i], "origin": [r4(v) for v in c["origin"]]}
        e["faces"] = {f: {"uv": [r4(v * k) for v in uv], "texture": "#" + key} for f, uv in c["faces"].items()}
        out.append(e)
    return out


def move(els, dy=0.0, sxz=1.0, sy=1.0):
    """Doi cho / phong phan tu quanh tam (8, 0, 8)."""
    out = copy.deepcopy(els)
    for e in out:
        pts = [e["from"], e["to"]]
        if "rotation" in e:
            pts.append(e["rotation"]["origin"])
        for p in pts:
            p[0] = r4(8 + (p[0] - 8) * sxz)
            p[1] = r4(p[1] * sy + dy)
            p[2] = r4(8 + (p[2] - 8) * sxz)
    return out


def used(textures, els, particle):
    keys = {f["texture"][1:] for e in els for f in e["faces"].values()}
    t = {k: v for k, v in textures.items() if k in keys}
    t["particle"] = particle
    return t


def model(textures, els, particle, base=None):
    m = dict(base or {"parent": "minecraft:block/block"})
    m["textures"] = used(textures, els, particle)
    m["elements"] = els
    return m


# ---- noi nau cao thanh ----

POT_TEX = "vn4:block/m/noi_to"


def is_steam(e):
    w = e["to"][0] - e["from"][0]
    h = e["to"][1] - e["from"][1]
    return abs(w - 1.48) < 0.05 and (abs(e["from"][1] - 13.02) < 0.05 and abs(h - 1.91) < 0.05
                                     or abs(e["from"][1] - 13.66) < 0.05 and abs(h - 2.33) < 0.05)


def pots():
    shutil.copy(os.path.join(SRC, "noi_to.png"), os.path.join(TEX, "noi_to.png"))
    closed = bb_elements("noi_to", "pot", {"than", "dong"})
    opened = bb_elements("noi_to", "pot", {"than", "mo"})
    bubbles = bb_elements("noi_to", "pot", {"bot"})
    base = {"parent": "minecraft:block/block"}

    def both(name, textures, els, particle):
        wr(os.path.join(BLOCK, name + ".json"), model(textures, els, particle, base))
        wr(os.path.join(BLOCK, name + "_ha.json"), model(textures, move(els, dy=-8.0), particle, base))

    both("noi_nau", {"pot": POT_TEX}, closed, POT_TEX)
    dishes = sorted(os.path.basename(p)[len("noi_nau_soi_"):-5]
                    for p in glob.glob(os.path.join(BLOCK, "noi_nau_soi_*.json")) if not p.endswith("_ha.json"))
    for d in dishes:
        soi = goc("models/block/noi_nau_soi_%s.json" % d)
        food = [e for e in soi["elements"] if str(e.get("name", "")).startswith(("f_", "nuoc"))]
        tex = dict(soi["textures"], pot=POT_TEX)
        both("noi_nau_soi_" + d, tex, opened + bubbles + move(food, dy=0.2, sxz=1.03), POT_TEX)
        xong = goc("models/block/noi_nau_xong_%s.json" % d)
        food = [e for e in xong["elements"] if e["from"][1] >= 10.0 and not is_steam(e)]
        tex = dict(xong["textures"], pot=POT_TEX)
        both("noi_nau_xong_" + d, tex, opened + move(food, dy=0.2, sxz=1.03), POT_TEX)

    # mo hinh cam tren tay: giu nguyen "display" cu
    item = goc("models/item/noi_nau.json")
    item = {"parent": item["parent"], "textures": {"pot": POT_TEX.replace("block/m/", "block/m/"), "particle": POT_TEX},
            "elements": closed, "display": item["display"]}
    wr(os.path.join(A, "models", "item", "noi_nau.json"), item)

    # blockstate: huong x mon x chin x ha thap
    idle = "0|27"
    old = goc("blockstates/noi_nau.json")
    by_dish = {}
    for part in old["multipart"]:
        w = part["when"]
        if w["facing"] == "north" and w.get("dish") != idle:
            by_dish[(w["dish"], w["ready"])] = part["apply"]["model"]
    parts = []
    for low, suffix in (("false", ""), ("true", "_ha")):
        for i, f in enumerate(FACINGS):
            entries = [({"dish": idle}, "vn4:block/noi_nau")]
            entries += [({"dish": k[0], "ready": k[1]}, v) for k, v in by_dish.items()]
            for when, m in entries:
                ap = {"model": m + suffix}
                if i:
                    ap["y"] = 90 * i
                parts.append({"when": dict({"facing": f, "on_cui": low}, **when), "apply": ap})
    wr(os.path.join(STATES, "noi_nau.json"), {"multipart": parts})
    return dishes


def pot_icon():
    """Icon 2D trong tui do, ve tu chinh mo hinh noi moi."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import furn
    m = rd(os.path.join(BLOCK, "noi_nau.json"))
    furn.icon_of(m).save(os.path.join(A, "textures", "item", "icon", "noi_nau.png"))


# ---- bep cui ke gach ----

# ba cuc gach (huong bac = mat truoc de trong): trai, phai, sau. (x0, z0, x1, z1, doc theo truc x)
PILES = [(0.35, 4.8, 3.55, 11.2, False), (12.45, 4.8, 15.65, 11.2, False), (4.8, 12.45, 11.2, 15.65, True)]
COURSES = [(0.0, 2.5, 0.0), (2.8, 5.2, 0.35), (5.5, 8.0, -0.25)]  # (y0, y1, lech doc theo vien gach)


def brick_piles():
    """Moi cuc 3 vien gach chong len nhau, lay cac vien da to trong Blockbench (chi doi cho)."""
    src = {e["name"]: e for e in bb_elements("gach_ke", "g")}
    looks = ["w_1a", "w_1b", "w_1c", "e_1a", "e_1b", "e_1c", "w_3a", "w_3b", "w_3c"]
    out = []
    for p, (x0, z0, x1, z1, along_x) in enumerate(PILES):
        for c, (y0, y1, slide) in enumerate(COURSES):
            f = copy.deepcopy(src[looks[(p * 3 + c * 2) % len(looks)]]["faces"])
            if along_x:
                f = {"north": f["east"], "south": f["west"], "east": f["north"], "west": f["south"],
                     "up": dict(f["up"], rotation=90), "down": dict(f["down"], rotation=90)}
                fr, to = [x0 + slide, y0, z0], [x1 + slide, y1, z1]
            else:
                fr, to = [x0, y0, z0 + slide], [x1, y1, z1 + slide]
            out.append({"name": "gach_%d_%d" % (p, c), "from": [r4(v) for v in fr], "to": [r4(v) for v in to], "faces": f})
        out.append({"name": "vua_%d" % p, "from": [r4(x0 + 0.4), 0, r4(z0 + 0.4)], "to": [r4(x1 - 0.4), 7.8, r4(z1 - 0.4)],
                    "faces": copy.deepcopy(src["w_vua"]["faces"])})
    return out


def stacked_wood(els):
    """Cui cua bep da ke gach: hai thanh doc nam duoi dat (lot giua hai cuc gach), mot thanh gac len giua.

    Thu tu phan tu cua mo hinh cui: 0..8 ba thanh ngang, 9..14 hai thanh doc, 15..16 que, sau do than/tro/lua.
    """
    out = move(els[9:15], dy=-3.2)
    top = move(els[9:12], dy=-0.2)
    for e in top:
        for p in [e["from"], e["to"]] + ([e["rotation"]["origin"]] if "rotation" in e else []):
            p[0] = r4(p[0] + 2.5)
        e["name"] = "ke_" + e["name"]
    out += top + move(els[15:17], dy=-0.2)
    for e in els[17:]:
        if e["name"].startswith("fire"):
            out += move([e], dy=-1.5)
        else:
            mid = (e["from"][0] + e["to"][0]) / 2
            out += move([e], dy=-0.2 if 6.1 < mid < 10.1 else -3.2)
    return out


def bricks():
    shutil.copy(os.path.join(SRC, "gach_ke.png"), os.path.join(TEX, "gach_ke.png"))
    els = brick_piles()
    wr(os.path.join(BLOCK, "cui_gach.json"),
       model({"g": "vn4:block/m/gach_ke"}, els, "vn4:block/m/gach_ke", {"parent": "minecraft:block/block"}))
    for n in ("cui", "cui_chay", "cui_chay2", "cui_tan"):
        m = goc("models/block/%s.json" % n)
        m["elements"] = stacked_wood(m["elements"])
        wr(os.path.join(BLOCK, "cui_ke" + n[3:] + ".json"), m)
    old = goc("blockstates/cui.json")
    parts = []
    for key, apply in old["variants"].items():
        when = dict(kv.split("=") for kv in key.split(","))
        parts.append({"when": dict(when, bricks="false"), "apply": apply})
        lifted = json.loads(json.dumps(apply).replace("vn4:block/cui", "vn4:block/cui_ke"))
        parts.append({"when": dict(when, bricks="true"), "apply": lifted})
    for i, f in enumerate(FACINGS):
        ap = {"model": "vn4:block/cui_gach"}
        if i:
            ap["y"] = 90 * i
        parts.append({"when": {"facing": f, "bricks": "true"}, "apply": ap})
    wr(os.path.join(STATES, "cui.json"), {"multipart": parts})


# ---- noi dat: kieng 3 chan, dat tren nap noi nau ----

def clay_pots():
    shutil.copy(os.path.join(SRC, "kieng_3chan.png"), os.path.join(TEX, "kieng.png"))
    ring = bb_elements("kieng_3chan", "k")
    for n in ("noi_dat_fire", "noi_dat_soi_fire", "noi_dat_xong_fire", "noi_lau_fire"):
        m = goc("models/block/%s.json" % n)
        m["elements"] = [e for e in m["elements"] if not str(e.get("name", "")).startswith("kieng")] + copy.deepcopy(ring)
        m["textures"]["k"] = "vn4:block/m/kieng"
        wr(os.path.join(BLOCK, n + ".json"), m)
    # nap noi nau cao 15.2 px; ha thap thi 7.2
    for n in ("noi_dat", "noi_dat_soi", "noi_dat_xong", "noi_lau"):
        m = rd(os.path.join(BLOCK, n + ".json"))
        for suffix, dy in (("_p1", -0.8), ("_p2", -8.8)):
            wr(os.path.join(BLOCK, n + suffix + ".json"), dict(m, elements=move(m["elements"], dy=dy)))
    for n in ("noi_dat", "noi_lau"):
        old = goc("blockstates/%s.json" % n)
        parts = []
        for part in old["multipart"]:
            w = part["when"]
            if w["on_firewood"] == "true":
                parts.append(part)
                continue
            for perch, suffix in (("0", ""), ("1", "_p1"), ("2", "_p2")):
                ap = dict(part["apply"])
                ap["model"] += suffix
                parts.append({"when": dict(w, perch=perch), "apply": ap})
        wr(os.path.join(STATES, n + ".json"), {"multipart": parts})


# ---- nieu ca kho 9x6x9 ----

def claypot_fish():
    for b in range(5):
        n = "ca_kho_dat" + ("_b%d" % b if b else "")
        m = goc("models/block/%s.json" % n)
        m["elements"] = move(m["elements"], sxz=9.0 / 8.2, sy=6.0 / 4.9)
        wr(os.path.join(BLOCK, n + ".json"), m)
        for d in range(1, len(DROP_PX)):
            low = dict(m, elements=move(m["elements"], dy=-DROP_PX[d]))
            wr(os.path.join(BLOCK, "ca_kho_dat_d%d%s.json" % (d, "_b%d" % b if b else "")), low)


if __name__ == "__main__":
    d = pots()
    pot_icon()
    bricks()
    clay_pots()
    claypot_fish()
    print("mon:", len(d))
