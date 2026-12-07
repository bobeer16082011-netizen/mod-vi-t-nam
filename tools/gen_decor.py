#!/usr/bin/env python3
"""Sinh khoi that (block Java) cho TOAN BO do trang tri dat duoc cua datapack vn4.

Chay tu goc repo:  python3 tools/gen_decor.py
Dau vao : tools/decor_names.json (ten), data/vn4/function/decor/size.mcfunction (kich thuoc/ti le cu),
          assets/minecraft/items/carrot_on_a_stick.json (mo hinh 3D / 2D cua tung mon),
          data/vn4/function/cook/<id>.mcfunction (cong thuc).
Dau ra  : Decor.java, blockstates, models/block, textures/block, items, lang, loot_table, recipe,
          tags/block, va sua datapack (item/<id> phat khoi that, cau noi jb/*, pick, orphan...).

Moi khoi that di cung mot thuc the "interaction" vo hinh do datapack tao (jb/placed) de giu nguyen
cac chuc nang cu (ngoi, nau an, dat do len ban...). Hai kieu hien thi:
  mode 1: mo hinh 3D la mo hinh khoi that (phong to dung ti le hien thi cu)
  mode 2: khoi trong suot + datapack van hien thi item_display (do co hinh dong: noi, den, ban tho...)
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "src/main/resources")
FN = os.path.join(RES, "data/vn4/function")
JAVA = os.path.join(ROOT, "src/main/java/vn/vietnam4/Decor.java")
NS = "vn4"

# khong chuyen: lich (hien ngay thang dong), ban che tao/cui (co cach dat rieng)
SKIP = {"lich"}
# co hinh dong do datapack doi lien tuc -> giu item_display, khoi trong suot
DISPLAY_IDS = {"noi_nau", "noi_dat", "noi_lau", "den_dau", "ban_tho"}

# vong: cot (8 phan tu dau) tach rieng, an di khi ben canh la go (xem HammockBlock.java)
HAMMOCKS = {"vong", "vong_xanh", "vong_hoa", "vong_la", "vong_luoi"}

# cong thuc xep hinh viet tay (uu tien hon cong thuc tu dong)
RECIPES = {
    "cay_dao": ("shapeless", ["minecraft:cherry_sapling", "minecraft:flower_pot"]),
    "cay_mai": ("shapeless", ["minecraft:oak_sapling", "minecraft:yellow_dye", "minecraft:yellow_dye"]),
    "cau_doi": ("shapeless", ["minecraft:paper", "minecraft:paper", "minecraft:red_dye", "minecraft:red_dye"]),
    "chu_phuc": ("shaped", ["P", "I", "P"], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "chu_loc": ("shaped", ["PIP"], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "chu_tho": ("shaped", ["PP", "I "], {"P": "minecraft:paper", "I": "minecraft:ink_sac"}),
    "ro_tre": ("shaped", ["BB", "BB"], {"B": "minecraft:bamboo"}),
    "ghe_dau": ("shaped", ["PP", "P "], {"P": "minecraft:bamboo_planks"}),
    "ghe_tua": ("shaped", ["P  ", "PPP", "S S"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
    "ban_tra": ("shaped", ["PP", "PP", "SS"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
    "mam_com": ("shaped", ["PPP", " B "], {"P": "minecraft:bamboo_planks", "B": "minecraft:bowl"}),
    "bo_ban_ghe": ("shaped", ["PPP", "PPP", "S S"], {"P": "minecraft:bamboo_planks", "S": "minecraft:stick"}),
}
FIRST = ["cay_dao", "cay_mai", "chu_phuc", "chu_loc", "chu_tho", "cau_doi", "ro_tre",
         "ghe_dau", "ghe_tua", "ban_tra", "mam_com", "bo_ban_ghe"]


def jw(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def rd(rel):
    return open(os.path.join(FN, rel + ".mcfunction"), encoding="utf-8").read()


def wr(rel, txt):
    path = os.path.join(FN, rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)


def load_size():
    """Doc decor/size.mcfunction: w,h,sc,ty,tz + co #solid/#act/#top cho tung id."""
    s = rd("decor/size")
    P = {}
    for m in re.finditer(
            r'^execute if data storage vn4:tmp \{id:"([a-z_0-9]+)"\} run '
            r'(?:data modify storage vn4:tmp (\w+) set value "([^"]*)"|scoreboard players set #(\w+) vn4 (\d))',
            s, flags=re.M):
        d = P.setdefault(m.group(1), {"w": "1.1", "h": "1.1", "sc": "1.6", "ty": "0.3", "tz": "0"})
        if m.group(2):
            d[m.group(2)] = m.group(3)
        else:
            d["#" + m.group(4)] = int(m.group(5))
    return P


def load_models():
    j = json.load(open(os.path.join(RES, "assets/minecraft/items/carrot_on_a_stick.json"), encoding="utf-8"))
    cases = {}
    for c in j["model"]["cases"]:
        w = c["when"] if isinstance(c["when"], list) else [c["when"]]
        for x in w:
            cases[x] = c["model"]["model"]
    return cases


def scale_elements(els, sc, ty, tz, check=True):
    """Mo phong item_display: scale quanh tam (8,8,8) roi tinh tien (ty,tz tinh theo khoi)."""
    def pt(v):
        return [round(8 + (v[0] - 8) * sc, 4),
                round(8 + ty * 16 + (v[1] - 8) * sc, 4),
                round(8 + tz * 16 + (v[2] - 8) * sc, 4)]
    out = []
    ok = True
    for e in els:
        e = json.loads(json.dumps(e))
        e["from"] = pt(e["from"])
        e["to"] = pt(e["to"])
        if "rotation" in e and "origin" in e["rotation"]:
            e["rotation"]["origin"] = pt(e["rotation"]["origin"])
        for v in e["from"] + e["to"]:
            if not -16 <= v <= 32:
                ok = False
        out.append(e)
    return out, ok


def auto_pattern(items):
    """Xep nguyen lieu (danh sach phang) vao luoi 3x3 theo thu tu goc truoc de khong trung cong thuc goc."""
    order = [(0, 0), (0, 2), (2, 0), (2, 2), (1, 1), (0, 1), (2, 1), (1, 0), (1, 2)]
    grid = [[" "] * 3 for _ in range(3)]
    key = {}
    sym = {}
    for n, it in enumerate(items):
        if it not in sym:
            sym[it] = "ABCDEFGHI"[len(sym)]
            key[sym[it]] = it
        r, c = order[n]
        grid[r][c] = sym[it]
    rows = ["".join(r) for r in grid]
    while rows and not rows[0].strip():
        rows.pop(0)
    while rows and not rows[-1].strip():
        rows.pop()
    cols = [i for i in range(3) if any(r[i] != " " for r in rows)]
    rows = ["".join(r[i] for i in range(min(cols), max(cols) + 1)) for r in rows]
    return rows, key


def cook_ingredients(pid):
    p = os.path.join(FN, "cook", pid + ".mcfunction")
    if not os.path.exists(p):
        return None
    ing = []
    for m in re.finditer(r"^clear @s (minecraft:[a-z_]+) (\d+)$", open(p, encoding="utf-8").read(), flags=re.M):
        if int(m.group(2)) > 0:
            ing.append((m.group(1), int(m.group(2))))
    return ing or None


def convert_sells(t, idset):
    """Doi cac mon 'sell' cua thuong nhan/ban che tao tu carrot_on_a_stick cu sang vat pham khoi that."""
    out, i = [], 0
    key = 'sell:{id:"minecraft:carrot_on_a_stick"'
    n = 0
    while True:
        j = t.find(key, i)
        if j < 0:
            out.append(t[i:])
            break
        k = j + len("sell:")
        depth, e = 0, k
        while True:
            c = t[e]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    break
            e += 1
        comp = t[k:e + 1]
        m = re.search(r'vietnam:"([a-z_0-9]+)"', comp)
        cnt = re.search(r"count:(\d+)", comp)
        if m and "decor:1b" in comp and m.group(1) in idset:
            out.append(t[i:j])
            out.append('sell:{id:"%s:%s",count:%s}' % (NS, m.group(1), cnt.group(1)))
            n += 1
        else:
            out.append(t[i:e + 1])
        i = e + 1
    res = "".join(out)
    assert res.count("{") == res.count("}")
    return res, n


def main():
    names = json.load(open(os.path.join(ROOT, "tools/decor_names.json"), encoding="utf-8"))
    size = load_size()
    cases = load_models()
    pick = rd("decor/pick_id")
    ids = [i for i in dict.fromkeys(re.findall(r"vn_t_([a-z_0-9]+)", pick)) if i not in SKIP]
    ids = FIRST + [i for i in ids if i not in FIRST]
    lang = {}
    entries = []
    recipes = {}

    # cong thuc tu dong: chi khi bo nguyen lieu la duy nhat
    multi = {}
    for pid in ids:
        ing = cook_ingredients(pid)
        if ing:
            multi.setdefault(tuple(sorted(ing)), []).append(pid)
    for pid in ids:
        if pid in RECIPES:
            recipes[pid] = RECIPES[pid]
            continue
        ing = cook_ingredients(pid)
        if not ing or len(multi[tuple(sorted(ing))]) > 1:
            continue
        flat = [it for it, n in sorted(ing) for _ in range(n)]
        if len(flat) < 2 or len(flat) > 9:
            continue
        rows, key = auto_pattern(flat)
        recipes[pid] = ("shaped", rows, key)

    for pid in ids:
        mp = cases[pid].split(":")[1]
        src = os.path.join(RES, f"assets/{NS}/models/{mp}.json")
        m = json.load(open(src, encoding="utf-8"))
        assert m.get("parent") == "minecraft:block/block" and "elements" in m, pid
        P = size[pid]
        sc, ty, tz = float(P["sc"]), float(P["ty"]), float(P["tz"])
        els, fits = scale_elements(m["elements"], sc, ty, tz)
        mode = 2 if (pid in DISPLAY_IDS or not fits) else 1
        # hop va cham/vien chon: bao ngoai cua mo hinh da phong to, cat vao o 1 khoi, cao toi da 1 khoi
        box = [min(e["from"][i] for e in els) for i in range(3)] + [max(e["to"][i] for e in els) for i in range(3)]
        box = [round(v, 3) for v in box]
        box[0] = max(0.0, box[0]); box[2] = max(0.0, box[2])
        box[3] = min(16.0, box[3]); box[5] = min(16.0, box[5])
        box[1] = 0.0
        box[4] = min(16.0, max(box[4], 1.0))
        entries.append((pid, box, mode))

        tex = {}
        for k, v in m["textures"].items():
            assert v.startswith(f"{NS}:item/"), (pid, v)
            base = v.split("/", 1)[1]
            tex[k] = f"{NS}:block/{base}"
            for ext in (".png", ".png.mcmeta"):
                s = os.path.join(RES, f"assets/{NS}/textures/item/{base}{ext}")
                if os.path.exists(s):
                    d = os.path.join(RES, f"assets/{NS}/textures/block/{base}{ext}")
                    os.makedirs(os.path.dirname(d), exist_ok=True)
                    shutil.copyfile(s, d)
        if pid in HAMMOCKS:
            assert mode == 1, pid
            pl, pr, body = els[0:4], els[4:8], els[8:]
            assert all(e["to"][0] < -9 for e in pl) and all(e["from"][0] > 26 for e in pr), pid
            assert all(-12 < e["from"][0] and e["to"][0] < 28 for e in body), pid
            for suffix, part in (("", body), ("_pl", pl), ("_pr", pr)):
                jw(os.path.join(RES, f"assets/{NS}/models/block/{pid}{suffix}.json"),
                   {"parent": "minecraft:block/block", "textures": tex, "elements": part})
            parts = []
            for fc, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
                for suffix, extra in (("", {}), ("_pl", {"post_l": "true"}), ("_pr", {"post_r": "true"})):
                    ap = {"model": f"{NS}:block/{pid}{suffix}"}
                    if y:
                        ap["y"] = y
                    parts.append({"when": dict({"facing": fc}, **extra), "apply": ap})
            jw(os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json"), {"multipart": parts})
            bm = None
        elif mode == 1:
            bm = {"parent": "minecraft:block/block", "textures": tex, "elements": els}
        else:
            bm = {"textures": {"particle": tex.get("particle") or list(tex.values())[0]}}
        if bm is not None:
            jw(os.path.join(RES, f"assets/{NS}/models/block/{pid}.json"), bm)
            jw(os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json"), {"variants": {
                "facing=north": {"model": f"{NS}:block/{pid}"},
                "facing=east": {"model": f"{NS}:block/{pid}", "y": 90},
                "facing=south": {"model": f"{NS}:block/{pid}", "y": 180},
                "facing=west": {"model": f"{NS}:block/{pid}", "y": 270},
            }})

        icon = cases[pid + "_i"]
        assert os.path.exists(os.path.join(RES, f"assets/{NS}/models/{icon.split(':')[1]}.json")), (pid, icon)
        jw(os.path.join(RES, f"assets/{NS}/items/{pid}.json"), {"model": {"type": "minecraft:model", "model": icon}})

        jw(os.path.join(RES, f"data/{NS}/loot_table/blocks/{pid}.json"), {
            "type": "minecraft:block",
            "pools": [{"rolls": 1, "bonus_rolls": 0, "conditions": [{"condition": "minecraft:survives_explosion"}],
                       "entries": [{"type": "minecraft:item", "name": f"{NS}:{pid}"}]}],
            "random_sequence": f"{NS}:blocks/{pid}",
        })
        lang[f"block.{NS}.{pid}"] = names[pid]

        # xoa file cu cua lan chay truoc (khong con cong thuc)
        rp = os.path.join(RES, f"data/{NS}/recipe/{pid}.json")
        if pid in recipes:
            r = recipes[pid]
            res = {"id": f"{NS}:{pid}", "count": 1}
            if r[0] == "shapeless":
                rec = {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": r[1], "result": res}
            else:
                rec = {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": r[1], "key": r[2], "result": res}
            jw(rp, rec)
        elif os.path.exists(rp):
            os.remove(rp)

    jw(os.path.join(RES, f"data/{NS}/advancement/recipes.json"), {
        "criteria": {"vao_game": {"trigger": "minecraft:tick"}},
        "rewards": {"recipes": [f"{NS}:{pid}" for pid in ids if pid in recipes]},
    })
    jw(os.path.join(RES, f"data/{NS}/tags/block/decor.json"), {"values": [f"{NS}:{pid}" for pid in ids]})
    lang["itemGroup.vn4"] = "Việt Nam"
    for code in ("en_us", "vi_vn"):
        jw(os.path.join(RES, f"assets/{NS}/lang/{code}.json"), lang)

    rows = ",\n".join(
        '        new Entry("%s", %s, %d)' % (pid, ", ".join(repr(float(v)) for v in b), mode)
        for pid, b, mode in entries)
    with open(JAVA, "w", encoding="utf-8") as f:
        f.write("""package vn.vietnam4;

/** Danh sach khoi trang tri that. File nay do tools/gen_decor.py sinh ra, dung sua tay. */
final class Decor {
    /** mode 1: mo hinh khoi that; mode 2: khoi trong suot, datapack van ve item_display. */
    record Entry(String id, double x0, double y0, double z0, double x1, double y1, double z1, int mode) {}

    static final Entry[] LIST = {
%s
    };

    private Decor() {}
}
""" % rows)

    patch_datapack(ids, size)
    n2 = sum(1 for _, _, m in entries if m == 2)
    print(f"xong: {len(entries)} khoi (mode 2: {n2}), cong thuc: {len(recipes)}")
    print("  khong co cong thuc xep hinh:", [p for p in ids if p not in recipes])
    print("  mode 2:", [p for p, _, m in entries if m == 2])


def patch_datapack(ids, size):
    # 1) cho ngoi: armor_stand (co thanh mau) -> item_display (khong phai sinh vat song)
    for root, _, files in os.walk(FN):
        for name in files:
            path = os.path.join(root, name)
            t = open(path, encoding="utf-8").read()
            if "vn_seat" not in t or "armor_stand" not in t or name == "second.mcfunction":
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
    # 2) khoi that bi pha bang cach khac -> don thuc the con lai (mot dong cho moi giay)
    t = re.sub(r"\n# jb-orphan\n(?:execute as @e\[type=minecraft:interaction,tag=vn_jb[^\n]*\n)+", "\n", t)
    t = t.rstrip("\n") + ("\n# jb-orphan\nexecute as @e[type=minecraft:interaction,tag=vn_jb] at @s "
                          f"unless block ~ ~ ~ #{NS}:decor run function vn4:decor/orphan\n")
    wr("second", t)

    # 3) ham cau noi
    common = [
        '$data modify storage vn4:tmp id set value "$(id)"',
        '$data modify storage vn4:tmp yaw set value "$(yaw)"',
        "function vn4:decor/size",
        "execute positioned ~0.5 ~ ~0.5 run function vn4:jb/summon with storage vn4:tmp",
    ]
    tail = [
        "execute if score #act vn4 matches 1 run tag @e[type=minecraft:interaction,tag=vn_newi,limit=1] add vn_act",
        "function vn4:decor/placed",
        "tag @e[type=minecraft:interaction,tag=vn_newi] remove vn_newi",
        "tag @e[type=minecraft:item_display,tag=vn_new] remove vn_new", ""]
    wr("jb/placed", "\n".join(common + tail))
    wr("jb/placed_d", "\n".join(common + ["execute align xyz positioned ~0.5 ~0.5 ~0.5 run function vn4:jb/disp with storage vn4:tmp"] + tail))
    wr("jb/summon", '$summon minecraft:interaction ~ ~ ~ {width:$(w)f,height:$(h)f,response:1b,Rotation:[$(yaw)f,0f],'
                    'Tags:["vn_decor","vn_hit","vn_jb","vn_newi","vn_t_$(id)"]}\n')
    wr("jb/disp", '$summon minecraft:item_display ~ ~ ~ {Tags:["vn_decor","vn_new","vn_t_$(id)"],item_display:"none",'
                  'Rotation:[$(yaw)f,0f],transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],'
                  'scale:[$(sc)f,$(sc)f,$(sc)f],translation:[0f,$(ty)f,$(tz)f]},'
                  'item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:custom_data":{vietnam:"$(id)"},'
                  '"minecraft:custom_model_data":{strings:["$(id)"]}}}}\n')
    wr("jb/removed", "execute positioned ~0.5 ~ ~0.5 as @e[type=minecraft:interaction,tag=vn_jb,distance=..0.3] "
                     "at @s run function vn4:decor/orphan\n")

    # 4) nhat do bang cach danh vao: go khoi that (khong roi them), ham giveback da dua mon do
    t = rd("decor/pick")
    line = "execute if entity @s[tag=vn_jb] run setblock ~ ~ ~ minecraft:air"
    if line not in t:
        anchor = "execute if entity @s[tag=vn_solid] if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air"
        assert anchor in t
        wr("decor/pick", t.replace(anchor, anchor + "\n" + line))

    # 5) dat do len ban: nhan ca vat pham khoi that dang cam tren tay
    top_ids = [i for i in ids if size[i].get("#top")]
    t = rd("decor/held_id")
    t = re.sub(r"^# vn4-real-items\n(?:execute if items entity @s weapon.mainhand vn4:[^\n]*\n)+", "", t, flags=re.M)
    block = "# vn4-real-items\n" + "".join(
        f'execute if items entity @s weapon.mainhand {NS}:{i} run return run function vn4:decor/held_real {{id:"{i}"}}\n'
        for i in top_ids)
    first = "scoreboard players set #held vn4 0\n"
    assert t.startswith(first)
    wr("decor/held_id", first + block + t[len(first):])
    wr("decor/held_real", '$data modify storage vn4:tmp id set value "$(id)"\nscoreboard players set #held vn4 1\n')
    t = rd("decor/place_top")
    clr = f"$execute unless entity @s[gamemode=creative] run clear @s {NS}:$(id) 1"
    if clr not in t:
        wr("decor/place_top", t.rstrip("\n") + "\n" + clr + "\n")

    # 5b) cac cua hang/ban che tao dang ban mon cu (carrot_on_a_stick) -> ban khoi that
    total = 0
    for rel in ("table/place", "odo/make", "thuong/make"):
        t, n = convert_sells(rd(rel), set(ids))
        wr(rel, t)
        total += n
    print("  doi", total, "mon ban trong cua hang/ban che tao sang khoi that")

    # 6) mon nhan duoc la khoi that; menu "dat" cu bao nguoi choi cam khoi len tay
    msg = ('tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},'
           '{"text":"Món này đã là khối thật: cầm trên tay rồi chuột phải xuống đất để đặt, đập để nhặt lại.","color":"yellow"}]')
    s = rd("cmd/decor")
    for pid in ids:
        wr(f"item/{pid}", f"give @s {NS}:{pid}\n")
        s = re.sub(r"run function vn4:decor/place_cmd \{id:\"%s\"\}" % pid, "run " + msg.replace("\\", "\\\\"), s)
    wr("cmd/decor", s)


if __name__ == "__main__":
    main()
