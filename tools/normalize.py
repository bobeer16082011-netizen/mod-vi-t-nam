#!/usr/bin/env python3
"""Chuan hoa kich co khoi do da dat: day y = 0, mon / gio / mam vua mot o, do nho gon lai.

Chi thu nho (khong phong to) va dua day ve 0 nen chay lai nhieu lan khong doi. UV giu nguyen.
tools/scale.json ghi he so da ap (k, dy) de d8dat / stage_items tinh nac an tren kich co goc.
"""
import copy
import glob
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'src', 'main', 'resources', 'assets', 'vn4')
BLOCK = os.path.join(ASSETS, 'models', 'block')
SCALE = os.path.join(HERE, 'scale.json')

EXEMPT = {'mut_tet_dat', 'mut_dua_dat', 'mut_gung_dat', 'mut_bi_dat', 'mut_sen_dat'}
# ten -> (be ngang toi da, cao toi da); do nho 4..8, do vua 8..12
FIXED = {'mam_ngu_qua': (12.0, 14.0), 'ro_tre': (12.0, 14.0), 'am_chen': (8.0, 8.0), 'bat_dua': (8.0, 8.0),
         'goi_dem': (12.0, 8.0), 'chau_cay': (12.0, 16.2)}
FOOD = (12.0, 14.0)
# mat ban: keo cao (chi theo y) de mat o giua trung mot nac DROP cua mon (14.5 / 10.7 / 8)
SURFACE = {'ban_tre': ('nan0', 14.5), 'ban_tra': ('mat_son', 10.7), 'phan_go': ('chieu', 8.0), 'choung_tre': ('nan1', 8.0)}


def bounds(model):
    lo, hi = [99.0] * 3, [-99.0] * 3
    for e in model.get('elements', []):
        f, t, r = e['from'], e['to'], e.get('rotation')
        pts = [(x, y, z) for x in (f[0], t[0]) for y in (f[1], t[1]) for z in (f[2], t[2])]
        if r and r.get('angle'):
            a = math.radians(r['angle'])
            c, s = math.cos(a), math.sin(a)
            o = r['origin']
            turned = []
            for p in pts:
                dx, dy, dz = p[0] - o[0], p[1] - o[1], p[2] - o[2]
                if r['axis'] == 'y':
                    dx, dz = dx * c + dz * s, -dx * s + dz * c
                elif r['axis'] == 'x':
                    dy, dz = dy * c - dz * s, dy * s + dz * c
                else:
                    dx, dy = dx * c - dy * s, dx * s + dy * c
                turned.append((dx + o[0], dy + o[1], dz + o[2]))
            pts = turned
        for p in pts:
            for i in range(3):
                lo[i], hi[i] = min(lo[i], p[i]), max(hi[i], p[i])
    return lo, hi


def _each(model, fn):
    m = copy.deepcopy(model)
    for e in m.get('elements', []):
        e['from'] = fn(e['from'])
        e['to'] = fn(e['to'])
        r = e.get('rotation')
        if r and 'origin' in r:
            r['origin'] = fn(r['origin'])
    return m


def fit(model, rec):
    """Kich co goc -> kich co trong game."""
    if not rec:
        return model
    k, ky, dy = rec['k'], rec.get('ky', rec['k']), rec['dy']
    return _each(model, lambda p: [round(8 + (p[0] - 8) * k, 4), round((p[1] - dy) * ky, 4), round(8 + (p[2] - 8) * k, 4)])


def unfit(model, rec):
    """Kich co trong game -> kich co goc (de tinh nac an)."""
    if not rec:
        return model
    k, ky, dy = rec['k'], rec.get('ky', rec['k']), rec['dy']
    return _each(model, lambda p: [round(8 + (p[0] - 8) / k, 3), round(p[1] / ky + dy, 3), round(8 + (p[2] - 8) / k, 3)])


def load_scale():
    if os.path.exists(SCALE):
        with open(SCALE, encoding='utf-8') as f:
            return json.load(f)
    return {}


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def apply(name, scales, factor=None, keep_height=False):
    path = os.path.join(BLOCK, name + '.json')
    model = jread(path)
    if 'elements' not in model:
        return
    lo, hi = bounds(model)
    if factor is None:
        wide, tall = FIXED.get(name, FOOD if name.endswith('_dat') else (16.0, 16.5))
        factor = min(1.0, wide / max(hi[0] - lo[0], hi[2] - lo[2]), tall / (hi[1] - lo[1]))
    if factor > 0.999 and abs(lo[1]) < 0.004:
        return
    factor = 1.0 if factor > 0.999 else factor
    old = scales.get(name, {'k': 1.0, 'dy': 0.0})
    old_ky = old.get('ky', old['k'])
    step = {'k': factor, 'ky': 1.0 if keep_height else factor, 'dy': lo[1]}
    jwrite(path, fit(model, step))
    rec = {'k': round(old['k'] * factor, 6), 'dy': round(old['dy'] + lo[1] / old_ky, 6)}
    if keep_height:
        rec['ky'] = round(old_ky, 6)
    scales[name] = rec


def main():
    scales = load_scale()
    names = [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(BLOCK, '*.json')))]
    for n in names:
        food = n.endswith('_dat') and n not in EXEMPT and n not in ('noi_dat', 'co_dat')
        if food or n in FIXED:
            apply(n, scales)
    # noi nau va cac trang thai soi / chin: cung mot he so de noi khong doi co
    pots = [n for n in names if n == 'noi_nau' or re.match(r'noi_nau_(soi|xong)_', n)]
    widest = 0.0
    for n in pots:
        lo, hi = bounds(jread(os.path.join(BLOCK, n + '.json')))
        widest = max(widest, hi[0] - lo[0], hi[2] - lo[2])
    if widest > 16.01:
        for n in pots:
            apply(n, scales, factor=16.0 / widest)
    # mam com: chi thu be ngang, giu chieu cao de mon dat len khit
    lo, hi = bounds(jread(os.path.join(BLOCK, 'mam_com.json')))
    wide = max(hi[0] - lo[0], hi[2] - lo[2])
    if wide > 16.01:
        apply('mam_com', scales, factor=16.0 / wide, keep_height=True)
    for n, (elem, top) in SURFACE.items():
        path = os.path.join(BLOCK, n + '.json')
        model = jread(path)
        now = next(e['to'][1] for e in model['elements'] if e.get('name') == elem)
        ky = top / now
        if abs(ky - 1) > 0.001:
            jwrite(path, fit(model, {'k': 1.0, 'ky': ky, 'dy': 0.0}))
            old = scales.get(n, {'k': 1.0, 'dy': 0.0})
            scales[n] = {'k': old['k'], 'ky': round(old.get('ky', old['k']) * ky, 6), 'dy': old['dy']}
    jwrite(SCALE, dict(sorted(scales.items())))
    print('da chinh', len(scales))


if __name__ == '__main__':
    main()
