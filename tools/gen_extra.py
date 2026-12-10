#!/usr/bin/env python3
"""Them 4 khoi con lai (ban che tao, bo cui, long den, lich) thanh khoi Java that.
Chay MOT LAN tu goc repo (sau gen_decor.py), truoc khi xoa datapack cu:  python3 tools/gen_extra.py
Dau ra: models/block, blockstates, assets/vn4/items, loot_table, lang (them khoa), recipe, advancement,
tags/block/decor.json, them dong vao Decor.java.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_decor as gd  # noqa: E402

RES, NS, ROOT = gd.RES, gd.NS, gd.ROOT

NAMES = {"ban_che_tao": "Bàn chế tạo Việt Nam", "cui": "Bó củi", "long_den": "Lồng đèn Trung Thu", "lich": "Lịch"}
# id -> (mo hinh 3D khi cam tren tay, icon 2D, cac mo hinh khoi can chuyen)
BLOCKS = {
    "ban_che_tao": ("vn4:item/ban_che_tao", "vn4:item/ban_che_tao_2d", ["ban_che_tao"]),
    "cui": ("vn4:item/cui", "vn4:item/cui_2d", ["cui", "cui_chay", "cui_chay2", "cui_tan"]),
    "long_den": ("vn4:item/long_den", "vn4:item/long_den_2d", ["long_den"]),
    "lich": ("vn4:item/lich", "vn4:item/lich_2d", ["lich"]),
}
RECIPES = {
    "ban_che_tao": ("shapeless", ["minecraft:crafting_table", "minecraft:red_dye"]),
    "cui": ("shapeless", ["minecraft:stick"] * 8),
    "lich": ("shapeless", ["minecraft:paper", "minecraft:paper", "minecraft:red_dye"]),
    "long_den": ("shapeless", ["minecraft:paper", "minecraft:paper", "minecraft:torch"]),
}


def main():
    entries = []
    for pid, (hand, icon, models) in BLOCKS.items():
        main_els = None
        for m in models:
            els, _ = gd.convert(f"vn4:item/{m}", m, 1.0, 0.0, 0.0)
            if m == pid:
                main_els = els
        lo, hi = gd.extent(main_els)
        box = [round(v, 3) for v in lo + hi]
        box[0] = max(0.0, box[0]); box[2] = max(0.0, box[2])
        box[3] = min(16.0, box[3]); box[5] = min(16.0, box[5])
        box[1] = 0.0
        box[4] = min(16.0, max(box[4], 1.0))
        entries.append((pid, box))

        bs = os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json")
        if pid == "cui":
            v = {}
            v.update(gd.variants4(f"{NS}:block/cui", suffix=",state=0"))
            v.update(gd.variants4(f"{NS}:block/cui_tan", suffix=",state=2"))
            for fc, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
                opts = []
                for mdl in ("cui_chay", "cui_chay2"):
                    o = {"model": f"{NS}:block/{mdl}"}
                    if y:
                        o["y"] = y
                    opts.append(o)
                v[f"facing={fc},state=1"] = opts
                v[f"facing={fc},state=3"] = opts
            gd.jw(bs, {"variants": v})
        else:
            gd.jw(bs, {"variants": gd.variants4(f"{NS}:block/{pid}")})

        gd.jw(os.path.join(RES, f"assets/{NS}/items/{pid}.json"), gd.item_def(hand, icon))
        gd.jw(os.path.join(RES, f"data/{NS}/loot_table/blocks/{pid}.json"), {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "bonus_rolls": 0, "conditions": [{"condition": "minecraft:survives_explosion"}],
                       "entries": [{"type": "minecraft:item", "name": f"{NS}:{pid}"}]}],
            "random_sequence": f"{NS}:blocks/{pid}",
        })
        r = RECIPES[pid]
        gd.jw(os.path.join(RES, f"data/{NS}/recipe/{pid}.json"),
              {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": r[1],
               "result": {"id": f"{NS}:{pid}", "count": 1}})

    # lang
    for code in ("en_us", "vi_vn"):
        p = os.path.join(RES, f"assets/{NS}/lang/{code}.json")
        lang = json.load(open(p, encoding="utf-8"))
        for pid in BLOCKS:
            lang[f"block.{NS}.{pid}"] = NAMES[pid]
        gd.jw(p, lang)

    # mo khoa cong thuc
    p = os.path.join(RES, f"data/{NS}/advancement/recipes.json")
    adv = json.load(open(p, encoding="utf-8"))
    for pid in BLOCKS:
        if f"{NS}:{pid}" not in adv["rewards"]["recipes"]:
            adv["rewards"]["recipes"].append(f"{NS}:{pid}")
    gd.jw(p, adv)

    # tag
    p = os.path.join(RES, f"data/{NS}/tags/block/decor.json")
    tg = json.load(open(p, encoding="utf-8"))
    for pid in BLOCKS:
        if f"{NS}:{pid}" not in tg["values"]:
            tg["values"].append(f"{NS}:{pid}")
    gd.jw(p, tg)

    # Decor.java
    txt = open(gd.JAVA, encoding="utf-8").read()
    add = ""
    for pid, b in entries:
        if f'new Entry("{pid}"' in txt:
            continue
        add += ',\n        new Entry("%s", %s)' % (pid, ", ".join(repr(float(v)) for v in b))
    if add:
        txt = re.sub(r"\n    \};", add + "\n    };", txt, count=1)
        open(gd.JAVA, "w", encoding="utf-8").write(txt)
    for pid, b in entries:
        print(pid, b)


if __name__ == "__main__":
    main()
