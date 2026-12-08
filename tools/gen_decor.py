#!/usr/bin/env python3
"""Sinh khoi that (block Java) cho TOAN BO do trang tri dat duoc cua mod vn4. KHONG con thuc the nao.

Chay tu goc repo:  python3 tools/gen_decor.py
Dau vao : tools/decor_names.json (ten), tools/dishes.json (mon an cua noi),
          data/vn4/function/decor/size.mcfunction (kich thuoc/ti le hien thi cu),
          assets/minecraft/items/carrot_on_a_stick.json (mo hinh 3D / 2D cua tung mon),
          data/vn4/function/cook/<id>.mcfunction (cong thuc).
Dau ra  : Decor.java, Dishes.java, blockstates, models/block, textures/block, items (2D o thanh hotbar,
          3D khi cam tren tay), lang, loot_table, recipe, tags/block; doi cac mon "carrot" cu sang
          select display_context; datapack: item/<id> phat khoi that, cua hang ban khoi that.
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
# do an dat ra: lon hon den dau (12 px) mot chut -> canh lon nhat tu 14.4 den 18 px
LAMP_PX = 12.0
FOOD_MIN, FOOD_MAX = LAMP_PX * 1.2, LAMP_PX * 1.5
FOODS = lambda pid: pid.endswith("_dat") and pid not in ("co_dat", "noi_dat")
# mo hinh 3D cam tren tay khac mo hinh dat (den: den tat)
HAND3D = {"den_dau": "vn4:item/den_dau_tat"}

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


def floor_y(sc, ty):
    """Do cao (px) cua day mo hinh sau khi phong to: de giu nguyen day khi doi ti le."""
    return 8 + ty * 16 - 8 * sc


def ty_for(sc, floor):
    return (floor - 8 + 8 * sc) / 16


def extent(els):
    lo = [min(e["from"][i] for e in els) for i in range(3)]
    hi = [max(e["to"][i] for e in els) for i in range(3)]
    return lo, hi


def load_item_model(model_id):
    assert model_id.startswith(NS + ":item/"), model_id
    m = json.load(open(os.path.join(RES, f"assets/{NS}/models/{model_id.split(':')[1]}.json"), encoding="utf-8"))
    assert m.get("parent") == "minecraft:block/block" and "elements" in m, model_id
    return m


def convert(model_id, out_name, sc, ty, tz, hammock=False):
    """Doi mo hinh vat pham thanh mo hinh khoi (phong to dung ti le, chep texture sang block/).
    Tra ve (elements, textures)."""
    m = load_item_model(model_id)
    els, ok = scale_elements(m["elements"], sc, ty, tz)
    assert ok, (model_id, sc)
    tex = {}
    for k, v in m["textures"].items():
        assert v.startswith(f"{NS}:item/"), (model_id, v)
        base = v.split("/", 1)[1]
        tex[k] = f"{NS}:block/{base}"
        for ext in (".png", ".png.mcmeta"):
            s = os.path.join(RES, f"assets/{NS}/textures/item/{base}{ext}")
            if os.path.exists(s):
                d = os.path.join(RES, f"assets/{NS}/textures/block/{base}{ext}")
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copyfile(s, d)
    if out_name:
        jw(os.path.join(RES, f"assets/{NS}/models/block/{out_name}.json"),
           {"parent": "minecraft:block/block", "textures": tex, "elements": els})
    return els, tex


def fit_params(model_id, sc, ty, tz, pid):
    """Ti le/vi tri hien thi cuoi cung: do an chinh ve 14.4..18 px, moi thu phai nam trong -16..32 px."""
    m = load_item_model(model_id)
    lo, hi = extent(m["elements"])
    floor = floor_y(sc, ty)
    if FOODS(pid):
        dim = max(hi[i] - lo[i] for i in range(3))
        big = dim * sc
        if big > FOOD_MAX:
            sc = FOOD_MAX / dim
        elif big < FOOD_MIN:
            sc = FOOD_MIN / dim
        ty = ty_for(sc, floor)
    for _ in range(200):
        _, ok = scale_elements(m["elements"], sc, ty, tz)
        if ok:
            break
        sc *= 0.98
        ty = ty_for(sc, floor)
    else:
        raise AssertionError(pid)
    return round(sc, 4), round(ty, 4), tz


def item_def(model3d, model2d):
    """2D tren thanh hotbar/tui do, 3D khi cam tren tay, tren dat, trong khung."""
    return {"model": {
        "type": "minecraft:select", "property": "minecraft:display_context",
        "cases": [{"when": "gui", "model": {"type": "minecraft:model", "model": model2d}}],
        "fallback": {"type": "minecraft:model", "model": model3d}}}


def variants4(model, extra=None, suffix=None):
    out = {}
    for fc, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
        v = {"model": model}
        if y:
            v["y"] = y
        out["facing=" + fc + (suffix or "")] = v
    return out


def parts4(when_extra, model):
    out = []
    for fc, y in (("north", 0), ("east", 90), ("south", 180), ("west", 270)):
        ap = {"model": model}
        if y:
            ap["y"] = y
        out.append({"when": dict({"facing": fc}, **when_extra), "apply": ap})
    return out


def fix_vanilla_items(report):
    """Cac mon cu (carrot, sherd, cod...) co case "<id>_i" (hinh 2D): doi thanh 2D o gui, 3D o noi khac."""
    d = os.path.join(RES, "assets/minecraft/items")
    n = 0
    for name in sorted(os.listdir(d)):
        path = os.path.join(d, name)
        j = json.load(open(path, encoding="utf-8"))
        m = j["model"]
        if m.get("type") != "minecraft:select" or m.get("property") != "minecraft:custom_model_data":
            continue
        base = {c["when"]: c["model"] for c in m["cases"] if isinstance(c["when"], str)}
        changed = False
        for c in m["cases"]:
            w = c["when"]
            if not isinstance(w, str) or not w.endswith("_i") or c["model"].get("type") != "minecraft:model":
                continue
            b = base.get(w[:-2])
            if not b or b.get("type") != "minecraft:model":
                report.append(f"{name}: {w} khong co ban 3D")
                continue
            c["model"] = item_def(b["model"], c["model"]["model"])["model"]
            changed = True
            n += 1
        if changed:
            jw(path, j)
    print("  doi", n, "mon cu sang 2D (gui) / 3D (tren tay)")


def main():
    names = json.load(open(os.path.join(ROOT, "tools/decor_names.json"), encoding="utf-8"))
    dishes = json.load(open(os.path.join(ROOT, "tools/dishes.json"), encoding="utf-8"))
    size = load_size()
    cases = load_models()
    pick = rd("decor/pick_id")
    ids = [i for i in dict.fromkeys(re.findall(r"vn_t_([a-z_0-9]+)", pick)) if i not in SKIP]
    ids = FIRST + [i for i in ids if i not in FIRST]
    lang = {}
    entries = []
    recipes = {}
    notes = []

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
        model_id = cases[pid]
        P = size[pid]
        sc, ty, tz = fit_params(model_id, float(P["sc"]), float(P["ty"]), float(P["tz"]), pid)
        if (sc, ty) != (round(float(P["sc"]), 4), round(float(P["ty"]), 4)):
            notes.append(f"{pid}: ti le {P['sc']} -> {sc}")
        els, tex = convert(model_id, None if pid in HAMMOCKS else pid, sc, ty, tz)
        # hop va cham/vien chon: bao ngoai cua mo hinh da phong to, cat vao o 1 khoi, cao toi da 1 khoi
        lo, hi = extent(els)
        box = [round(v, 3) for v in lo + hi]
        box[0] = max(0.0, box[0]); box[2] = max(0.0, box[2])
        box[3] = min(16.0, box[3]); box[5] = min(16.0, box[5])
        box[1] = 0.0
        box[4] = min(16.0, max(box[4], 1.0))
        entries.append((pid, box))

        bs = os.path.join(RES, f"assets/{NS}/blockstates/{pid}.json")
        if pid in HAMMOCKS:
            pl, pr, body = els[0:4], els[4:8], els[8:]
            assert all(e["to"][0] < -9 for e in pl) and all(e["from"][0] > 26 for e in pr), pid
            assert all(-12 < e["from"][0] and e["to"][0] < 28 for e in body), pid
            for suffix, part in (("", body), ("_pl", pl), ("_pr", pr)):
                jw(os.path.join(RES, f"assets/{NS}/models/block/{pid}{suffix}.json"),
                   {"parent": "minecraft:block/block", "textures": tex, "elements": part})
            parts = []
            for suffix, extra in (("", {}), ("_pl", {"post_l": "true"}), ("_pr", {"post_r": "true"})):
                parts += parts4(extra, f"{NS}:block/{pid}{suffix}")
            jw(bs, {"multipart": parts})
        elif pid == "den_dau":
            convert("vn4:item/den_dau_tat", "den_dau_tat", sc, ty, tz)
            v = {}
            for lit, mdl in (("true", "den_dau"), ("false", "den_dau_tat")):
                v.update(variants4(f"{NS}:block/{mdl}", suffix=f",lit={lit}"))
            jw(bs, {"variants": v})
        elif pid == "ban_tho":
            v = {}
            for lit in ("true", "false"):
                v.update(variants4(f"{NS}:block/{pid}", suffix=f",lit={lit}"))
            jw(bs, {"variants": v})
        elif pid == "noi_nau":
            parts = parts4({"dish": "0|27"}, f"{NS}:block/noi_nau")
            for d in dishes:
                if d["id"] == "ca_kho":
                    continue
                for st, rd_ in (("soi", "false"), ("xong", "true")):
                    nm = f"noi_nau_{st}_{d['id']}"
                    convert(f"vn4:item/{nm}", nm, sc, ty, tz)
                    parts += parts4({"dish": str(d["idx"]), "ready": rd_}, f"{NS}:block/{nm}")
            jw(bs, {"multipart": parts})
        elif pid == "noi_dat":
            parts = parts4({"dish": "|".join(str(i) for i in range(0, 27))}, f"{NS}:block/noi_dat")
            for st, rd_ in (("soi", "false"), ("xong", "true")):
                convert(f"vn4:item/noi_dat_{st}", f"noi_dat_{st}", sc, ty, tz)
                parts += parts4({"dish": "27", "ready": rd_}, f"{NS}:block/noi_dat_{st}")
            jw(bs, {"multipart": parts})
        elif pid == "noi_lau":
            jw(bs, {"multipart": parts4({}, f"{NS}:block/noi_lau")})
        else:
            jw(bs, {"variants": variants4(f"{NS}:block/{pid}")})

        icon = cases[pid + "_i"]
        assert os.path.exists(os.path.join(RES, f"assets/{NS}/models/{icon.split(':')[1]}.json")), (pid, icon)
        jw(os.path.join(RES, f"assets/{NS}/items/{pid}.json"), item_def(HAND3D.get(pid, model_id), icon))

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

    drows = ",\n".join('        new Dish(%d, "%s", "%s", %d)' % (d["idx"], d["id"], d["name"], d["secs"]) for d in dishes)
    with open(os.path.join(os.path.dirname(JAVA), "Dishes.java"), "w", encoding="utf-8") as f:
        f.write("""package vn.vietnam4;

/** Cac mon nau o noi. File nay do tools/gen_decor.py sinh ra tu tools/dishes.json, dung sua tay. */
final class Dishes {
    record Dish(int idx, String id, String name, int secs) {}

    static final Dish[] ALL = {
%s
    };

    private Dishes() {}

    static Dish byIdx(int idx) {
        for (Dish d : ALL) {
            if (d.idx() == idx) {
                return d;
            }
        }
        return null;
    }

    static Dish byId(String id) {
        for (Dish d : ALL) {
            if (d.id().equals(id)) {
                return d;
            }
        }
        return null;
    }
}
""" % drows)

    fix_vanilla_items(notes)
    patch_datapack(ids)
    print(f"xong: {len(entries)} khoi, cong thuc: {len(recipes)}")
    print("  khong co cong thuc xep hinh:", [p for p in ids if p not in recipes])
    for n in notes:
        print("  ghi chu:", n)


def patch_datapack(ids):
    # cac cua hang/ban che tao dang ban mon cu (carrot_on_a_stick) -> ban khoi that
    total = 0
    for rel in ("table/place", "odo/make", "thuong/make"):
        t, n = convert_sells(rd(rel), set(ids))
        wr(rel, t)
        total += n
    print("  doi", total, "mon ban trong cua hang/ban che tao sang khoi that")

    # mon nhan duoc la khoi that; menu "dat" cu bao nguoi choi cam khoi len tay
    msg = ('tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},'
           '{"text":"Món này đã là khối thật: cầm trên tay rồi chuột phải xuống đất để đặt, đập để nhặt lại.","color":"yellow"}]')
    s = rd("cmd/decor")
    for pid in ids:
        wr(f"item/{pid}", f"give @s {NS}:{pid}\n")
        s = re.sub(r"run function vn4:decor/place_cmd \{id:\"%s\"\}" % pid, "run " + msg.replace("\\", "\\\\"), s)
    wr("cmd/decor", s)


if __name__ == "__main__":
    main()
