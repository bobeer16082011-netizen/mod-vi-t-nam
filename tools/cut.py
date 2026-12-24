#!/usr/bin/env python3
"""Cat banh chung, gio cha, thit dong lam 4 tren thot (tuong thich mem):
 - cong thuc farmersdelight:cutting va kaleidoscope_cookery:chopping_board (chi nap khi co mod)
 - mo hinh cat dan 0..4 cho thot cua Kaleidoscope Cookery (mat tren thot y=0, tam x=9 z=8)
"""
import json
import os

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources')
MODELS = os.path.join(RES, 'assets', 'vn4', 'models', 'item', 'chopping_board')
RECIPES = os.path.join(RES, 'data', 'vn4', 'recipe')
CX, CZ = 9.0, 8.0


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def r(v):
    return round(v + 0.0, 3)


def cube(lo, hi, faces):
    return {'from': [r(v) for v in lo], 'to': [r(v) for v in hi], 'faces': faces}


def sub(uv, a0, a1, b0, b1):
    """Phan [a0, a1] x [b0, b1] (ti le 0..1) cua o uv."""
    u0, v0, u1, v1 = uv
    return [r(u0 + (u1 - u0) * a0), r(v0 + (v1 - v0) * b0), r(u0 + (u1 - u0) * a1), r(v0 + (v1 - v0) * b1)]


def piece(rect, whole, off, h, top, side, cut, y0=0.0):
    """Mot mieng cua khoi `whole`=(x0,z0,x1,z1): mat ngoai lay vo, mat cat (nam trong khoi) lay ruot."""
    x0, z0, x1, z1 = rect
    X0, Z0, X1, Z1 = whole
    ax0, ax1 = (x0 - X0) / (X1 - X0), (x1 - X0) / (X1 - X0)
    az0, az1 = (z0 - Z0) / (Z1 - Z0), (z1 - Z0) / (Z1 - Z0)
    faces = {'up': {'uv': sub(top, ax0, ax1, az0, az1), 'texture': '#o'},
             'down': {'uv': sub(top, ax0, ax1, az0, az1), 'texture': '#o'}}
    for name, outer, a0, a1 in (('west', x0 == X0, az0, az1), ('east', x1 == X1, 1 - az1, 1 - az0),
                                ('north', z0 == Z0, 1 - ax1, 1 - ax0), ('south', z1 == Z1, ax0, ax1)):
        faces[name] = {'uv': sub(side if outer else cut, a0, a1, 0, 1), 'texture': '#o' if outer else '#in'}
    dx, dz = off
    return cube((x0 + dx, y0, z0 + dz), (x1 + dx, y0 + h, z1 + dz), faces)


def quarters(n, half, h, top, side, deco):
    """Khoi vuong cat 2x2: 1 = doi, 2 = them nua trai, 3 = du 4 mieng, 4 = tach rong ra."""
    X0, X1, Z0, Z1 = CX - half, CX + half, CZ - half, CZ + half
    whole = (X0, Z0, X1, Z1)
    cut = [0, 0, 16, 16]
    g = 0.0 if n == 0 else (0.35 if n < 4 else 0.8)
    if n == 0:
        parts = [(whole, (0, 0))]
    else:
        parts = []
        for side_x, xr, split in ((-1, (X0, CX), n >= 2), (1, (CX, X1), n >= 3)):
            if split:
                for side_z, zr in ((-1, (Z0, CZ)), (1, (CZ, Z1))):
                    parts.append(((xr[0], zr[0], xr[1], zr[1]), (side_x * g, side_z * g)))
            else:
                parts.append(((xr[0], Z0, xr[1], Z1), (side_x * g, 0)))
    els = []
    for rect, off in parts:
        els.append(piece(rect, whole, off, h, top, side, cut))
        els += deco(rect, off, h)
    return els


def ties(rect, off, h):
    """Lat tre buoc banh chung: hai soi moi chieu, cat theo mieng."""
    x0, z0, x1, z1 = rect
    dx, dz = off
    out = []
    uv = [11.0, 11.75, 12.25, 12.25]
    for c in (CX - 1.7, CX + 1.3):
        if x0 <= c and c + 0.4 <= x1:
            out.append(cube((c + dx, h, z0 + dz), (c + 0.4 + dx, h + 0.22, z1 + dz),
                            {f: {'uv': uv, 'texture': '#o'} for f in ('up', 'north', 'south', 'east', 'west')}))
    for c in (CZ - 1.7, CZ + 1.3):
        if z0 <= c and c + 0.4 <= z1:
            out.append(cube((x0 + dx, h, c + dz), (x1 + dx, h + 0.2, c + 0.4 + dz),
                            {f: {'uv': uv, 'texture': '#o'} for f in ('up', 'north', 'south', 'east', 'west')}))
    return out


def carrots(rect, off, h):
    """Hoa ca rot tren thit dong: moi phan tu mot bong."""
    x0, z0, x1, z1 = rect
    dx, dz = off
    out = []
    for cx in (CX - 1.8, CX + 1.8):
        for cz in (CZ - 1.8, CZ + 1.8):
            if x0 <= cx <= x1 and z0 <= cz <= z1:
                out.append(cube((cx - 0.5 + dx, h, cz - 0.5 + dz), (cx + 0.5 + dx, h + 0.25, cz + 0.5 + dz),
                                {f: {'uv': [15.0, 8.0, 15.5, 8.5], 'texture': '#o'}
                                 for f in ('up', 'north', 'south', 'east', 'west')}))
    return out


def roll(n):
    """Khoanh gio goi la chuoi, cat thanh 4 khoanh tu trai sang."""
    X0, X1 = CX - 4.6, CX + 4.6
    w = (X1 - X0) / 4.0
    leaf = [0.0, 0.0, 7.25, 6.0]
    gaps = [0.0, 0.0, 0.0, 0.0]
    for i in range(min(n, 3)):
        for k in range(4):
            gaps[k] += -0.3 if k <= i else 0.3
    if n == 4:
        gaps = [-1.5, -0.5, 0.5, 1.5]
    if n == 0:
        slices = [(X0, X1, 0.0)]
    else:
        slices = []
        cuts = min(n, 3)
        for i in range(cuts):
            slices.append((X0 + i * w, X0 + (i + 1) * w, gaps[i]))
        slices.append((X0 + cuts * w, X1, gaps[cuts]))
    els = []
    # tiet dien bat giac: hai khoi long vao nhau, lech 0.02 de khong trung mat
    for x0, x1, dx in slices:
        a0, a1 = (x0 - X0) / (X1 - X0), (x1 - X0) / (X1 - X0)
        for (y0, y1, z0, z1, e) in ((0.5, 3.5, CZ - 2.2, CZ + 2.2, 0.0), (0.0, 4.0, CZ - 1.5, CZ + 1.5, 0.02)):
            faces = {f: {'uv': sub(leaf, a0, a1, 0, 1), 'texture': '#o'} for f in ('up', 'down', 'north', 'south')}
            for name, inner in (('west', x0 > X0 + 0.01), ('east', x1 < X1 - 0.01)):
                if inner:
                    faces[name] = {'uv': [1, 1, 15, 15], 'texture': '#in'}
                else:
                    faces[name] = {'uv': sub(leaf, 0, 0.5, 0, 0.5), 'texture': '#o'}
            els.append(cube((x0 + dx + e, y0, z0), (x1 + dx - e, y1, z1), faces))
    return els


def main():
    top_chung, side_chung = [0.0, 0.0, 4.25, 5.0], [0.0, 5.0, 4.25, 7.25]
    foods = {
        'banh_chung': ('ruot_chung', lambda n: quarters(n, 3.75, 3.4, top_chung, side_chung, ties)),
        'gio_cha': ('ruot_gio', roll),
        'thit_dong': ('ruot_dong', lambda n: quarters(n, 3.6, 3.0, [2, 2, 14, 14], [2, 4, 14, 12], carrots)),
    }
    for food, (inside, build) in foods.items():
        outer = 'vn4:block/m/' + ('ruot_dong' if food == 'thit_dong' else food + '_dat')
        for n in range(5):
            els = build(n)
            if food == 'thit_dong':
                # hoa ca rot lay mau tu tam hoa van mon
                for e in els:
                    if e['to'][1] - e['from'][1] < 0.3:
                        for face in e['faces'].values():
                            face['texture'] = '#c'
            textures = {'o': outer, 'in': 'vn4:block/m/' + inside, 'particle': 'vn4:block/m/' + inside}
            if food == 'thit_dong':
                textures['c'] = 'vn4:block/m/thit_dong_dat'
            dump(os.path.join(MODELS, food, '%d.json' % n), {'textures': textures, 'elements': els})
        result = 'vn4:%s_mieng' % food
        dump(os.path.join(RECIPES, food + '_cutting.json'), {
            'fabric:load_conditions': [{'condition': 'fabric:all_mods_loaded', 'values': ['farmersdelight']}],
            'type': 'farmersdelight:cutting',
            'ingredients': ['vn4:' + food],
            'result': [{'item': {'count': 4, 'id': result}}],
            'tool': '#c:tools/knife'})
        dump(os.path.join(RECIPES, food + '_chopping_board.json'), {
            'fabric:load_conditions': [{'condition': 'fabric:all_mods_loaded', 'values': ['kaleidoscope_cookery']}],
            'type': 'kaleidoscope_cookery:chopping_board',
            'cut_count': 4,
            'ingredient': 'vn4:' + food,
            'model_id': 'vn4:' + food,
            'result': {'count': 4, 'id': result}})


if __name__ == '__main__':
    main()
