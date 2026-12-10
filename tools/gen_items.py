#!/usr/bin/env python3
"""Sinh vat pham Java (khong con carrot_on_a_stick / datapack) cho mod vn4.

Chay tu goc repo SAU tools/gen_decor.py:  python3 tools/gen_items.py
Dau vao : data/vn4/function/item/*.mcfunction (lenh give cu: ten, mo ta, do an, hieu ung...),
          data/vn4/function/cook/*.mcfunction (nguyen lieu -> cong thuc xep hinh),
          assets/minecraft/items/*.json (mo hinh 3D / 2D cu), tools/dishes.json.
Dau ra  : ItemData.java, assets/vn4/items/<id>.json, lang (item.vn4.<id>), data/vn4/recipe/*.json,
          advancement/recipes.json (mo khoa tat ca cong thuc), vn4_books/*.json (noi dung sach).
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from snbt import parse_give  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "src/main/resources")
FN = os.path.join(RES, "data/vn4/function")
JAVA = os.path.join(ROOT, "src/main/java/vn/vietnam4/ItemData.java")
NS = "vn4"

# vat pham la KHOI (xem Decor/DecorBlocks): khong dang ky o day
BLOCKS = {"ban_che_tao", "cui", "long_den", "lich"}
# mon theo mua: id -> mua (0 xuan, 1 ha, 2 thu, 3 dong), kiem tra o noi nau
SEASON = {"banh_day": 0, "suong_sao": 1, "com_xanh": 2, "khoai_nuong": 3}

# sua mo ta cu cho dung cach choi moi
LORE_FIX = {
    "Cho vào Nồi nấu (chuột phải vào nồi) để nấu chín": "Cầm trên tay, chuột phải vào Nồi nấu để nấu chín",
    "Nguyên liệu: dùng ở Bàn chế tạo Việt Nam": "Nguyên liệu: dùng ở bàn chế tạo",
}


def jw(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def jl(s):
    """Chuoi Java."""
    return json.dumps(s, ensure_ascii=False)


# ------------------------------------------------------------------ vat pham

def load_items():
    items = {}
    d = os.path.join(FN, "item")
    for f in sorted(os.listdir(d)):
        t = open(os.path.join(d, f), encoding="utf-8").read().strip().split("\n")
        if len(t) == 1 and t[0].startswith("give @s minecraft:"):
            base, comp = parse_give(t[0])
            items[f[:-11]] = (base, comp)
    return items


def load_cases():
    cases = {}
    d = os.path.join(RES, "assets/minecraft/items")
    for fn in os.listdir(d):
        m = json.load(open(os.path.join(d, fn), encoding="utf-8"))["model"]
        if m.get("property") != "minecraft:custom_model_data":
            continue
        for c in m["cases"]:
            w = c["when"] if isinstance(c["when"], list) else [c["when"]]
            for x in w:
                cases[x] = c["model"]
    return cases


def item_model(pid, comp, cases):
    cmd = comp["minecraft:custom_model_data"]["strings"][0]
    base = cmd[:-2] if cmd.endswith("_i") else cmd
    m2 = cases[cmd]
    m3 = cases.get(base, m2)
    if m2["type"] == "minecraft:select":
        has = [c["when"] for c in m2["cases"]]
        if "gui" not in has and os.path.exists(os.path.join(RES, "assets/vn4/models/item/%s_2d.json" % pid)):
            m2["cases"].insert(0, {"when": "gui", "model": {"type": "minecraft:model", "model": "vn4:item/%s_2d" % pid}})
        return m2  # 2D o hotbar / 3D tren tay
    if m2["type"] == "minecraft:condition":
        # do an co hinh can dan: hotbar dung 2D, cac cho khac dung 3D
        return {"type": "minecraft:select", "property": "minecraft:display_context",
                "cases": [{"when": "gui", "model": m2}], "fallback": m3}
    return m2


def build_defs(items):
    out = []
    for pid, (base, c) in items.items():
        if pid in BLOCKS:
            continue
        d = {"id": pid, "nutrition": -1, "saturation": 0.0, "always": False, "secs": 0.0, "anim": "",
             "effects": "", "glint": False, "stack": 0, "head": False, "kind": "", "color": "WHITE",
             "lore": [], "dark": 0}
        name = c.get("minecraft:custom_name")
        if name:
            d["name"] = name["text"]
            d["color"] = name.get("color", "white").upper()
        lore, dark = [], 0
        for l in c.get("minecraft:lore", []):
            txt = LORE_FIX.get(l["text"], l["text"])
            lore.append(txt)
            if l.get("color") == "dark_gray":
                dark += 1
        # cac dong xam dam phai nam cuoi
        assert all((i >= len(lore) - dark) == (l.get("color") == "dark_gray")
                   for i, l in enumerate(c.get("minecraft:lore", []))), pid
        d["lore"], d["dark"] = lore, dark
        f = c.get("minecraft:food")
        if f:
            d["nutrition"], d["saturation"], d["always"] = f["nutrition"], float(f["saturation"]), bool(f.get("can_always_eat"))
        co = c.get("minecraft:consumable")
        if co:
            d["secs"], d["anim"] = float(co["consume_seconds"]), co["animation"]
            eff = []
            for ce in co.get("on_consume_effects", []):
                for e in ce["effects"]:
                    eff.append("%s:%d:%d" % (e["id"].split(":")[1], e["duration"], e["amplifier"]))
            d["effects"] = ";".join(eff)
        d["glint"] = bool(c.get("minecraft:enchantment_glint_override"))
        d["stack"] = int(c.get("minecraft:max_stack_size", 0))
        d["head"] = "minecraft:equippable" in c
        if "minecraft:written_book_content" in c:
            d["kind"] = "book"
            d["name"] = c["minecraft:written_book_content"]["title"]
            d["color"] = "GOLD"
            d["stack"] = 1
        elif "minecraft:fireworks" in c:
            d["kind"] = "firework"
        elif pid == "li_xi":
            d["kind"] = "lixi"
        out.append(d)
    return out


def write_java(defs):
    L = []
    L.append("package vn.vietnam4;\n")
    L.append("/** Danh sach vat pham Java cua mod. File nay do tools/gen_items.py sinh ra, dung sua tay. */")
    L.append("final class ItemData {")
    L.append("    record Def(String id, String name, String color, String[] lore, int dark, int nutrition, float saturation,")
    L.append("               boolean always, float secs, String anim, String effects, boolean glint, int stack, boolean head,")
    L.append("               String kind) {}\n")
    L.append("    static final Def[] LIST = {")
    rows = []
    for d in defs:
        lore = "new String[]{" + ", ".join(jl(x) for x in d["lore"]) + "}"
        rows.append("        new Def(%s, %s, %s, %s, %d, %d, %sf, %s, %sf, %s, %s, %s, %d, %s, %s)" % (
            jl(d["id"]), jl(d["name"]), jl(d["color"]), lore, d["dark"], d["nutrition"], repr(d["saturation"]),
            str(d["always"]).lower(), repr(d["secs"]), jl(d["anim"]), jl(d["effects"]),
            str(d["glint"]).lower(), d["stack"], str(d["head"]).lower(), jl(d["kind"])))
    L.append(",\n".join(rows))
    L.append("    };\n")
    L.append("    static final String[] RAW = {" + ", ".join(
        jl(d["id"]) for d in defs if d["id"].endswith("_song")) + "};\n")
    L.append("    private ItemData() {}")
    L.append("}")
    with open(JAVA, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


# ------------------------------------------------------------------ cong thuc

def parse_cook():
    res = {}
    d = os.path.join(FN, "cook")
    for f in sorted(os.listdir(d)):
        n = f[:-11]
        if n in ("fail", "fail_season"):
            continue
        t = open(os.path.join(d, f), encoding="utf-8").read()
        ing = []
        for m in re.finditer(r'^clear @s (\S+?)(?:\[minecraft:custom_data~\{vietnam:"(\w+)"\}\])? (\d+)$', t, flags=re.M):
            if int(m.group(3)) > 0:
                spec = m.group(2) and "vn4:" + m.group(2) or m.group(1)
                if not spec.startswith("#") and ":" not in spec:
                    spec = "minecraft:" + spec
                ing.append((spec, int(m.group(3))))
        outs = collections.Counter(re.findall(r"^function vn4:item/(\w+)$", t, flags=re.M))
        need = re.search(r'cook/fail \{need:"([^"]*)"\}', t)
        res[n] = {"ing": ing, "out": outs, "need": need.group(1) if need else ""}
    return res


def write_recipes(cook, defs, dishes, lang_names):
    d = os.path.join(RES, "data/vn4/recipe")
    ids = {x["id"] for x in defs}
    made = {}
    for n, c in cook.items():
        if not c["ing"] or len(c["out"]) != 1:
            continue
        oid, cnt = next(iter(c["out"].items()))
        if oid not in ids:
            continue
        flat = []
        for spec, k in c["ing"]:
            flat += [spec] * k
        assert len(flat) <= 9, n
        made[oid] = {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": flat,
                     "result": {"id": "vn4:" + oid, "count": cnt}}
    for dish in dishes:
        n = dish["id"] + "_dat"
        made[n] = {"type": "minecraft:crafting_shapeless", "category": "misc",
                   "ingredients": ["vn4:" + dish["id"], "minecraft:bowl"],
                   "result": {"id": "vn4:" + n, "count": 1}}
    for n, r in made.items():
        jw(os.path.join(d, n + ".json"), r)
    return made


def write_advancement():
    d = os.path.join(RES, "data/vn4/recipe")
    ids = sorted(f[:-5] for f in os.listdir(d) if f.endswith(".json"))
    jw(os.path.join(RES, "data/vn4/advancement/recipes.json"), {
        "criteria": {"tick": {"trigger": "minecraft:tick"}},
        "requirements": [["tick"]],
        "rewards": {"recipes": ["vn4:" + i for i in ids]}})
    return ids



# ------------------------------------------------------------------ sach

def txt(t, color="black", bold=False, **kw):
    d = {"text": t, "color": color}
    if bold:
        d["bold"] = True
    d.update(kw)
    return d


def goto(label, page, color="dark_blue"):
    return txt(label, color, click_event={"action": "change_page", "page": page},
               hover_event={"action": "show_text", "value": "Mở trang %d" % page})


# noi dung cac muc (moi muc: danh sach trang, moi trang la chuoi). Sua o day khi doi cach choi.
SECTIONS = [
    ("Nồi nấu", [
        "Đặt Nồi nấu xuống, cầm món SỐNG (chế ở bàn chế tạo) trên tay rồi chuột phải vào nồi. "
        "Cầm cả chồng thì nấu cả chồng, tối đa 8 phần mỗi mẻ.",
        "Món chín thì nồi kêu chuông, chuột phải vào nồi để lấy. Nồi đang nấu thì không nhặt được. "
        "Bốn món theo mùa chỉ nấu được đúng mùa: Bánh dày giò (Xuân), Sương sáo (Hạ), Cốm xanh (Thu), Khoai nướng (Đông).",
    ]),
    ("Củi, lửa và lẩu", [
        "Bó củi (8 gậy): đặt xuống đất, cầm bật lửa hoặc cục lửa chuột phải để nhóm lửa. "
        "Cháy 2 phút rưỡi, sáng như đuốc, rồi thành tro; nhóm lại được.",
        "Nồi đất: cầm 1 con cá chuột phải để kho Cá kho tộ, cầm 2 con để làm Nồi lẩu 6 suất. "
        "Chuột phải vào nồi lẩu để ăn.",
    ]),
    ("Đồ trang trí", [
        "Mọi đồ trang trí là khối thật: đặt xuống, nhìn thấy ngay trong bàn chế tạo. "
        "Ghế, ghế đẩu, võng: chuột phải để ngồi hoặc nằm. Đèn, bàn thờ: cầm bật lửa chuột phải để thắp.",
        "Món ăn bày: 1 món ăn đã nấu + 1 cái bát cho ra món bày tương ứng. "
        "Bàn chế tạo Việt Nam: bàn chế tạo + thuốc nhuộm đỏ. Lịch: 2 giấy + thuốc nhuộm đỏ. "
        "Lồng đèn: 2 giấy + 1 đuốc.",
    ]),
    ("Khách ghé thăm", [
        "Ông đồ ngồi viết chữ gần Tết (cuối Đông, đầu Xuân) và thỉnh thoảng vào ban ngày. "
        "Chuột phải vào ông để mua chữ Phúc, Lộc, Thọ, câu đối bằng giấy + túi mực, hoặc bàn thờ, cây mai, cây đào bằng ngọc lục bảo.",
        "Ông bán hàng ghé khoảng 1 ngày trong 3, ban ngày: rổ tre, ghế, bàn, võng... trả bằng ngọc lục bảo. "
        "Ông không ở lại ban đêm.",
    ]),
    ("Lễ hội và lân", [
        "Lịch riêng của mod: mỗi mùa 30 ngày game, một năm 4 mùa. "
        "Tết (Xuân 1-3), Đoan Ngọ (Hè 5-6), Trung Thu (Thu 15-16), Ông Công Ông Táo (Đông 23-24), Giao thừa (cuối Đông). "
        "Khối Lịch: chuột phải để xem ngày và lễ sắp tới.",
        "Vào ngày lễ có quà, nhạc trống và pháo hoa. Đoàn múa lân ghé thăm vào dịp lễ: chuột phải vào lân để nhận lộc.",
    ]),
    ("Lệnh nhanh", [
        "/viet: menu bấm được\n/sotay: Sổ tay Việt Nam\n/sachct: sách này\n/lich: xem ngày, mùa, lễ sắp tới\n/chetao: nhận Bàn chế tạo",
        "/lixi: mở bao lì xì\n/quale: nhận quà lễ\n/lehoi 1-5: thử lễ hội (tắt: /lehoi tat)\n/odo /thuong /lan: gọi khách (thử)",
    ]),
]


def book_sach(cook, defs, dishes):
    names = {d["id"]: d["name"] for d in defs}
    recipes = []
    for n, c in cook.items():
        if not c["ing"] or len(c["out"]) != 1:
            continue
        oid, cnt = next(iter(c["out"].items()))
        if oid in names and not oid.endswith("_song"):
            recipes.append((oid, cnt, c["need"]))
    recipes.sort(key=lambda r: names[r[0]])
    raw = [(oid, cnt, c["need"]) for n, c in cook.items() for oid, cnt in c["out"].items()
           if oid.endswith("_song") and len(c["out"]) == 1]
    raw.sort(key=lambda r: names[r[0]])
    pages = []  # noi dung trang (khong tinh trang muc luc)
    sec_start = {}

    def block(oid, cnt, need):
        return [txt(names[oid], "dark_red", True), txt(" ×%d" % cnt, "dark_gray"), txt("\n"),
                txt("Cần: " + need + "\n\n", "black")]

    def recipe_pages(title, rs, per):
        for i in range(0, len(rs), per):
            ex = [txt(title + "\n", "dark_green", True)]
            for r in rs[i:i + per]:
                ex += block(*r)
            pages.append(ex)

    sec_start["Chế tạo"] = len(pages)
    recipe_pages("Chế tạo (nguyên liệu)", recipes, 3)
    sec_start["Món sống"] = len(pages)
    recipe_pages("Món sống (đem nấu)", raw, 3)
    for title, ps in SECTIONS:
        sec_start[title] = len(pages)
        for i, p in enumerate(ps):
            pages.append([txt(title + "\n" if i == 0 else "", "dark_green", True), txt(p, "black")])
    order = ["Chế tạo", "Món sống"] + [t for t, _ in SECTIONS]
    toc = [txt("SÁCH CÔNG THỨC\n", "dark_red", True), txt("VIỆT NAM\n\n", "dark_red", True)]
    for t in order:
        toc.append(goto("▸ " + t + "\n", sec_start[t] + 2))
    out = [{"text": "", "extra": toc}]
    total = len(pages)
    for ex in pages:
        out.append({"text": "", "extra": ex + [txt("\n"), goto("[Mục lục]", 1)]})
    assert total + 1 <= 100
    return {"title": "Sách Công Thức Việt Nam", "author": "Mod Việt Nam", "pages": out}


def book_tay(items):
    c = items["so_tay"][1]["minecraft:written_book_content"]
    pages = json.loads(json.dumps(c["pages"]))
    last = json.dumps(pages[-1], ensure_ascii=False)
    last = last.replace("/trigger viet để mở menu.", "Gõ /viet để xem hướng dẫn nhanh.")
    pages[-1] = json.loads(last)
    return {"title": c["title"], "author": "Mod Việt Nam", "pages": pages}


def write_books(items, cook, defs, dishes):
    d = os.path.join(RES, "vn4_books")
    jw(os.path.join(d, "so_tay.json"), book_tay(items))
    jw(os.path.join(d, "sach_ct.json"), book_sach(cook, defs, dishes))

# ------------------------------------------------------------------ main

def main():
    items = load_items()
    cases = load_cases()
    defs = build_defs(items)
    dishes = json.load(open(os.path.join(ROOT, "tools/dishes.json"), encoding="utf-8"))
    cook = parse_cook()
    write_java(defs)

    # mo hinh
    for d in defs:
        jw(os.path.join(RES, "assets/vn4/items/%s.json" % d["id"]),
           {"model": item_model(d["id"], items[d["id"]][1], cases)})

    # ten
    lang = {}
    for code in ("en_us", "vi_vn"):
        p = os.path.join(RES, "assets/vn4/lang/%s.json" % code)
        lang[code] = json.load(open(p, encoding="utf-8"))
        for d in defs:
            lang[code]["item.vn4." + d["id"]] = d["name"]
        jw(p, lang[code])

    write_books(items, cook, defs, dishes)
    made = write_recipes(cook, defs, dishes, lang["vi_vn"])
    ids = write_advancement()
    print("vat pham Java:", len(defs), "| cong thuc xep hinh moi:", len(made), "| mo khoa:", len(ids))
    outs = {next(iter(c["out"])) for c in cook.values() if len(c["out"]) == 1}
    missing = sorted(o for o in outs if o not in made and not os.path.exists(os.path.join(RES, "data/vn4/recipe", o + ".json")))
    print("cook khong co cong thuc (decor khac/khoi):", missing)


if __name__ == "__main__":
    main()
