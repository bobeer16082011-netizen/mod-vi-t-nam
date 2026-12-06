#!/usr/bin/env python3
"""Sinh khoi that (block Java) cho cac mon trang tri tinh tu mo hinh 3D co san.

Chay tu goc repo:  python3 tools/gen_decor.py
Dau vao : src/main/resources/assets/vn4/models/item/<id>.json (mo hinh 3D) + textures/item/*
Dau ra  : Decor.java, blockstates, models/block, textures/block, items, lang, loot_table
          va sua datapack: item/<id>.mcfunction phat khoi that, cmd/decor khong goi ham dat cu.
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "src/main/resources")
JAVA = os.path.join(ROOT, "src/main/java/vn/vietnam4/Decor.java")
NS = "vn4"

# id -> ten hien thi
PILOT = {
    "cay_dao": "Cây đào",
    "cay_mai": "Cây mai",
    "chu_phuc": "Chữ Phúc",
    "chu_loc": "Chữ Lộc",
    "chu_tho": "Chữ Thọ",
    "cau_doi": "Câu đối",
    "ro_tre": "Rổ tre",
}

# cong thuc tren ban che tao thuong (cung nguyen lieu voi menu Ban che tao Viet Nam).
# shapeless: danh sach nguyen lieu; shaped: (mau, bang ky hieu)
RECIPES = {
    "cay_dao": ("shapeless", ["minecraft:cherry_sapling", "minecraft:flower_pot"]),
    "cay_mai": ("shapeless", ["minecraft:oak_sapling", "minecraft:yellow_dye", "minecraft:yellow_dye"]),
    "cau_doi": ("shapeless", ["minecraft:paper", "minecraft:paper", "minecraft:red_dye", "minecraft:red_dye"]),
    "chu_phuc": ("shaped", ["P", "I", "P"], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "chu_loc": ("shaped", ["PIP"], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "chu_tho": ("shaped", ["PP", "I "], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "ro_tre": ("shaped", ["BB", "BB"], {"B": "minecraft:bamboo"}),
}


def jw(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    entries = []
    lang = {}
    for pid, name in PILOT.items():
        src = os.path.join(RES, f"assets/{NS}/models/item/{pid}.json")
        m = json.load(open(src, encoding="utf-8"))
        els = m["elements"]
        box = [min(e["from"][i] for e in els) for i in range(3)] + [max(e["to"][i] for e in els) for i in range(3)]
        box = [round(v, 3) for v in box]
        # khoi: gioi han trong -16..32 theo chieu cao, 0..16 theo ngang
        box[0] = max(0.0, box[0]); box[2] = max(0.0, box[2])
        box[3] = min(16.0, box[3]); box[5] = min(16.0, box[5])
        entries.append((pid, box))

        # mo hinh khoi: doi texture item/ -> block/
        tex = {}
        for k, v in m["textures"].items():
            assert v.startswith(f"{NS}:item/"), v
            base = v.split("/", 1)[1]
            tex[k] = f"{NS}:block/{base}"
            for ext in (".png", ".png.mcmeta"):
                s = os.path.join(RES, f"assets/{NS}/textures/item/{base}{ext}")
                if os.path.exists(s):
                    d = os.path.join(RES, f"assets/{NS}/textures/block/{base}{ext}")
                    os.makedirs(os.path.dirname(d), exist_ok=True)
                    shutil.copyfile(s, d)
        bm = {"parent": "minecraft:block/block", "textures": tex, "elements": els}
        jw(os.path.join(RES, f"assets/{NS}/models/block/{pid}.json"), bm)

        # blockstate: mo hinh goc co mat truoc huong bac (y=0), facing = huong mat truoc
        jw(os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json"), {"variants": {
            "facing=north": {"model": f"{NS}:block/{pid}"},
            "facing=east": {"model": f"{NS}:block/{pid}", "y": 90},
            "facing=south": {"model": f"{NS}:block/{pid}", "y": 180},
            "facing=west": {"model": f"{NS}:block/{pid}", "y": 270},
        }})

        # vat pham: bieu tuong 2D
        icon = f"{NS}:item/{pid}_2d"
        assert os.path.exists(os.path.join(RES, f"assets/{NS}/models/item/{pid}_2d.json")), icon
        jw(os.path.join(RES, f"assets/{NS}/items/{pid}.json"), {"model": {"type": "minecraft:model", "model": icon}})

        # drop chinh no
        jw(os.path.join(RES, f"data/{NS}/loot_table/blocks/{pid}.json"), {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "bonus_rolls": 0, "conditions": [{"condition": "minecraft:survives_explosion"}],
                       "entries": [{"type": "minecraft:item", "name": f"{NS}:{pid}"}]}],
            "random_sequence": f"{NS}:blocks/{pid}",
        })
        lang[f"block.{NS}.{pid}"] = name

        r = RECIPES[pid]
        res = {"id": f"{NS}:{pid}", "count": 1}
        if r[0] == "shapeless":
            rec = {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": r[1], "result": res}
        else:
            rec = {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": r[1], "key": r[2], "result": res}
        jw(os.path.join(RES, f"data/{NS}/recipe/{pid}.json"), rec)

    # mo khoa cong thuc ngay lan dau vao the gioi de hien trong sach cong thuc
    jw(os.path.join(RES, f"data/{NS}/advancement/recipes.json"), {
        "criteria": {"vao_game": {"trigger": "minecraft:tick"}},
        "rewards": {"recipes": [f"{NS}:{pid}" for pid in PILOT]},
    })
    lang["itemGroup.vn4"] = "Việt Nam"
    for code in ("en_us", "vi_vn"):
        jw(os.path.join(RES, f"assets/{NS}/lang/{code}.json"), lang)

    # Decor.java
    rows = ",\n".join(
        '        new Entry("%s", %s)' % (pid, ", ".join(repr(float(v)) for v in b)) for pid, b in entries)
    with open(JAVA, "w", encoding="utf-8") as f:
        f.write("""package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1) {}

    static final Entry[] LIST = {
%s
    };

    private Decor() {}
}
""" % rows)

    # datapack: phat ra khoi that
    for pid, name in PILOT.items():
        p = os.path.join(RES, f"data/{NS}/function/item/{pid}.mcfunction")
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"give @s {NS}:{pid}\n")
    p = os.path.join(RES, f"data/{NS}/function/cmd/decor.mcfunction")
    s = open(p, encoding="utf-8").read()
    msg = ('tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},'
           '{"text":"Món này đã là khối thật: cầm trên tay rồi chuột phải xuống đất để đặt, đập để nhặt lại.","color":"yellow"}]')
    for pid in PILOT:
        s = re.sub(r"run function vn4:decor/place_cmd \{id:\"%s\"\}" % pid, "run " + msg.replace("\\", "\\\\"), s)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)
    print("xong:", len(entries), "khoi")


if __name__ == "__main__":
    main()
