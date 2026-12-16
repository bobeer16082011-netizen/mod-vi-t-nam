"""Dot 5-6: cau hinh 20+11 noi (noi_nau, noi_nau_soi_*, noi_dat*, noi_lau) cho d4defs/d4gen.
   register(ten) dien d4cfg.MAP / d4cfg.PAL / d4cfg.ANIM cho mo hinh do.
   Vo noi gang xam dong nhat, bep than do ruc (nhap nhay 8 khung), bot soi trang (mau 'sui'), ngon lua (mau 'lua'),
   mon an: mau lay tu bang mau Dot 2-3 (tools/bbpal2.json) theo mau gan nhat trong tools/dish_map.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d4cfg  # noqa: E402
import dishdump  # noqa: E402

BB2 = json.load(open(os.path.join(HERE, "bbpal2.json"), encoding="utf-8"))
DM = json.load(open(os.path.join(HERE, "dish_map.json"), encoding="utf-8"))

THAN = d4cfg.ANIM["cui_chay"]["frames"]
FRAMES = [{"than": list(f["than"])} for f in THAN]
FRAMES_NONE = [{} for _ in THAN]

BASE = {
    "chan": ["2e2e36", "42424c", "585864", "747482", "min"],
    "gang": ["363640", "4c4c58", "646472", "828294", "min"],
    "gangsang": ["50505c", "6c6c7a", "8a8a9a", "acacbe", "min"],
    "inox": ["8c929e", "aab0bc", "c8ced8", "e8eef6", "gloss"],
    "cantay": ["3a2412", "563620", "744c2c", "926640", "grain"],
    "cui": ["4a2c14", "66401e", "88592c", "aa783e", "grain"],
    "than": FRAMES[0]["than"],
    "thanden": ["22181a", "32262a", "463840", "5e4e58", "dom"],
    "lua": ["c8320f", "f26a1a", "ffa022", "ffe45a", "lua"],
    "bong": ["c4d2e2", "dce8f4", "f2f8ff", "ffffff", "sui"],
    "nuoc": ["2a50b0", "3a6ad8", "5a8cf0", "98bcff", "sui"],
    "nuocthuoc": ["5a3a14", "7a5220", "9a6c2c", "bc8a40", "sui"],
    "lau": ["c8300c", "e8501c", "ff7430", "ffa464", "sui"],
    "dat": ["b4501e", "d4682a", "ec8238", "ffa458", "dom"],
    "datsam": ["8a3a18", "a84c20", "c46230", "de7e44", "dom"],
    "dattoi": ["4a2a1a", "5e3824", "74482e", "8c5c3c", "min"],
    "dong": ["a85a20", "d07a32", "ee9c4c", "ffc078", "gloss"],
    "dongsam": ["8c4818", "b06428", "d4843c", "f0a458", "gloss"],
    "namtrang": ["d8d0b4", "ece4c8", "fff8dc", "ffffff", "dom"],
    "namnau": ["8a5420", "a86a2c", "c88440", "e4a860", "dom"],
    "dauphu": ["d8c8a8", "ecdcc0", "fff0d8", "ffffff", "min"],
}
# ghi de tay mau gan nhat chon chua dung (mau cu -> khoa bbpal2)
OV = {
    "banh_day": {"e2daba": "banhday", "fff8da": "banhday"},
    "banh_trung_thu": {"ffe891": "banhnuong", "e8cf94": "banhnuong"},
    "banh_xeo": {"eea603": "vanxeo", "e4a90f": "vanxeo"},
    "bun_bo_hue": {"eae4d2": "bunsoi", "fcf9ef": "bunsoi"},
    "bun_cha": {"8f612d": "nuocmam2", "c9792f": "nuocmam2", "d36467": "chacay", "f48488": "chacay"},
    "cao_lau": {"c9792f": "topmo", "ce8a3a": "topmo", "97783e": "minghe", "facf6c": "minghe", "eac966": "minghe"},
    "com_tam": {"ffffff": "comtam", "e5e2da": "comtam", "f68f87": "suon"},
    "pho": {"8f612d": "nuocpho", "e76d71": "thitbo", "eae4d2": "banhpho"},
    "ruou_nep": {"e5ddc5": "kem", "fff6d2": "kem", "eae4d2": "comtrang"},
    "xoi": {"eaeaea": "comtrang"},
}
SHELL = (["chan"] * 3 + ["gang"] * 2 + ["thanden|than", "thanden|than", "than|than|thanden"] + ["gang"] * 8
         + ["gangsang"] * 4 + ["gang"] * 2 + ["gangsang"] * 2)
SHELL_OFF = SHELL[:5] + ["thanden"] * 3 + SHELL[8:]
assert len(SHELL) == 24


def _rgb(h):
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _near(h, cand):
    a = _rgb(h)
    return min(cand, key=lambda c: sum((x - y) ** 2 for x, y in zip(a, _rgb(c))))


def _cols(e, ims):
    out = {}
    for d, f in e["faces"].items():
        k = f["texture"][1:]
        out[d] = dishdump.swatch(ims[k], f["uv"], ims[k].size[0])
    return out


def _food_pal(pal, keys):
    for k in keys:
        pal["f_" + k] = BB2[k]


def _finish(name, pal, cmap, el, anim):
    d4cfg.PAL[name] = pal
    d4cfg.MAP[name] = {"map": cmap, "el": el}
    if anim:
        d4cfg.ANIM[name] = {"frametime": 2, "frames": anim}
    elif name in d4cfg.ANIM:
        del d4cfg.ANIM[name]


def soi(name):
    dish = name[len("noi_nau_soi_"):]
    m, ims = dishdump.load(name)
    els = m["elements"]
    N = len(els)
    fl = [i for i, e in enumerate(els) if any(f["texture"] == "#f" for f in e["faces"].values())]
    nf = N - len(fl)
    assert fl == list(range(nf, N)) and len(fl) == 2, (name, fl)
    steam = list(range(nf - 4, nf))
    handle, ladle = nf - 5, nf - 6
    for i in steam:
        assert abs(els[i]["to"][0] - els[i]["from"][0] - 2.56) < 0.05, (name, i)
    assert els[ladle].get("rotation") and abs(els[handle]["to"][0] - els[handle]["from"][0] - 1.92) < 0.05, name
    el = {str(i): SHELL[i] for i in range(24)}
    for i in steam:
        el[str(i)] = "bong"
    el[str(handle)] = "cantay"
    el[str(ladle)] = "inox"
    cand = {h: k for h, k in DM[dish]["map"].items() if k in BB2}
    cmap, used, rep = {"alpha": "lua"}, set(), []
    for i in range(24, nf - 6):
        cols = _cols(els[i], ims)
        if set(cols.values()) == {"ffffeb"}:
            el[str(i)] = "bong"
            continue
        for h in set(cols.values()):
            if h in cmap:
                continue
            if h in OV.get(dish, {}):
                cmap[h] = "f_" + OV[dish][h]
                used.add(OV[dish][h])
            elif 24 <= i <= 27 and _rgb(h)[2] - _rgb(h)[0] >= 40:
                cmap[h] = "nuoc"
            else:
                k = _near(h, cand)
                cmap[h] = "f_" + cand[k]
                used.add(cand[k])
            rep.append((i, h, cmap[h]))
    for i in list(range(0, 24)) + steam + [handle, ladle] + [k for k in range(24, nf - 6) if str(k) in el]:
        for h in set(_cols(els[i], ims).values()):
            cmap.setdefault(h, "plain")
    pal = {k: BASE[k] for k in ("chan", "gang", "gangsang", "inox", "cantay", "than", "thanden", "lua", "bong", "nuoc")}
    _food_pal(pal, used)
    _finish(name, pal, cmap, el, FRAMES)
    return rep


def explicit(name):
    if name == "noi_nau":
        el = {str(i): SHELL_OFF[i] for i in range(24)}
        for i in range(24, 32):
            el[str(i)] = "inox"
        el["32"] = "cantay"
        pal = {k: BASE[k] for k in ("chan", "gang", "gangsang", "inox", "cantay", "thanden")}
        m, ims = dishdump.load(name)
        cmap = {h: "plain" for e in m["elements"] for h in _cols(e, ims).values()}
        _finish(name, pal, cmap, el, None)
        return
    if name == "noi_dat":
        cmap = {"a04d29": "dat", "74301c": "datsam", "672c20": "datsam", "3d2a20": "dattoi"}
        pal = {k: BASE[k] for k in ("dat", "datsam", "dattoi")}
        _finish(name, pal, cmap, {}, None)
        return
    if name == "noi_dat_soi":
        cmap = {"382a26": "datsam", "542512": "datsam", "d96d30": "dat", "6a3018": "datsam", "3a190c": "nuoc", "944c1d": "nuoc",
                "5c2c17": "cantay", "9f552b": "cantay", "8b4a1d": "cantay", "dadedf": "bong", "alpha": "lua"}
        el = {"3": "cui", "4": "cui", "5": "cui", "6": "cui"}
        pal = {k: BASE[k] for k in ("dat", "datsam", "nuoc", "cantay", "bong", "cui")}
        _finish(name, pal, cmap, el, FRAMES_NONE)
        return
    if name == "noi_dat_xong":
        cmap = {"382a26": "datsam", "5b2914": "datsam", "c3622b": "dat", "77361b": "datsam", "5f2a08": "nuocthuoc", "5c270c": "nuocthuoc",
                "f8a662": "f_cam", "c36a2e": "f_carot", "327b32": "f_la", "f13723": "f_ot", "67311a": "cantay", "eef2f4": "bong"}
        el = {"3": "cui", "4": "cui", "5": "cui", "6": "cui"}
        pal = {k: BASE[k] for k in ("dat", "datsam", "nuocthuoc", "cantay", "bong", "cui")}
        _food_pal(pal, ("cam", "carot", "la", "ot"))
        _finish(name, pal, cmap, el, FRAMES_NONE)
        return
    if name == "noi_lau":
        cmap = {"813316": "dong", "6b2c19": "dongsam", "d9270a": "lau", "e44515": "lau", "fffcdc": "namtrang", "b97633": "namnau",
                "e5d5bc": "dauphu", "ff958e": "f_thitbo", "2d702d": "f_rau", "fd8310": "f_carot"}
        el = {"0": "than", "1": "than", "2": "than", "3": "than"}
        pal = {k: BASE[k] for k in ("dong", "dongsam", "lau", "namtrang", "namnau", "dauphu", "than")}
        _food_pal(pal, ("thitbo", "rau", "carot"))
        _finish(name, pal, cmap, el, FRAMES)
        return
    raise KeyError(name)


# tach z-fight chua tu sua duoc (khoi xoay quanh Z): ten khoi -> (from, to)
FIXES = {"noi_nau_soi_banh_day": {"f_banhday34": ([8.32, 17.12, 10.27], [16.0, 18.4, 13.4304])},
         "noi_nau_soi_thit_dong": {"f_thitdong33": ([9.6, 17.12, 10.27], [11.2, 18.08, 11.84])}}


# noi dat nam tren cui: bo chan cot + ngon lua, ha ca mo hinh xuong cho cui cham dat
EDIT = {
    "noi_dat_soi": {"drop": ["datsam0", "datsam1", "datsam2", "lua30", "lua31"], "dy": -3.2},
    "noi_dat_xong": {"drop": ["datsam0", "datsam1", "datsam2"], "dy": -3.2, "keep": ["cantay32"]},
}


def edit(name, defs):
    ed = EDIT.get(name)
    if not ed:
        return defs
    out = []
    for d in defs:
        if d[0] in ed["drop"]:
            continue
        d = json.loads(json.dumps(d))
        if d[0] in ed.get("keep", []):
            out.append(d)
            continue
        d[1][1] = round(d[1][1] + ed["dy"], 4)
        d[2][1] = round(d[2][1] + ed["dy"], 4)
        if d[4]:
            d[4][3] = round(d[4][3] + ed["dy"], 4)
        if d[1][1] <= 0.001:
            sk = d[5] if len(d) > 5 else ""
            if "d" not in sk:
                sk += "d"
            d[:] = d[:5] + [sk]
        out.append(d)
    assert len(out) == len(defs) - len(ed["drop"]), name
    return out


def register(name):
    if name in FIXES:
        d4cfg.FIX[name] = FIXES[name]
    if name.startswith("noi_nau_soi_"):
        return soi(name)
    return explicit(name)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        r = register(n)
        print("==", n)
        for i, h, k in (r or []):
            print("  el%-3d %s -> %s" % (i, h, k))
