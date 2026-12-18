"""Dot 7: lua = texture co san cua game (minecraft:block/fire_0), khong tu ve.
Thay 2 mat phang 'lua*' tu ve trong 26 noi_nau_soi_* bang 4 mat phang lua vanilla, them lua cho cui_chay / cui_chay2.
Idempotent: xoa cac khoi lua cu (ten bat dau bang 'lua' hoac 'fire_') roi them lai.  python3 tools/d7fire.py"""
import glob
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'vn4', 'models')
FACE = {'uv': [0, 0, 16, 16], 'texture': '#fire'}


def plane(name, x0, x1, y0, y1, z0, z1, faces, rot=None):
    e = {'name': name, 'from': [x0, y0, z0], 'to': [x1, y1, z1], 'shade': False,
         'faces': {f: dict(FACE) for f in faces}}
    if rot:
        e['rotation'] = {'origin': [8, y0, 8], 'axis': 'y', 'angle': rot}
    return e


def fire(x0, x1, y0, y1):
    w = (x1 - x0) / 2.0
    d0, d1 = 8 - w * 0.85, 8 + w * 0.85
    return [plane('fire_a', x0, x1, y0, y1, 8, 8, ['north', 'south']),
            plane('fire_b', 8, 8, y0, y1, x0, x1, ['east', 'west']),
            plane('fire_c', d0, d1, y0, y1, 8, 8, ['north', 'south'], 45),
            plane('fire_d', d0, d1, y0, y1, 8, 8, ['north', 'south'], -45)]


def apply(path, box):
    m = json.load(open(path, encoding='utf-8'))
    if 'elements' not in m:
        return
    m['elements'] = [e for e in m['elements'] if not (e.get('name', '').startswith('lua') or e.get('name', '').startswith('fire_'))]
    m['elements'] += fire(*box)
    m['textures']['fire'] = 'minecraft:block/fire_0'
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    n = 0
    for kind in ('block', 'item'):
        for p in sorted(glob.glob(os.path.join(ROOT, kind, 'noi_nau_soi_*.json'))):
            apply(p, (3.0, 13.0, 1.7, 8.0))
            n += 1
        for name, box in (('cui_chay', (3.0, 13.0, 6.4, 13.0)), ('cui_chay2', (1.8, 14.2, 6.4, 15.4)), ('den_dau', (5.4, 10.6, 2.8, 7.6))):
            p = os.path.join(ROOT, kind, name + '.json')
            if os.path.exists(p):
                apply(p, box)
                n += 1
    print('da them lua vanilla vao', n, 'mo hinh')


main()
