#!/usr/bin/env python3
"""Sinh bo do noi that va do trang tri moi cho vn4 (khoi Java that). Chay tu goc repo:  python3 tools/furn.py
Dau ra: texture vat lieu, mo hinh khoi, blockstate, item (3D + icon 2D), loot, cong thuc, lang, tag, advancement,
cap nhat Decor.java. Do cu duoc ve lai (REDO) chi thay mo hinh/icon, giu blockstate.
Tu thiet ke: khong chua texture hay mo hinh cua mod nao khac.
"""
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbgen  # noqa: E402
import furn_hand  # noqa: E402
import furn_pieces as P  # noqa: E402
import furn_tex  # noqa: E402
import jrender  # noqa: E402

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "src/main/resources")
NS = "vn4"
JAVA = os.path.join(ROOT, "src/main/java/vn/vietnam4/Decor.java")


def num(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def jw(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def used_textures(boxes):
    s = set()
    for b in boxes:
        s.add(b[6])
        s.add(b[7] if len(b) > 7 and b[7] else b[6])
    return s


def block_model(boxes):
    texs = sorted(used_textures(boxes))
    textures = {t: f"{NS}:block/m/{t}" for t in texs}
    textures["particle"] = f"{NS}:block/m/{boxes[0][6]}"
    els = []
    for b in boxes:
        x0, y0, z0, x1, y1, z1 = b[:6]
        side = "#" + b[6]
        top = "#" + (b[7] if len(b) > 7 and b[7] else b[6])
        faces = {"north": {"texture": side}, "east": {"texture": side}, "south": {"texture": side},
                 "west": {"texture": side}, "up": {"texture": top}, "down": {"texture": top}}
        els.append({"from": [num(x0), num(y0), num(z0)], "to": [num(x1), num(y1), num(z1)], "faces": faces})
    return {"parent": "minecraft:block/block", "textures": textures, "elements": els}


def variants4(model, suffix=""):
    out = {}
    for fc, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
        v = {"model": model}
        if y:
            v["y"] = y
        out["facing=" + fc + suffix] = v
    return out


def item_def(m3d, m2d):
    return {"model": {"type": "minecraft:select", "property": "minecraft:display_context",
                      "cases": [{"when": "gui", "model": {"type": "minecraft:model", "model": m2d}}],
                      "fallback": {"type": "minecraft:model", "model": m3d}}}


TILES = furn_tex.all_textures()


def make_model(mname, boxes):
    """Dung mo hinh cho khoi mname: dung tay (furn_hand) neu co, khong thi doi hop cu sang hop moi.
    Ghi texture rieng 32x32 (hoac 64x64 neu phuc tap) va mo hinh JSON; tra ve (mo hinh, danh sach hop)."""
    bbd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bb")
    if os.path.exists(os.path.join(bbd, mname + ".bb")) or os.path.exists(os.path.join(bbd, mname + ".imported")):
        # mo hinh da dung/to mau trong Blockbench: giu nguyen, khong sinh lai
        model = json.load(open(os.path.join(RES, f"assets/{NS}/models/block/{mname}.json"), encoding="utf-8"))
        return model, [tuple(e["from"]) + tuple(e["to"]) for e in model["elements"]]
    defs = furn_hand.HAND.get(mname) or bbgen.boxes_to_defs(boxes)
    seed = sum(ord(c) * (i + 1) for i, c in enumerate(mname))
    els, img, size, scale = bbgen.build(defs, seed, TILES)
    tdir = os.path.join(RES, f"assets/{NS}/textures/block/m")
    os.makedirs(tdir, exist_ok=True)
    img.save(os.path.join(tdir, mname + ".png"))
    model = bbgen.model_json(els, f"{NS}:block/m/{mname}")
    jw(os.path.join(RES, f"assets/{NS}/models/block/{mname}.json"), model)
    print("  %-14s %2d hop %3d mat  texture %dx%d  ti le %.2f" % (mname, len(defs), sum(len(e["faces"]) for e in els), size, size, scale))
    return model, [(d[1][0], d[1][1], d[1][2], d[2][0], d[2][1], d[2][2]) for d in defs]


def icon_of(model, px=32, hi=512):
    """Icon 2D: ve mo hinh that, thu nho bang trung binh (giu vien), cat vua khung."""
    big = jrender.render_model({"elements": model["elements"], "textures": model["textures"]}, hi)
    bbox = big.getbbox()
    if bbox is None:
        return Image.new("RGBA", (px, px))
    big = big.crop(bbox)
    w, h = big.size
    s = (px - 2) / max(w, h)
    nw, nh = max(1, round(w * s)), max(1, round(h * s))
    small = big.resize((nw, nh), Image.BOX)
    small.putalpha(small.getchannel("A").point(lambda v: 255 if v >= 128 else 0))
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    out.paste(small, ((px - nw) // 2, px - nh - 1), small)
    return out


def write_item(pid, model, new_def, block_model_name=None):
    jw(os.path.join(RES, f"assets/{NS}/models/item/{pid}.json"), {"parent": f"{NS}:block/{block_model_name or pid}"})
    jw(os.path.join(RES, f"assets/{NS}/models/item/{pid}_2d.json"),
       {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/icon/{pid}"}})
    p = os.path.join(RES, f"assets/{NS}/textures/item/icon/{pid}.png")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    icon_of(model).save(p)
    if new_def:
        jw(os.path.join(RES, f"assets/{NS}/items/{pid}.json"), item_def(f"{NS}:item/{pid}", f"{NS}:item/{pid}_2d"))


def extent(boxes):
    """boxes: danh sach (x0,y0,z0,x1,y1,z1,...)."""
    x0, y0, z0, x1, y1, z1 = P.boxes_extent(boxes)
    return [max(0.0, x0), 0.0, max(0.0, z0), min(16.0, x1), min(16.0, max(y1, 1.0)), min(16.0, z1)]


def set_decor_entries(entries):
    txt = open(JAVA, encoding="utf-8").read()
    for pid, e in entries.items():
        line = '        new Entry("%s", %s)' % (pid, ", ".join(repr(round(float(v), 3)) for v in e))
        pat = re.compile(r'        new Entry\("%s",[^\n]*\)(,?)' % re.escape(pid))
        if pat.search(txt):
            txt = pat.sub(lambda m: line + m.group(1), txt, count=1)
        else:
            txt = re.sub(r"\n    \};", ",\n" + line + "\n    };", txt, count=1)
    open(JAVA, "w", encoding="utf-8").write(txt)


# cong thuc: id -> ("shaped", mau, khoa) | ("shapeless", [nguyen lieu])
PL, BP, BB, S = "#minecraft:planks", "minecraft:bamboo_planks", "minecraft:bamboo", "minecraft:stick"
RECIPES = {
    "ghe_dau": ("shapeless", [PL, S, S]),
    "ghe_dau_tre": ("shapeless", [BB, BB, BB]),
    "ghe_tua": ("shaped", ["P  ", "PPP", "S S"], {"P": PL, "S": S}),
    "ghe_tre": ("shaped", ["B  ", "BBB", "B B"], {"B": BB}),
    "ban_tra": ("shaped", ["PPP", "S S"], {"P": PL, "S": S}),
    "ban_go": ("shaped", ["PPP", "S S", "S S"], {"P": PL, "S": S}),
    "ban_tre": ("shaped", ["BBB", "S S", "S S"], {"B": BB, "S": S}),
    "bo_ban_ghe": ("shaped", ["PPP", "PPP", "S S"], {"P": BP, "S": S}),
    "ghe_dai": ("shaped", ["PPP", "P P"], {"P": PL}),
    "phan_go": ("shaped", ["PPP", "SSS"], {"P": PL, "S": S}),
    "choung_tre": ("shaped", ["BBB", "SSS"], {"B": BB, "S": S}),
    "tu_go": ("shaped", ["PPP", "SPS", "PPP"], {"P": PL, "S": S}),
    "ke_sach": ("shaped", ["PBP", "PPP", "PBP"], {"P": PL, "B": "minecraft:book"}),
    "tu_thap": ("shaped", ["PPP", "PSP"], {"P": PL, "S": S}),
    "goi_dem": ("shapeless", ["minecraft:red_wool", "minecraft:gold_nugget"]),
    "binh_gom": ("shapeless", ["minecraft:clay_ball", "minecraft:clay_ball", "minecraft:blue_dye"]),
    "lu_gom": ("shaped", ["C C", "C C", "CCC"], {"C": "minecraft:clay_ball"}),
    "chau_cay": ("shapeless", ["minecraft:flower_pot", "minecraft:oak_sapling"]),
    "bat_dua": ("shapeless", ["minecraft:bowl", "minecraft:bowl", S, S]),
}


def recipe_json(pid):
    r = RECIPES[pid]
    out = {"category": "misc", "result": {"id": f"{NS}:{pid}", "count": 1}}
    if r[0] == "shapeless":
        out = {"type": "minecraft:crafting_shapeless", **out, "ingredients": r[1]}
    else:
        out = {"type": "minecraft:crafting_shaped", **out, "pattern": r[1], "key": r[2]}
    return out


def main():
    tdir = os.path.join(RES, f"assets/{NS}/textures/block/m")
    os.makedirs(tdir, exist_ok=True)
    for name in TILES:  # o texture vat lieu 16x16 cu khong con dung (moi mo hinh co texture rieng)
        old = os.path.join(tdir, name + ".png")
        if os.path.exists(old):
            os.remove(old)

    entries = {}
    names = {}
    # ---- do moi
    for pid, (vn, boxes, seat) in P.PIECES.items():
        names[pid] = vn
        model, ext = make_model(pid, boxes)
        jw(os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json"), {"variants": variants4(f"{NS}:block/{pid}")})
        write_item(pid, model, True)
        jw(os.path.join(RES, f"data/{NS}/loot_table/blocks/{pid}.json"), {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "bonus_rolls": 0, "conditions": [{"condition": "minecraft:survives_explosion"}],
                       "entries": [{"type": "minecraft:item", "name": f"{NS}:{pid}"}]}],
            "random_sequence": f"{NS}:blocks/{pid}",
        })
        jw(os.path.join(RES, f"data/{NS}/recipe/{pid}.json"), recipe_json(pid))
        entries[pid] = extent(ext)
        for old in (f"assets/{NS}/textures/block/{pid}.png", f"assets/{NS}/textures/item/{pid}.png"):
            if os.path.exists(os.path.join(RES, old)):
                os.remove(os.path.join(RES, old))

    # ---- do cu ve lai
    for pid, models in P.REDO.items():
        built = {mname: make_model(mname, boxes) for mname, boxes in models.items()}
        # den dau: bieu tuong/vat pham la ban tat (khong lua)
        icon_name = "den_dau_tat" if pid == "den_dau" else pid
        write_item(pid, built[icon_name][0], True, icon_name if pid == "den_dau" else None)
        entries[pid] = extent(built[pid][1])
        old = os.path.join(RES, f"assets/{NS}/textures/item/{pid}.png")
        if os.path.exists(old):
            os.remove(old)

    # ---- do cu (cay/canh dao mai) dung tay hoan toan, thay texture dong 64x64 cu
    for pid in ("cay_dao", "cay_mai", "canh_dao", "canh_mai"):
        model, ext = make_model(pid, None)
        write_item(pid, model, True)
        entries[pid] = extent(ext)
        for old in (f"assets/{NS}/textures/block/{pid}.png", f"assets/{NS}/textures/block/{pid}.png.mcmeta",
                    f"assets/{NS}/textures/item/{pid}.png", f"assets/{NS}/textures/item/{pid}.png.mcmeta"):
            if os.path.exists(os.path.join(RES, old)):
                os.remove(os.path.join(RES, old))

    set_decor_entries(entries)

    # lang
    for code in ("en_us", "vi_vn"):
        p = os.path.join(RES, f"assets/{NS}/lang/{code}.json")
        text = open(p, encoding="utf-8").read()
        lang = json.loads(text)
        for pid, vn in names.items():
            lang[f"block.{NS}.{pid}"] = vn
        jw(p, lang)

    # mo khoa cong thuc + tag
    p = os.path.join(RES, f"data/{NS}/advancement/recipes.json")
    adv = json.load(open(p, encoding="utf-8"))
    for pid in names:
        if f"{NS}:{pid}" not in adv["rewards"]["recipes"]:
            adv["rewards"]["recipes"].append(f"{NS}:{pid}")
    jw(p, adv)
    p = os.path.join(RES, f"data/{NS}/tags/block/decor.json")
    tg = json.load(open(p, encoding="utf-8"))
    for pid in names:
        if f"{NS}:{pid}" not in tg["values"]:
            tg["values"].append(f"{NS}:{pid}")
    jw(p, tg)

    for pid, e in entries.items():
        print(pid, [round(v, 2) for v in e])


if __name__ == "__main__":
    main()
