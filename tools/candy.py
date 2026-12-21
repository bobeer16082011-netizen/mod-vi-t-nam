#!/usr/bin/env python3
"""Dang ky he thong Banh keo & Mut Tet (Luot 1: mut_dua, mut_gung, mut_bi, mut_sen, banh_com).

Chay lai nhieu lan van an toan (idempotent). Moi mon gom:
  - Def trong ItemData.java (FoodProperties + hieu ung)
  - Entry trong Decor.java (khoi X_dat, lay hop bao tu mo hinh khoi)
  - items/X.json, items/X_dat.json, models/item/X_2d.json
  - lang vi/en, cong thuc, advancement, tag khoi decor, tag nguyen lieu
Mo hinh/texture do tools/bbimport2.py (--dish) sinh ra truoc.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'src/main/resources')
JAVA = os.path.join(ROOT, 'src/main/java/vn/vietnam4')

# id, ten, mau, mo ta, dong hieu ung, nutrition, saturation, secs, effects
ITEMS = [
    ('mut_dua', 'Mứt dừa', 'WHITE', 'Mứt dừa ba màu, ngọt thanh ngày Tết', 'Ăn: Tốc độ I (15 giây)',
     4, 3.0, 1.6, 'speed:300:0'),
    ('mut_gung', 'Mứt gừng', 'GOLD', 'Gừng thái mỏng sên đường, ấm bụng ngày rét',
     'Ăn: gỡ Chậm chạp, Chống lửa nhẹ (10 giây)', 3, 3.0, 1.6, 'fire_resistance:200:0'),
    ('mut_bi', 'Mứt bí', 'GREEN', 'Thanh mứt bí phủ đường trắng, lõi xanh ngọc',
     'Ăn: Hồi máu nhẹ (3 giây)', 3, 2.0, 1.6, 'regeneration:60:0'),
    ('mut_sen', 'Mứt sen', 'YELLOW', 'Hạt sen sên đường, bùi và ngọt dịu',
     'Ăn: Hồi máu I (10 giây)', 3, 3.0, 1.6, 'regeneration:200:0'),
    ('banh_com', 'Bánh cốm', 'GREEN', 'Cốm xanh gói nhân đậu xanh, buộc lạt đỏ',
     'Ăn: May mắn (45 giây)', 5, 4.0, 1.6, 'luck:900:0'),
]

# Cong thuc: id -> (loai, nguyen lieu, so luong ra)
RECIPES = {
    'mut_dua': ('crafting_shapeless', ['#vn4:duong', '#vn4:duong', '#vn4:sua', 'minecraft:sweet_berries'], 3),
    'mut_gung': ('crafting_shapeless', ['#vn4:gung', '#vn4:gung', '#vn4:duong', '#vn4:duong'], 3),
    'mut_bi': ('crafting_shapeless', ['#vn4:bi_dao', '#vn4:bi_dao', '#vn4:duong', 'minecraft:bone_meal'], 3),
    'mut_sen': ('crafting_shapeless', ['#vn4:hat_sen', '#vn4:hat_sen', '#vn4:duong'], 3),
    'banh_com': ('crafting_shapeless', ['vn4:com_xanh', 'vn4:dau_xanh', 'minecraft:red_dye'], 2),
}

# Tag nguyen lieu: ten -> (cac id co san, cac id mod khac required=false)
TAGS = {
    'duong': (['minecraft:sugar'], []),
    'sua': (['minecraft:milk_bucket'], ['farmersdelight:milk_bottle', '#c:drinks/milk']),
    'gung': (['minecraft:carrot'], []),
    'bi_dao': (['minecraft:pumpkin'], ['farmersdelight:pumpkin_slice']),
    'hat_sen': (['minecraft:pumpkin_seeds'], []),
}


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d, indent=1, nl=True):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, indent=indent, ensure_ascii=False) + ('\n' if nl else ''))


def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)


def jstr(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def add_defs():
    p = os.path.join(JAVA, 'ItemData.java')
    s = rd(p)
    marker = '\n    };\n\n    static final String[] RAW'
    assert marker in s, 'khong thay cuoi LIST'
    new = []
    for (i, name, col, lore1, lore2, nut, sat, secs, eff) in ITEMS:
        if 'new Def("%s"' % i in s:
            continue
        new.append('        new Def(%s, %s, %s, new String[]{%s, %s}, 1, %d, %sf, false, %sf, "eat", %s, false, 0, false, "")'
                   % (jstr(i), jstr(name), jstr(col), jstr(lore1), jstr(lore2), nut, sat, secs, jstr(eff)))
    if new:
        s = s.replace(marker, ',\n' + ',\n'.join(new) + marker)
        wr(p, s)
    return len(new)


def bbox(i):
    m = jread(os.path.join(RES, 'assets/vn4/models/block/%s_dat.json' % i))
    xs, ys, zs = [], [], []
    for e in m['elements']:
        xs += [e['from'][0], e['to'][0]]
        ys += [e['from'][1], e['to'][1]]
        zs += [e['from'][2], e['to'][2]]
    return (round(min(xs), 3), 0.0, round(min(zs), 3), round(max(xs), 3), round(max(ys), 3), round(max(zs), 3))


def add_decor():
    p = os.path.join(JAVA, 'Decor.java')
    s = rd(p)
    n = 0
    for it in ITEMS:
        i = it[0]
        if '"%s_dat"' % i in s:
            continue
        b = bbox(i)
        ent = '        new Entry("%s_dat", %s, %s, %s, %s, %s, %s)' % ((i,) + tuple(repr(float(v)) for v in b))
        # them vao cuoi LIST
        m = re.search(r'\)\n    \};\n\n    private Decor', s)
        assert m, 'khong thay cuoi Decor.LIST'
        s = s[:m.start() + 1] + ',\n' + ent + s[m.start() + 1:]
        n += 1
    if n:
        wr(p, s)
    return n


def item_json(i):
    d2 = 'vn4:item/%s_2d' % i
    d3 = 'vn4:item/%s' % i
    return {"model": {"type": "minecraft:select", "property": "minecraft:display_context",
                      "cases": [{"when": "gui", "model": {"type": "minecraft:model", "model": d2}}],
                      "fallback": {"type": "minecraft:model", "model": d3}}}


def add_assets():
    for it in ITEMS:
        i = it[0]
        jwrite(os.path.join(RES, 'assets/vn4/items/%s.json' % i), item_json(i))
        jwrite(os.path.join(RES, 'assets/vn4/items/%s_dat.json' % i), item_json(i))
        jwrite(os.path.join(RES, 'assets/vn4/models/item/%s_2d.json' % i),
               {"parent": "minecraft:item/generated", "textures": {"layer0": "vn4:item/icon/%s" % i}})


def add_lang():
    for f in ('vi_vn.json', 'en_us.json'):
        p = os.path.join(RES, 'assets/vn4/lang', f)
        d = jread(p)
        for it in ITEMS:
            d['item.vn4.%s' % it[0]] = it[1]
            d['block.vn4.%s_dat' % it[0]] = it[1] + ' (bày)'
        jwrite(p, d)


def add_recipes():
    for it in ITEMS:
        i = it[0]
        t, ing, cnt = RECIPES[i]
        jwrite(os.path.join(RES, 'data/vn4/recipe/%s.json' % i),
               {"type": "minecraft:" + t.split(':')[-1], "category": "misc", "ingredients": ing,
                "result": {"id": "vn4:" + i, "count": cnt}})
        jwrite(os.path.join(RES, 'data/vn4/recipe/%s_dat.json' % i),
               {"type": "minecraft:crafting_shapeless", "category": "misc",
                "ingredients": ["vn4:" + i, "minecraft:bowl"],
                "result": {"id": "vn4:%s_dat" % i, "count": 1}})


def add_lists():
    p = os.path.join(RES, 'data/vn4/advancement/recipes.json')
    d = jread(p)
    lst = d['rewards']['recipes']
    for it in ITEMS:
        for r in ('vn4:' + it[0], 'vn4:%s_dat' % it[0]):
            if r not in lst:
                lst.append(r)
    jwrite(p, d)
    p = os.path.join(RES, 'data/vn4/tags/block/decor.json')
    d = jread(p)
    for it in ITEMS:
        v = 'vn4:%s_dat' % it[0]
        if v not in d['values']:
            d['values'].append(v)
    jwrite(p, d)


def add_loot():
    for it in ITEMS:
        b = it[0] + '_dat'
        p = os.path.join(RES, 'data/vn4/loot_table/blocks/%s.json' % b)
        jwrite(p, {"type": "minecraft:block", "pools": [{"rolls": 1, "bonus_rolls": 0,
                   "conditions": [{"condition": "minecraft:survives_explosion"}],
                   "entries": [{"type": "minecraft:item", "name": "vn4:" + b}]}],
                   "random_sequence": "vn4:blocks/" + b})


def fix_parent():
    for it in ITEMS:
        p = os.path.join(RES, 'assets/vn4/models/block/%s_dat.json' % it[0])
        m = jread(p)
        if m.get('parent') == 'block/block':
            m['parent'] = 'minecraft:block/block'
            jwrite(p, m)


def add_tags():
    for name, (have, opt) in TAGS.items():
        p = os.path.join(RES, 'data/vn4/tags/item/%s.json' % name)
        vals = list(have) + [{"id": o, "required": False} for o in opt]
        jwrite(p, {"replace": False, "values": vals}, indent=2, nl=False)


CANDY_JAVA = '''package vn.vietnam4;

import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;

/** Hiệu ứng phụ của bánh kẹo, mứt (ngoài danh sách hiệu ứng trong ItemData). */
final class Candy {
    private Candy() {}

    /** Gọi sau khi ăn món (cầm trên tay hoặc ăn từng phần món đặt bàn). */
    static void extra(LivingEntity e, String dishId) {
        if (dishId.equals("mut_gung") && !e.level().isClientSide()) {
            e.removeEffect(MobEffects.SLOWNESS);
        }
    }
}
'''


def patch_java():
    wr(os.path.join(JAVA, 'Candy.java'), CANDY_JAVA)
    p = os.path.join(JAVA, 'ViItems.java')
    s = rd(p)
    if 'case "luck"' not in s:
        s = s.replace('            case "resistance" -> MobEffects.RESISTANCE;\n',
                      '            case "resistance" -> MobEffects.RESISTANCE;\n'
                      '            case "fire_resistance" -> MobEffects.FIRE_RESISTANCE;\n'
                      '            case "luck" -> MobEffects.LUCK;\n')
        assert 'case "luck"' in s
        wr(p, s)
    p = os.path.join(JAVA, 'DishItem.java')
    s = rd(p)
    if 'Candy.extra' not in s:
        old = '        return super.finishUsingItem(stack, level, entity);\n'
        assert old in s
        s = s.replace(old, '        ItemStack rest = super.finishUsingItem(stack, level, entity);\n'
                           '        Candy.extra(entity, dishId);\n'
                           '        return rest;\n')
        wr(p, s)
    p = os.path.join(JAVA, 'FoodDatBlock.java')
    s = rd(p)
    if 'Candy.extra' not in s:
        old = '            ViItems.applyEffects(sp, d.effects());\n        }\n'
        assert old in s
        s = s.replace(old, old + '        Candy.extra(sp, dishId);\n', 1)
        wr(p, s)


if __name__ == '__main__':
    print('defs +%d, decor +%d' % (add_defs(), add_decor()))
    add_assets()
    add_lang()
    add_recipes()
    add_loot()
    fix_parent()
    add_lists()
    add_tags()
    patch_java()
    print('xong')
