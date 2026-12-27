#!/usr/bin/env python3
"""Mục 3: lắp mô hình Blockbench (tools/bb/m3) vào mod, nối bàn tre, bàn thờ 2 ô, trống to, xoá 3 tủ kệ."""
import copy, glob, json, os, re, shutil

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = R + '/src/main/resources/assets/vn4'
D = R + '/src/main/resources/data/vn4'
S = R + '/tools/bb/m3'
GONE = ['ke_sach', 'tu_go', 'tu_thap']


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def save(p, o):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        f.write('\n')


def block(name, o):
    save(f'{A}/models/block/{name}.json', o)


def bb(name):
    """Mô hình Blockbench: ảnh cùng tên nằm ở textures/block/m3."""
    m = load(f'{S}/{name}.json')
    os.makedirs(A + '/textures/block/m3', exist_ok=True)
    tex = next((t for t in ('ban_tre', 'choung_tre', 'phan_go') if name.startswith(t + '_')), name)  # các mảnh dùng chung ảnh
    if not os.path.exists(f'{S}/{tex}.png'):
        tex = 'noithat'
    shutil.copy(f'{S}/{tex}.png', f'{A}/textures/block/m3/{tex}.png')
    t = f'vn4:block/m3/{tex}'
    m['textures'] = {'0': t, 'particle': t}
    return m


# --- mô hình thay thẳng ---
for n in ['ghe_tre', 'choung_tre', 'choung_tre_foot', 'choung_tre_head', 'phan_go', 'phan_go_foot',
          'phan_go_head', 'ghe_dau', 'ro_tre', 'bat_dua', 'bo_ban_ghe']:
    block(n, bb(n))
bowl = bb('bat_rong')
for n in ['pho_dat_b3', 'bun_bo_hue_dat_b3', 'cao_lau_dat_b3']:
    block(n, bowl)

# --- bàn tre nối liền ---
parts = {n: bb('ban_tre_' + n) for n in ['mat', 'chan', 'thanh', 'thanh2', 'noi_a', 'noi_b']}
for n, m in parts.items():
    block('ban_tre_' + n, m)

SIDE = {'north': 'east', 'east': 'south', 'south': 'west', 'west': 'north'}


def turn(e, times):
    """Xoay 90 độ theo chiều kim đồng hồ (nhìn từ trên) quanh tâm khối."""
    for _ in range(times):
        (x0, y0, z0), (x1, y1, z1) = e['from'], e['to']
        faces = {}
        for k, f in e['faces'].items():
            f = dict(f)
            if k in ('up', 'down'):
                f['rotation'] = (f.get('rotation', 0) + (90 if k == 'up' else 270)) % 360
            faces[SIDE.get(k, k)] = f
        e = {'from': [round(16 - z1, 4), y0, x0], 'to': [round(16 - z0, 4), y1, x1], 'faces': faces}
    return e


full = {'parent': 'minecraft:block/block', 'textures': {}, 'elements': []}
for i, (n, turns) in enumerate([('mat', [0]), ('thanh', [0, 2]), ('thanh2', [1, 3]), ('chan', [0, 1, 2, 3])]):
    full['textures'][str(i)] = parts[n]['textures']['0']
    for t in turns:
        for e in parts[n]['elements']:
            e = turn(copy.deepcopy(e), t)
            for f in e['faces'].values():
                f['texture'] = f'#{i}'
            full['elements'].append(e)
full['textures']['particle'] = full['textures']['0']
block('ban_tre', full)


def part(model, y=0, **when):
    a = {'model': 'vn4:block/' + model}
    if y:
        a['y'] = y
    p = {'apply': a}
    if when:
        p = {'when': {k: str(v).lower() for k, v in when.items()}, 'apply': a}
    return p


save(A + '/blockstates/ban_tre.json', {'multipart': [
    part('ban_tre_mat'),
    part('ban_tre_thanh', north=False), part('ban_tre_thanh2', 90, east=False),
    part('ban_tre_thanh', 180, south=False), part('ban_tre_thanh2', 270, west=False),
    part('ban_tre_noi_a', north=False, west=True), part('ban_tre_noi_b', north=False, east=True),
    part('ban_tre_noi_a', 90, east=False, north=True), part('ban_tre_noi_b', 90, east=False, south=True),
    part('ban_tre_noi_a', 180, south=False, east=True), part('ban_tre_noi_b', 180, south=False, west=True),
    part('ban_tre_noi_a', 270, west=False, south=True), part('ban_tre_noi_b', 270, west=False, north=True),
    part('ban_tre_chan', north=False, west=False), part('ban_tre_chan', 90, north=False, east=False),
    part('ban_tre_chan', 180, south=False, east=False), part('ban_tre_chan', 270, south=False, west=False)]})


def original(name):
    p = f'{S}/goc_{name}.json'
    if not os.path.exists(p):
        shutil.copy(f'{A}/models/block/{name}.json', p)
    return load(p)


# --- trống ếch to 15x14x15 ---
drum = original('trong_ech')
sx, sy = 15 / 13.8, 14 / 11.5


def grow(p):
    return [round(8 + (p[0] - 8) * sx, 3), round(p[1] * sy, 3), round(8 + (p[2] - 8) * sx, 3)]


for e in drum['elements']:
    e['from'], e['to'] = grow(e['from']), grow(e['to'])
    if 'rotation' in e:
        e['rotation']['origin'] = grow(e['rotation']['origin'])
block('trong_ech', drum)

# --- bàn thờ rộng 2 ô: nửa FOOT vẽ cả bàn 32 px, nửa HEAD để trống ---
altar = original('ban_tho')
els = altar['elements']
wide = []


def moved(i, dx):
    e = copy.deepcopy(els[i])
    e['from'][0] += dx
    e['to'][0] += dx
    if 'rotation' in e:
        e['rotation']['origin'][0] += dx
    wide.append(e)


for i in (0, 1):  # thân và mặt bàn: hai nửa ghép lại để điểm ảnh không bị kéo dãn
    left, right = copy.deepcopy(els[i]), copy.deepcopy(els[i])
    left['to'][0] = 16
    right['from'][0], right['to'][0] = 16, 32 - els[i]['from'][0]
    left['faces'].pop('east', None)
    right['faces'].pop('west', None)
    wide += [left, right]
for i, dx in [(2, 0), (3, 0), (2, 8), (3, 8), (4, 8), (5, 8), (4, 16), (5, 16), (6, 0), (7, 0), (6, 16), (7, 16),
              (8, 8), (9, 8), (10, 8), (11, 8), (12, 0), (14, 0), (13, 16), (15, 16), (16, 0), (17, 0),
              (16, 25), (17, 25)]:
    moved(i, dx)
block('ban_tho_doi', dict(altar, elements=wide))
block('ban_tho_trong', {'textures': {'particle': altar['textures']['particle']}, 'elements': []})
ROT = {'north': 0, 'east': 90, 'south': 180, 'west': 270}
variants = {}
for f, y in ROT.items():
    for p, m in [('single', 'ban_tho'), ('foot', 'ban_tho_doi'), ('head', 'ban_tho_trong')]:
        for lit in ('true', 'false'):
            v = {'model': 'vn4:block/' + m}
            if y:
                v['y'] = y
            variants[f'facing={f},part={p},lit={lit}'] = v
save(A + '/blockstates/ban_tho.json', {'variants': variants})
loot = load(D + '/loot_table/blocks/ban_tho.json')
cond = loot['pools'][0]['conditions']
if len(cond) == 1:
    cond.append({'condition': 'minecraft:inverted', 'term': {
        'condition': 'minecraft:block_state_property', 'block': 'vn4:ban_tho', 'properties': {'part': 'head'}}})
save(D + '/loot_table/blocks/ban_tho.json', loot)

# --- thẻ rau quả bỏ được vào rổ tre ---
vanilla = ['apple', 'golden_apple', 'carrot', 'golden_carrot', 'potato', 'baked_potato', 'beetroot', 'melon_slice',
           'sweet_berries', 'glow_berries', 'chorus_fruit', 'pumpkin', 'melon', 'sugar_cane', 'cocoa_beans',
           'brown_mushroom', 'red_mushroom', 'bamboo']
soft = ['#c:foods/fruit', '#c:foods/vegetable', '#c:foods/berry', 'farmersdelight:tomato', 'farmersdelight:onion',
        'farmersdelight:cabbage', 'kaleidoscope_cookery:tomato', 'kaleidoscope_cookery:chili']
save(D + '/tags/item/ro_tre_produce.json', {'values': ['minecraft:' + v for v in vanilla]
                                            + [{'id': v, 'required': False} for v in soft]})

# --- xoá kệ sách, tủ gỗ, tủ thấp ---
gone_re = re.compile(r'^(vn4:)?(block/|item/)?(%s)(_head|_foot|_2d)?$' % '|'.join(GONE))
for base in (A, D):
    for p in glob.glob(base + '/**/*', recursive=True):
        stem = os.path.splitext(os.path.basename(p))[0]
        if os.path.isfile(p) and gone_re.match(stem):
            os.remove(p)


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items()
                if not any(g in k for g in GONE) and not (isinstance(v, str) and gone_re.match(v))}
    if isinstance(o, list):
        return [strip(v) for v in o if not (isinstance(v, str) and gone_re.match(v))]
    return o


for p in [A + '/lang/vi_vn.json', A + '/lang/en_us.json', D + '/advancement/recipes.json', D + '/tags/block/decor.json']:
    save(p, strip(load(p)))

# --- bỏ ảnh khối không còn mô hình nào dùng ---
used = set()
for p in glob.glob(A + '/models/**/*.json', recursive=True):
    used.update(v.split(':')[-1] for v in load(p).get('textures', {}).values() if not v.startswith('#'))
for n in ['ghe_tre', 'ban_tre', 'bo_ban_ghe', 'choung_tre', 'phan_go', 'ro_tre', 'bat_dua', 'ghe_dau'] + GONE:
    for rel in (f'block/m/{n}', f'item/icon/{n}'):
        if rel not in used and os.path.exists(f'{A}/textures/{rel}.png'):
            os.remove(f'{A}/textures/{rel}.png')
for p in glob.glob(A + '/textures/block/m3/*.png'):
    if 'block/m3/' + os.path.basename(p)[:-4] not in used:
        os.remove(p)
print('xong')
