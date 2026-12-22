#!/usr/bin/env python3
"""Dang ky Luot 2 banh keo (keo_lac, keo_me_xung, banh_dau_xanh, hat_dua, hat_huong_duong). Idempotent.
Dung lai cac ham cua candy.py; mo hinh khoi + texture da dung trong Blockbench."""
import json
import os
import re

import candy
import furn

candy.ITEMS = [
    ('keo_lac', 'Kẹo lạc', 'GOLD', 'Lạc rang đóng thanh giòn tan, thơm mùi mạch nha', 'Ăn kèm trà nóng càng ngon',
     6, 5.0, 1.6, ''),
    ('keo_me_xung', 'Kẹo mè xửng', 'YELLOW', 'Đặc sản Huế dẻo thơm phủ mè', 'Ăn khi trà nóng: combo kéo dài gấp đôi',
     4, 3.0, 1.6, ''),
    ('banh_dau_xanh', 'Bánh đậu xanh', 'YELLOW', 'Đậu xanh mịn tan trong miệng, đặc sản Hải Dương',
     'Ăn khi trà nóng: Đào nhanh (60 giây)', 4, 3.0, 1.6, ''),
    ('hat_dua', 'Hạt dưa', 'RED', 'Cắn hạt dưa đỏ, câu chuyện ngày Tết thêm rôm rả', 'Ăn rất nhanh', 1, 0.5, 0.5, ''),
    ('hat_huong_duong', 'Hạt hướng dương', 'GRAY', 'Hạt hướng dương rang thơm', 'Ăn rất nhanh', 1, 0.5, 0.5, ''),
]
candy.RECIPES = {
    'keo_lac': ('crafting_shapeless', ['#vn4:duong', '#vn4:duong', 'minecraft:cocoa_beans', 'minecraft:wheat_seeds'], 3),
    'keo_me_xung': ('crafting_shapeless', ['#vn4:duong', 'minecraft:honey_bottle', 'minecraft:wheat_seeds',
                                           'minecraft:wheat_seeds'], 3),
    'banh_dau_xanh': ('crafting_shapeless', ['vn4:dau_xanh', 'vn4:dau_xanh', '#vn4:duong', 'minecraft:paper'], 4),
    'hat_dua': ('crafting_shapeless', ['minecraft:melon_seeds', 'minecraft:melon_seeds', 'minecraft:charcoal'], 4),
    'hat_huong_duong': ('crafting_shapeless', ['minecraft:sunflower', 'minecraft:charcoal'], 6),
}
ALWAYS = {'hat_dua', 'hat_huong_duong'}
RES = candy.RES
SC, TY, TZ = 1.4, 0.2, 0.0  # cung ti le cam tay nhu banh com va mut


def add_hand_models():
    base = candy.jread(os.path.join(RES, 'assets/vn4/models/item/banh_com.json'))

    def inv(v):
        return [round(8 + (v[0] - 8) / SC, 4), round(8 + (v[1] - 8 - TY * 16) / SC, 4),
                round(8 + (v[2] - 8 - TZ * 16) / SC, 4)]

    for it in candy.ITEMS:
        i = it[0]
        blk = candy.jread(os.path.join(RES, 'assets/vn4/models/block/%s_dat.json' % i))
        els = []
        for e in blk['elements']:
            e = json.loads(json.dumps(e))
            e['from'], e['to'] = inv(e['from']), inv(e['to'])
            if 'rotation' in e:
                e['rotation']['origin'] = inv(e['rotation']['origin'])
            els.append(e)
        candy.jwrite(os.path.join(RES, 'assets/vn4/models/item/%s.json' % i),
                     {"parent": base['parent'], "textures": blk['textures'], "elements": els, "display": base['display']})
        furn.icon_of(blk).save(os.path.join(RES, 'assets/vn4/textures/item/icon/%s.png' % i))


def seeds_always():
    p = os.path.join(candy.JAVA, 'ItemData.java')
    s = candy.rd(p)
    for i in ALWAYS:
        s = re.sub(r'(new Def\("%s", [^\n]*?\}, 1, \d+, [\d.]+f, )false' % i, r'\1true', s)
    candy.wr(p, s)


if __name__ == '__main__':
    add_hand_models()
    print('defs +%d, decor +%d' % (candy.add_defs(), candy.add_decor()))
    seeds_always()
    for it in candy.ITEMS:
        i = it[0]
        for n in (i, i + '_dat'):
            candy.jwrite(os.path.join(RES, 'assets/vn4/items/%s.json' % n), candy.item_json(i))
        candy.jwrite(os.path.join(RES, 'assets/vn4/models/item/%s_2d.json' % i),
                     {"parent": "minecraft:item/generated", "textures": {"layer0": "vn4:item/icon/%s" % i}})
    candy.add_lang()
    candy.add_recipes()
    candy.add_loot()
    candy.add_lists()
    print('xong')
