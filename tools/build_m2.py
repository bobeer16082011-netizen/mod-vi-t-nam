#!/usr/bin/env python3
"""Muc 2: ghep vong, long den (dung trong Blockbench, tools/bb/m2) va tach duoi cau doi / chu vao mod.

Moi khoi dung dua co trang thai dong=false (ca mo hinh nam trong khoi) hoac dong=true (khoi chi giu phan
dung yen, phan dung dua do may nguoi choi ve tu chinh cac tep mo hinh o day). Chay lai nhieu lan van ra
cung ket qua. Chay: python3 tools/build_m2.py
"""
import copy
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
SRC = os.path.join(ROOT, "tools", "bb", "m2")
A = os.path.join(ROOT, "src/main/resources/assets/vn4")
BLOCK = os.path.join(A, "models", "block")
ITEM = os.path.join(A, "models", "item")
STATES = os.path.join(A, "blockstates")
TEX = os.path.join(A, "textures", "block", "m")
ICON = os.path.join(A, "textures", "item", "icon")
FACINGS = ["north", "east", "south", "west"]
HAMMOCKS = ["vong", "vong_xanh", "vong_hoa", "vong_la", "vong_luoi"]
# duoi giay: (chieu cao ban le tinh bang px, ten cac phan tu nam duoi ban le se bay theo)
SCROLLS = {
    "cau_doi": (10.0, {"go3", "go6"}),
    "chu_phuc": (11.0, {"xa4", "vang5", "vang7"}),
    "chu_loc": (11.0, {"xa4", "vang5", "vang7"}),
    "chu_tho": (11.0, {"xa4", "vang5", "vang7"}),
}
# phong to / thu nho khi cam tren tay so voi mo hinh cu
ITEM_DISPLAY = {
    "gui": {"rotation": [30, 225, 0], "translation": [0, -0.5, 0], "scale": [0.32, 0.32, 0.32]},
    "fixed": {"rotation": [0, 0, 0], "scale": [0.33, 0.33, 0.33]},
    "ground": {"translation": [0, 2, 0], "scale": [0.16, 0.16, 0.16]},
    "firstperson_righthand": {"rotation": [0, 45, 0], "translation": [0, 1, 0], "scale": [0.3, 0.3, 0.3]},
    "firstperson_lefthand": {"rotation": [0, 225, 0], "translation": [0, 1, 0], "scale": [0.3, 0.3, 0.3]},
    "thirdperson_righthand": {"translation": [0, 3, 1], "scale": [0.26, 0.26, 0.26]},
    "thirdperson_lefthand": {"translation": [0, 3, 1], "scale": [0.26, 0.26, 0.26]},
}


def rd(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def wr(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


def r4(v):
    return round(float(v), 4)


def bb(name):
    """Phan tu cua tep xuat tu Blockbench (bo goc xoay 0, lam tron)."""
    out = []
    for e in rd(os.path.join(SRC, name + ".json"))["elements"]:
        o = {"name": e["name"], "from": [r4(v) for v in e["from"]], "to": [r4(v) for v in e["to"]]}
        rot = e.get("rotation")
        if rot and rot.get("angle"):
            o["rotation"] = {"angle": rot["angle"], "axis": rot["axis"], "origin": [r4(v) for v in rot["origin"]]}
        faces = {}
        for k, f in e["faces"].items():
            n = {"uv": [r4(v) for v in f["uv"]], "texture": "#0"}
            if f.get("rotation"):
                n["rotation"] = f["rotation"]
            faces[k] = n
        o["faces"] = faces
        out.append(o)
    return out


def pick(els, prefix):
    out = [e for e in els if e["name"].startswith(prefix)]
    assert out, prefix
    return out


def block_model(tex, els, extra=None):
    m = {"parent": "minecraft:block/block", "textures": {"0": tex, "particle": tex}, "elements": els}
    if extra:
        m.update(extra)
    return m


def turned(model, facing, when):
    apply = {"model": "vn4:block/" + model}
    if facing != "north":
        apply["y"] = FACINGS.index(facing) * 90
    return {"when": dict(when, facing=facing), "apply": apply}


def icon(model_json, name):
    import furn
    furn.icon_of(model_json).save(os.path.join(ICON, name + ".png"))


def hammocks():
    els = bb("vong")
    cloth = pick(els, "vai_")
    left = pick(els, "tre_l_")
    right = pick(els, "tre_p_")
    assert len(cloth) + len(left) + len(right) == len(els)
    for n in HAMMOCKS:
        shutil.copy(os.path.join(SRC, n + ".png"), os.path.join(TEX, "m2_" + n + ".png"))
        tex = "vn4:block/m/m2_" + n
        wr(os.path.join(BLOCK, n + ".json"), block_model(tex, cloth))
        wr(os.path.join(BLOCK, n + "_pl.json"), block_model(tex, left))
        wr(os.path.join(BLOCK, n + "_pr.json"), block_model(tex, right))
        full = block_model(tex, els, {"display": ITEM_DISPLAY, "gui_light": "side"})
        wr(os.path.join(ITEM, n + ".json"), full)
        icon(full, n)
        parts = []
        for f in FACINGS:
            parts.append(turned(n, f, {"dong": "false"}))
            parts.append(turned(n + "_pl", f, {"post_l": "true"}))
            parts.append(turned(n + "_pr", f, {"post_r": "true"}))
        wr(os.path.join(STATES, n + ".json"), {"multipart": parts})


def lantern():
    els = bb("long_den")
    body = pick(els, "than_")
    mounts = {"floor": pick(els, "gia_floor_"), "wall": pick(els, "gia_wall_"), "ceiling": pick(els, "gia_ceil_")}
    shutil.copy(os.path.join(SRC, "long_den.png"), os.path.join(TEX, "m2_long_den.png"))
    tex = "vn4:block/m/m2_long_den"
    glow = copy.deepcopy(body)
    for e in glow:
        if e["name"].startswith(("than_e", "than_d", "than_c", "than_b", "than_a")):
            e["light_emission"] = 12
    wr(os.path.join(BLOCK, "long_den_than.json"), block_model(tex, glow))
    for m, mount_els in mounts.items():
        wr(os.path.join(BLOCK, "long_den_gia_%s.json" % m), block_model(tex, mount_els))
    for old, m in (("long_den", "floor"), ("long_den_wall", "wall"), ("long_den_ceiling", "ceiling")):
        wr(os.path.join(BLOCK, old + ".json"), block_model(tex, glow + mounts[m]))
    wr(os.path.join(ITEM, "long_den.json"), block_model(tex, glow))
    icon(block_model(tex, body), "long_den")
    parts = []
    for f in FACINGS:
        parts.append(turned("long_den_than", f, {"dong": "false"}))
        for m in mounts:
            parts.append(turned("long_den_gia_" + m, f, {"mount": m}))
    wr(os.path.join(STATES, "long_den.json"), {"multipart": parts})


def cut(e, hinge):
    """Chia mot phan tu dung (khong xoay) tai do cao hinge -> (tren, duoi), anh chia theo ti le."""
    y0, y1 = e["from"][1], e["to"][1]
    assert y0 < hinge < y1 and "rotation" not in e
    k = (y1 - hinge) / (y1 - y0)
    top, low = copy.deepcopy(e), copy.deepcopy(e)
    top["name"], low["name"] = e["name"] + "_tren", e["name"] + "_duoi"
    top["from"][1] = hinge
    low["to"][1] = hinge
    for side in ("north", "south", "east", "west"):
        if side not in e["faces"]:
            continue
        u0, v0, u1, v1 = e["faces"][side]["uv"]
        vm = r4(v0 + (v1 - v0) * k)
        top["faces"][side]["uv"] = [u0, v0, u1, vm]
        low["faces"][side]["uv"] = [u0, vm, u1, v1]
    top["faces"].pop("down", None)
    low["faces"].pop("up", None)
    edge = e["faces"].get("east") or e["faces"]["north"]
    cap = {"uv": [edge["uv"][0], edge["uv"][1], edge["uv"][2], r4(edge["uv"][1] + 0.25)], "texture": edge["texture"]}
    top["faces"]["down"] = dict(cap)
    low["faces"]["up"] = dict(cap)
    return top, low


def scrolls():
    for n, (hinge, trims) in SCROLLS.items():
        full = rd(os.path.join(BLOCK, n + ".json"))
        still, tail = [], []
        for e in full["elements"]:
            if e["name"] in trims:
                tail.append(e)
            elif e["name"].startswith("do"):
                top, low = cut(e, hinge)
                still.append(top)
                tail.append(low)
            else:
                still.append(e)
        assert len(tail) > len(trims), n
        for suffix, els in (("_tinh", still), ("_duoi", tail)):
            keys = {f["texture"][1:] for e in els for f in e["faces"].values()}
            textures = {k: v for k, v in full["textures"].items() if k in keys}
            textures["particle"] = full["textures"]["particle"]
            wr(os.path.join(BLOCK, n + suffix + ".json"),
               {"parent": full["parent"], "textures": textures, "elements": els})
        parts = []
        for f in FACINGS:
            parts.append(turned(n, f, {"dong": "false"}))
            parts.append(turned(n + "_tinh", f, {"dong": "true"}))
        wr(os.path.join(STATES, n + ".json"), {"multipart": parts})


if __name__ == "__main__":
    hammocks()
    lantern()
    scrolls()
    print("xong")
