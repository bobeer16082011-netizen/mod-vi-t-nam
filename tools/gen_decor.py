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

# do gia: id -> (ten, scale, ty, tz) lay tu decor/size.mcfunction (cung do phong/do cao nhu hien thi cu)
# ban_tho (ban tho) KHONG chuyen: mo hinh cao 2,3 khoi, vuot gioi han 32px cua mo hinh khoi.
FURN = {
    "ghe_dau": ("Ghế đẩu", 1.3, 0.15, 0.0),
    "ghe_tua": ("Ghế tựa", 1.3, 0.15, 0.0),
    "ban_tra": ("Bàn trà", 1.6, 0.3, 0.0),
    "mam_com": ("Mâm cơm", 1.47, 0.235, 0.0),
    "bo_ban_ghe": ("Bộ bàn ghế đẩu", 1.6, 0.3, 0.0),
}
RECIPES.update({
    "ghe_dau": ("shaped", ["PP", "P "], {"P": "minecraft:bamboo_planks"}),
    "ghe_tua": ("shaped", ["P  ", "PPP", "S S"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
    "ban_tra": ("shaped", ["PP", "PP", "SS"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
    "mam_com": ("shaped", ["PPP", " B "], {"P": "minecraft:bamboo_planks", "B": "minecraft:bowl"}),
    "bo_ban_ghe": ("shaped", ["PPP", "PPP", "S S"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
})


def jw(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def scale_elements(els, sc, ty, tz):
    """Mo phong item_display: scale quanh tam (8,8,8) roi tinh tien (ty,tz tinh theo khoi)."""
    def pt(v):
        return [round(8 + (v[0] - 8) * sc, 4),
                round(8 + ty * 16 + (v[1] - 8) * sc, 4),
                round(8 + tz * 16 + (v[2] - 8) * sc, 4)]
    out = []
    for e in els:
        e = json.loads(json.dumps(e))
        e["from"] = pt(e["from"])
        e["to"] = pt(e["to"])
        if "rotation" in e and "origin" in e["rotation"]:
            e["rotation"]["origin"] = pt(e["rotation"]["origin"])
        for v in e["from"] + e["to"]:
            assert -16 <= v <= 32, ("vuot gioi han 32px", v)
        out.append(e)
    return out


def patch_datapack(furn_ids):
    """Cau noi datapack <-> khoi that: cho ngoi khong co mau, ham jb/placed/removed, pick, orphan."""
    fn = os.path.join(RES, f"data/{NS}/function")

    def rd(rel):
        return open(os.path.join(fn, rel + ".mcfunction"), encoding="utf-8").read()

    def wr(rel, txt):
        path = os.path.join(fn, rel + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)

    # 1) cho ngoi: armor_stand (co thanh mau khi cuoi) -> item_display (khong phai sinh vat song)
    for root, _, files in os.walk(fn):
        for name in files:
            path = os.path.join(root, name)
            t = open(path, encoding="utf-8").read()
            if "vn_seat" not in t or "armor_stand" not in t:
                continue
            if name == "second.mcfunction":
                continue
            t2 = t.replace("{Marker:1b,Invisible:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,Tags:[\"vn_seat\"",
                           "{NoGravity:1b,Silent:1b,Invulnerable:1b,Tags:[\"vn_seat\"")
            t2 = t2.replace("minecraft:armor_stand", "minecraft:item_display")
            open(path, "w", encoding="utf-8").write(t2)
    t = rd("second")
    old = "execute as @e[type=minecraft:armor_stand,tag=vn_seat] at @s run function vn4:decor/seat_check"
    new = ("execute as @e[type=minecraft:item_display,tag=vn_seat] at @s run function vn4:decor/seat_check\n"
           "execute as @e[type=minecraft:armor_stand,tag=vn_seat] at @s run function vn4:decor/seat_check")
    if old in t and "item_display,tag=vn_seat] at @s" not in t:
        t = t.replace(old, new)
    # 2) khoi that bi pha bang cach khac -> don thuc the con lai
    marker = "# jb-orphan"
    if marker not in t:
        t = t.rstrip("\n") + "\n" + marker + "\n" + "".join(
            f"execute as @e[type=minecraft:interaction,tag=vn_jb,tag=vn_t_{i}] at @s unless block ~ ~ ~ {NS}:{i} run function vn4:decor/orphan\n"
            for i in furn_ids)
    wr("second", t)

    # 3) ham cau noi
    wr("jb/placed", "\n".join([
        '$data modify storage vn4:tmp id set value "$(id)"',
        '$data modify storage vn4:tmp yaw set value "$(yaw)"',
        "function vn4:decor/size",
        "execute positioned ~0.5 ~ ~0.5 run function vn4:jb/summon with storage vn4:tmp",
        "execute if score #act vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_act",
        "function vn4:decor/placed",
        "tag @e[type=minecraft:interaction,tag=vn_newi] remove vn_newi", ""]))
    wr("jb/summon", '$summon minecraft:interaction ~ ~ ~ {width:$(w)f,height:$(h)f,response:1b,Rotation:[$(yaw)f,0f],'
                    'Tags:["vn_decor","vn_hit","vn_jb","vn_newi","vn_t_$(id)"]}\n')
    wr("jb/removed", "execute positioned ~0.5 ~ ~0.5 as @e[type=minecraft:interaction,tag=vn_jb,distance=..0.3] "
                     "at @s run function vn4:decor/orphan\n")

    # 4) nhat do bang cach danh vao: go khoi that (khong roi them), ham giveback da dua mon do
    t = rd("decor/pick")
    line = "execute if entity @s[tag=vn_jb] run setblock ~ ~ ~ minecraft:air"
    if line not in t:
        anchor = "execute if entity @s[tag=vn_solid] if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air"
        assert anchor in t
        t = t.replace(anchor, anchor + "\n" + line)
        wr("decor/pick", t)


def main():
    entries = []
    lang = {}
    allitems = [(pid, name, None) for pid, name in PILOT.items()] + [(pid, f[0], f[1:]) for pid, f in FURN.items()]
    for pid, name, furn in allitems:
        src = os.path.join(RES, f"assets/{NS}/models/item/{pid}.json")
        m = json.load(open(src, encoding="utf-8"))
        els = m["elements"]
        if furn:
            els = scale_elements(els, *furn)
        box = [min(e["from"][i] for e in els) for i in range(3)] + [max(e["to"][i] for e in els) for i in range(3)]
        box = [round(v, 3) for v in box]
        # khoi: gioi han trong -16..32 theo chieu cao, 0..16 theo ngang
        box[0] = max(0.0, box[0]); box[2] = max(0.0, box[2])
        box[3] = min(16.0, box[3]); box[5] = min(16.0, box[5])
        if furn:
            box[4] = min(16.0, box[4])
        entries.append((pid, box, bool(furn)))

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
        "rewards": {"recipes": [f"{NS}:{pid}" for pid, _, _ in allitems]},
    })
    lang["itemGroup.vn4"] = "Việt Nam"
    for code in ("en_us", "vi_vn"):
        jw(os.path.join(RES, f"assets/{NS}/lang/{code}.json"), lang)

    # Decor.java
    rows = ",\n".join(
        '        new Entry("%s", %s, %s)' % (pid, ", ".join(repr(float(v)) for v in b), "true" if br else "false")
        for pid, b, br in entries)
    with open(JAVA, "w", encoding="utf-8") as f:
        f.write("""package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1, boolean bridge) {}

    static final Entry[] LIST = {
%s
    };

    private Decor() {}
}
""" % rows)

    # datapack: phat ra khoi that
    for pid, name, _ in allitems:
        p = os.path.join(RES, f"data/{NS}/function/item/{pid}.mcfunction")
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"give @s {NS}:{pid}\n")
    p = os.path.join(RES, f"data/{NS}/function/cmd/decor.mcfunction")
    s = open(p, encoding="utf-8").read()
    msg = ('tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},'
           '{"text":"Món này đã là khối thật: cầm trên tay rồi chuột phải xuống đất để đặt, đập để nhặt lại.","color":"yellow"}]')
    for pid, _, _ in allitems:
        s = re.sub(r"run function vn4:decor/place_cmd \{id:\"%s\"\}" % pid, "run " + msg.replace("\\", "\\\\"), s)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)
    patch_datapack([pid for pid in FURN])
    print("xong:", len(entries), "khoi")


if __name__ == "__main__":
    main()
