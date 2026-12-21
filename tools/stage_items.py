#!/usr/bin/env python3
"""Nac an 3D cam tay cho banh keo / mut (idempotent): sinh models/item/X_b1.json, X_b2.json (mo hinh 3D vơi dan,
lay phan tu *_dat_b1/_b2 do d8dat sinh ra, giu nguyen display cua mo hinh cam tay) va ghi lai items/X.json:
  - o tui do, tren dat, khung tranh (gui) : icon 2D phang 16x16 giu nguyen
  - cam tren tay : mo hinh 3D, vơi 1/3 o nua thoi gian an, vơi 2/3 o 2/3 thoi gian an
Cach tinh nhu cac mon an: use_duration * scale (scale = 1 / thoi gian an tinh bang tick)."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'src/main/resources/assets/vn4')
CANDY = {'mut_dua': 1.6, 'mut_gung': 1.6, 'mut_bi': 1.6, 'mut_sen': 1.6, 'banh_com': 1.6}


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def m(model):
    return {"type": "minecraft:model", "model": model}


def item_def(i, secs):
    scale = round(1.0 / (secs * 20.0), 6)
    hand = {"type": "minecraft:condition", "property": "minecraft:using_item",
            "on_true": {"type": "minecraft:range_dispatch", "property": "minecraft:use_duration", "scale": scale,
                        "entries": [{"threshold": 0.34, "model": m('vn4:item/%s_b1' % i)},
                                    {"threshold": 0.67, "model": m('vn4:item/%s_b2' % i)}],
                        "fallback": m('vn4:item/' + i)},
            "on_false": m('vn4:item/' + i)}
    return {"model": {"type": "minecraft:select", "property": "minecraft:display_context",
                      "cases": [{"when": "gui", "model": m('vn4:item/%s_2d' % i)}],
                      "fallback": hand}}


def main():
    for i, secs in CANDY.items():
        base = jread(os.path.join(A, 'models/item/%s.json' % i))
        for k in (1, 2):
            st = jread(os.path.join(A, 'models/block/%s_dat_b%d.json' % (i, k)))
            out = {"parent": base.get('parent', 'minecraft:block/block'), "textures": st['textures'],
                   "elements": st['elements'], "display": base['display']}
            jwrite(os.path.join(A, 'models/item/%s_b%d.json' % (i, k)), out)
        jwrite(os.path.join(A, 'items/%s.json' % i), item_def(i, secs))
        print(i, 'phan con lai:', len(base['elements']), '->', [len(jread(os.path.join(A, 'models/item/%s_b%d.json' % (i, k)))['elements']) for k in (1, 2)])


main()
