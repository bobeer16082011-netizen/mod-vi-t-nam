#!/usr/bin/env python3
"""Dua banh chung song va banh trong noi nau ve dung mau cua mo hinh banh chung moi (idempotent)."""
import colorsys
import json
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import furn  # noqa: E402

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/main/resources/assets/vn4')


def path(*a):
    return os.path.join(A, *a)


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def raw_texture():
    """La dong tuoi chua luoc: xanh non, sang hon; lat giu nguyen."""
    im = Image.open(path('textures/block/m/banh_chung_dat.png')).convert('RGBA')
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if a and 0.2 < h < 0.5 and s > 0.2:
                r2, g2, b2 = colorsys.hsv_to_rgb(h - 0.11, min(1.0, s * 0.95), min(1.0, v * 1.3 + 0.08))
                px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    im.save(path('textures/block/m/banh_chung_song.png'))


def raw_item():
    full = jread(path('models/item/banh_chung.json'))
    tex = 'vn4:block/m/banh_chung_song'
    model = {"parent": full.get('parent', 'minecraft:block/block'), "textures": {"0": tex, "particle": tex},
             "elements": full['elements'], "display": full['display']}
    jwrite(path('models/item/banh_chung_song.json'), model)
    furn.icon_of(model).save(path('textures/item/icon/banh_chung_song.png'))
    old = path('textures/item/banh_chung_song.png')
    if os.path.exists(old):
        os.remove(old)


def pot(rel):
    """Hai chiec banh trong noi: than banh va lat lay mau tu texture banh chung moi."""
    p = path('models', rel + '.json')
    m = jread(p)
    els = m['elements']
    if 'soi' in rel:
        cakes = [e for e in els if e.get('name', '').startswith('f_ladong')]
        ties = [e for e in els if e.get('name', '').startswith('f_lat')]
    else:
        cakes, ties = [els[28], els[31]], [els[29], els[30], els[32], els[33]]
    assert len(cakes) == 2 and len(ties) == 4, rel
    m['textures']['bc'] = 'vn4:item/mix_banh_chung_dat' if rel.startswith('item/') else 'vn4:block/m/banh_chung_dat'
    for e in cakes:
        for face, fd in e['faces'].items():
            fd['uv'] = [0.0, 0.0, 4.25, 5.0] if face in ('up', 'down') else [4.25, 5.0, 8.5, 7.25]
            fd['texture'] = '#bc'
    for e in ties:
        for fd in e['faces'].values():
            fd['uv'] = [8.0, 11.75, 9.5, 12.25]
            fd['texture'] = '#bc'
    jwrite(p, m)


if __name__ == '__main__':
    raw_texture()
    raw_item()
    for rel in ('block/noi_nau_soi_banh_chung', 'item/noi_nau_soi_banh_chung',
                'block/noi_nau_xong_banh_chung', 'item/noi_nau_xong_banh_chung'):
        pot(rel)
    print('xong')
