#!/usr/bin/env python3
"""Tuong thich Farmer's Delight (FD) va Kaleidoscope Cookery (KC) - idempotent.

Sinh:
  * data/vn4/recipe/fd/<mon>.json  - noi nau FD (farmersdelight:cooking): X_song -> X
  * data/vn4/recipe/kc/<mon>.json  - noi KC (kaleidoscope_cookery:pot):  X_song -> X
  * vai cong thuc che tao phu dung nguyen lieu cua FD (nuoc dung xuong, sua)
  * tag nguyen lieu mo rong (id lay tu jar that, deu 'required: false')
Moi cong thuc co fabric:load_conditions nen khong co mod kia thi bi bo qua, khong loi.
Mon theo mua (banh_day, suong_sao, com_xanh, khoai_nuong) khong sinh cong thuc, de giu luat mua cua mod.
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'src/main/resources/data/vn4')
SEASONAL = {'banh_day', 'suong_sao', 'com_xanh', 'khoai_nuong'}
DRINKS = {'ca_phe', 'ruou_nep', 'nuoc_mia'}
SECS = {}  # doc tu Dishes.java


def cond(mod):
    return [{"condition": "fabric:all_mods_loaded", "values": [mod]}]


def jwrite(path, d, nl=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, indent=2, ensure_ascii=False) + ('\n' if nl else ''))


def read_secs():
    import re
    s = open(os.path.join(ROOT, 'src/main/java/vn/vietnam4/Dishes.java'), encoding='utf-8').read()
    for m in re.finditer(r'new Dish\(\s*\d+\s*,\s*"(\w+)"\s*,\s*"[^"]*"\s*,\s*(\d+)\s*\)', s):
        SECS[m.group(1)] = int(m.group(2))


def dishes():
    out = []
    for p in sorted(glob.glob(os.path.join(DATA, 'recipe/*_song.json'))):
        r = json.load(open(p, encoding='utf-8'))
        rid = r['result']['id']  # vn4:X_song
        name = rid.split(':')[1][:-len('_song')]
        out.append(name)
    return out


def gen_recipes():
    names = [n for n in dishes() if n not in SEASONAL and n not in ('nem_ran', 'banh_xeo')]  # món chiên: dùng lửa trại/chảo
    for n in names:
        secs = SECS.get(n, 10)
        jwrite(os.path.join(DATA, 'recipe/fd/%s.json' % n), {
            "fabric:load_conditions": cond('farmersdelight'),
            "type": "farmersdelight:cooking",
            "cookingtime": secs * 20,
            "experience": 1.0,
            "ingredients": ["vn4:%s_song" % n],
            "recipe_book_tab": "drinks" if n in DRINKS else "meals",
            "result": {"id": "vn4:%s" % n},
        })
        jwrite(os.path.join(DATA, 'recipe/kc/%s.json' % n), {
            "fabric:load_conditions": cond('kaleidoscope_cookery'),
            "type": "kaleidoscope_cookery:pot",
            "ingredients": ["vn4:%s_song" % n],
            "result": {"count": 1, "id": "vn4:%s" % n},
        })
    return names


def shapeless(name, mod, ingredients, result, count):
    jwrite(os.path.join(DATA, 'recipe/%s/%s.json' % ('fd' if mod == 'farmersdelight' else 'kc', name)), {
        "fabric:load_conditions": cond(mod),
        "type": "minecraft:crafting_shapeless",
        "category": "misc",
        "ingredients": ingredients,
        "result": {"id": result, "count": count},
    })


def gen_extra():
    fd = 'farmersdelight'
    shapeless('pho_song_xuong', fd, ['vn4:soi_bun', 'vn4:soi_bun', '#vn4:bo_chin', 'farmersdelight:bone_broth'],
              'vn4:pho_song', 2)
    shapeless('bun_bo_hue_song_xuong', fd, ['vn4:soi_bun', 'vn4:soi_bun', '#vn4:bo_chin', 'farmersdelight:bone_broth'],
              'vn4:bun_bo_hue_song', 2)
    shapeless('banh_flan_song_sua', fd, ['minecraft:egg', 'minecraft:egg', '#vn4:sua', 'minecraft:sugar'],
              'vn4:banh_flan_song', 4)


def tag(name, have, opt):
    vals = list(have) + [{"id": o, "required": False} for o in opt]
    jwrite(os.path.join(DATA, 'tags/item/%s.json' % name), {"replace": False, "values": vals})


def gen_tags():
    FD, KC = 'farmersdelight:', 'kaleidoscope_cookery:'
    tag('heo_song', ['minecraft:porkchop'],
        [KC + 'raw_pork_belly', FD + 'bacon', FD + 'ham', '#c:foods/raw_pork'])
    tag('heo_chin', ['minecraft:cooked_porkchop'],
        [KC + 'cooked_pork_belly', FD + 'cooked_bacon', FD + 'smoked_ham', '#c:foods/cooked_pork'])
    tag('bo_chin', ['minecraft:cooked_beef'], [FD + 'beef_patty', '#c:foods/cooked_beef'])
    tag('ca_song', ['minecraft:cod', 'minecraft:salmon'],
        [FD + 'cod_slice', FD + 'salmon_slice'])
    tag('ca_chin', ['minecraft:cooked_cod', 'minecraft:cooked_salmon'],
        [FD + 'cooked_cod_slice', FD + 'cooked_salmon_slice'])
    tag('lua', ['minecraft:wheat'], [FD + 'rice', KC + 'rice'])
    tag('bot', ['minecraft:wheat'], [KC + 'flour', KC + 'raw_dough', FD + 'wheat_dough'])
    tag('rau', ['minecraft:fern'],
        [KC + 'lettuce', FD + 'cabbage_leaf', FD + 'cabbage', FD + 'onion', FD + 'tomato'])
    tag('la', ['minecraft:lily_pad'], [FD + 'cabbage_leaf'])
    tag('soi', ['minecraft:wheat'], [FD + 'raw_pasta', KC + 'raw_noodles'])
    tag('sua', ['minecraft:milk_bucket'], [FD + 'milk_bottle', '#c:drinks/milk'])
    tag('dao', [], ['#' + FD + 'tools/knives', '#' + KC + 'kitchen_knife', '#c:tools/knife', '#minecraft:swords'])
    tag('gung', ['minecraft:carrot'], [])


if __name__ == '__main__':
    read_secs()
    names = gen_recipes()
    gen_extra()
    gen_tags()
    print('mon co cong thuc noi FD/KC:', len(names))
