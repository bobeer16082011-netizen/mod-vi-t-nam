#!/usr/bin/env python3
"""Nac an (bites) cho mon *_dat: dung chung cho mo hinh khoi (d8dat) va mo hinh cam tay (stage_items).

 - bite   : can dan tu phia dong (+x), mep rang cua, mat cat lo ruot banh
 - drink  : muc nuoc / lop che voi dan tu tren xuong, ly chai giu nguyen
 - remove : bo dan tung vien / topping o cao nhat (to bun pho, dia mut, keo, hat)
"""
import copy
import math
import re

BASE = {'gom', 'xanh', 'xanh_vien', 'kinh', 'sanh', 'sanh_toi', 'sanh_dai', 'noidat', 'noidat_d', 'noidat_vien',
        'khay_do', 'la_than', 'khaygo', 'lachuoi', 'nhom', 'nhom_toi', 'de_a', 'de_b'}

BITE = {'banh_chung', 'banh_tro', 'banh_trung_thu', 'banh_mi', 'gio_cha', 'thit_dong', 'banh_flan', 'banh_day',
        'xoi', 'com_xanh', 'banh_xeo', 'banh_cuon', 'goi_cuon', 'nem_ran', 'khoai_nuong', 'com_tam', 'banh_com'}

# mon bite: phan tu nao giu nguyen (dia, la, khay), ghi de BASE mac dinh
KEEP = {'banh_chung': set(), 'banh_tro': {'lachuoi'}, 'banh_trung_thu': set(), 'banh_mi': set(),
        'banh_cuon': {'gom'}, 'banh_xeo': {'gom', 'xanh'}, 'goi_cuon': {'gom', 'xanh'},
        'nem_ran': {'gom', 'xanh', 'nuocmam'}, 'com_tam': {'gom', 'xanh'},
        'banh_com': {'sanh', 'xanh_vien', 'sanh_toi'}}

# phan tu co mat cat ve ruot rieng (tien to ten) -> ten hoa van ruot
INSIDE = {'banh_chung': ({'la_than', 'la_nep'}, 'chung'), 'banh_tro': ({'matmia', 'hophach'}, 'tro'),
          'banh_trung_thu': ({'banhnuong', 'banhnuong_toi', 'banhnuong_hoa'}, 'trungthu'),
          'banh_mi': ({'vobanhmi'}, 'mi'), 'gio_cha': ({'giolua'}, 'gio'), 'thit_dong': ({'thitdong'}, 'dong'),
          'banh_flan': ({'flan'}, 'flan'), 'banh_day': ({'banhday'}, 'day'),
          'banh_com': ({'com_duoi', 'com_nhan', 'com_tren'}, 'com'), 'goi_cuon': ({'banhtrang'}, 'goi'),
          'nem_ran': ({'nemran'}, 'nem'), 'banh_cuon': ({'banhcuon'}, 'cuon'),
          'khoai_nuong': ({'vokhoai', 'ruotkhoai'}, 'khoai')}

# do uong: phan tu la nuoc / lop che / do noi (voi tu tren xuong) va phan tu bo ngay nac dau
DRINK = {'nuoc_mia': ({'nuocmia', 'bot', 'da'}, {'chanhxanh'}),
         'che_ba_mau': ({'daudo', 'dauxanh', 'thachxanh', 'cotdua'}, {'vang'}),
         'ca_phe': ({'suadac', 'caphe', 'bot'}, {'nhom', 'nhom_toi'})}

# cat o 5 dai theo z: do lech (ti le be rong mon) tao vet can
NOTCH = [0.02, -0.07, -0.13, -0.06, 0.03]


def pre(n):
    return re.sub(r'_?\d+$', '', n or '')


def pre_d8(n):
    return re.sub(r'\d+$', '', n or '')


def r4(v):
    return round(v + 0.0, 4)


def sub_uv(face, f, t, nf, nt, uv):
    """uv cua phan con lai [nf, nt] cat tu mat `face` cua khoi [f, t]."""
    ax = {'north': ((0, True), (1, True)), 'south': ((0, False), (1, True)), 'east': ((2, True), (1, True)),
          'west': ((2, False), (1, True)), 'up': ((0, False), (2, False)), 'down': ((0, False), (2, True))}[face]
    out = []
    for n, (i, flip) in enumerate(ax):
        d = t[i] - f[i]
        a0, a1 = (0.0, 1.0) if d <= 1e-9 else ((nf[i] - f[i]) / d, (nt[i] - f[i]) / d)
        if flip:
            a0, a1 = 1.0 - a1, 1.0 - a0
        u0, u1 = uv[n], uv[n + 2]
        out.append((r4(u0 + a0 * (u1 - u0)), r4(u0 + a1 * (u1 - u0))))
    return [out[0][0], out[1][0], out[0][1], out[1][1]]


def rotated(e):
    r = e.get('rotation')
    return bool(r and r.get('angle'))


def world_box(e):
    """Hop bao that cua khoi (tinh ca xoay quanh truc y)."""
    f, t, r = e['from'], e['to'], e.get('rotation')
    if not (r and r.get('angle') and r.get('axis') == 'y'):
        return list(f), list(t)
    a = math.radians(r['angle'])
    c, s, o = math.cos(a), math.sin(a), r['origin']
    xs, zs = [], []
    for x in (f[0], t[0]):
        for z in (f[2], t[2]):
            xs.append(o[0] + c * (x - o[0]) + s * (z - o[2]))
            zs.append(o[2] - s * (x - o[0]) + c * (z - o[2]))
    return [min(xs), f[1], min(zs)], [max(xs), t[1], max(zs)]


def clip_rotated(e, cut, pattern_box=None):
    """Cat khoi xoay: rut ngan canh x cuc bo cho toi khi khong con vuot qua mat cat. None = an het."""
    hi = world_box(e)[1][0]
    if hi <= cut:
        return e
    r = e.get('rotation') or {}
    co = abs(math.cos(math.radians(r.get('angle', 0)))) or 1.0
    f, t = e['from'], e['to']
    xe = t[0] - (hi - cut) / co
    if xe - f[0] < 1.0:
        return None
    c = copy.deepcopy(e)
    nt = [r4(xe), t[1], t[2]]
    c['to'] = nt
    for face, fd in c['faces'].items():
        if face != 'east' and 'uv' in fd:
            fd['uv'] = sub_uv(face, f, t, f, nt, fd['uv'])
    if pattern_box:
        c['faces']['east'] = {'uv': cross_uv('east', f, nt, pattern_box), 'texture': '#in'}
    elif 'east' not in c['faces'] and c['faces']:
        c['faces']['east'] = dict(next(iter(c['faces'].values())))
    fill_sides(c, pattern_box)
    return c


def fill_sides(c, pattern_box=None):
    """Khoi bi cat co the lo mat trong (von bi che): bu du 4 mat ben."""
    for face in ('north', 'south', 'east', 'west'):
        if face in c['faces'] or not c['faces']:
            continue
        if pattern_box:
            c['faces'][face] = {'uv': cross_uv(face, c['from'], c['to'], pattern_box), 'texture': '#in'}
        else:
            c['faces'][face] = dict(next(iter(c['faces'].values())))


def segments(za, zb, z0, strip):
    """Chia [za, zb] theo 5 dai cat; lat qua mong thi gop vao dai ben canh (tranh vet mong)."""
    seg = []
    for j in range(5):
        a, b = max(z0 + j * strip, za), min(z0 + (j + 1) * strip, zb)
        if b - a >= 0.02:
            seg.append([a, b, j])
    i = 0
    while len(seg) > 1 and i < len(seg):
        if seg[i][1] - seg[i][0] < 0.6:
            n = i - 1 if i else 1
            seg[n][0], seg[n][1] = min(seg[n][0], seg[i][0]), max(seg[n][1], seg[i][1])
            del seg[i]
            i = 0
        else:
            i += 1
    return seg


def grounded(els, tol=0.25):
    """Bo cac manh lo lung (khong con noi voi day) sau khi cat."""
    if not els:
        return els
    box = [world_box(e) for e in els]
    low = min(b[0][1] for b in box)
    keep = {i for i, b in enumerate(box) if b[0][1] <= low + 2.0}
    todo = list(keep)
    while todo:
        a = box[todo.pop()]
        for j, b in enumerate(box):
            if j not in keep and all(a[0][k] <= b[1][k] + tol and b[0][k] <= a[1][k] + tol for k in range(3)):
                keep.add(j)
                todo.append(j)
    return [e for i, e in enumerate(els) if i in keep]


def clusters(els, idx):
    """Gom cac khoi cham nhau thanh tung mieng -> {chi so: hop bao cua mieng}."""
    par = {i: i for i in idx}

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i

    for a in idx:
        for b in idx:
            if a < b and all(els[a]['from'][k] <= els[b]['to'][k] + 0.05 and els[b]['from'][k] <= els[a]['to'][k] + 0.05
                             for k in range(3)):
                par[find(a)] = find(b)
    box = {}
    for i in idx:
        r = find(i)
        f, t = els[i]['from'], els[i]['to']
        if r not in box:
            box[r] = (list(f), list(t))
        else:
            box[r] = ([min(x, y) for x, y in zip(box[r][0], f)], [max(x, y) for x, y in zip(box[r][1], t)])
    return {i: box[find(i)] for i in idx}


def cross_uv(face, nf, nt, box):
    """uv mat cat: trai hoa van theo hop bao cua ca mieng, de cac khoi ghep lai thanh mot lat cat lien."""
    lo, hi = box
    i = 2 if face == 'east' else 0
    d = max(hi[i] - lo[i], 1e-6)
    h = max(hi[1] - lo[1], 1e-6)
    if face in ('east', 'north'):
        u0, u1 = (hi[i] - nt[i]) / d, (hi[i] - nf[i]) / d
    else:
        u0, u1 = (nf[i] - lo[i]) / d, (nt[i] - lo[i]) / d
    v0, v1 = (hi[1] - nt[1]) / h, (hi[1] - nf[1]) / h
    return [r4(16 * min(max(x, 0.0), 1.0)) for x in (u0, v0, u1, v1)]


def is_base(dish, e):
    """e: phan tu mo hinh KHOI."""
    if dish == 'gio_cha':
        return e['to'][1] <= 1.7
    if dish in BITE:
        if dish in KEEP:
            return pre(e['name']) in KEEP[dish]
        return pre(e['name']) in BASE or e['to'][1] <= 1.0
    return pre_d8(e['name']) in BASE or e['to'][1] <= 1.6


def stage_bite(model, ref, dish, k):
    els = model['elements']
    food = [i for i, e in enumerate(ref['elements']) if not is_base(dish, e)]
    x0 = min(els[i]['from'][0] for i in food)
    x1 = max(els[i]['to'][0] for i in food)
    z0 = min(els[i]['from'][2] for i in food)
    z1 = max(els[i]['to'][2] for i in food)
    w = x1 - x0
    out = []
    names, pattern = INSIDE.get(dish, (set(), None))
    body = [i for i in food if pre(els[i]['name']) in names]
    box = clusters(els, body)
    if k >= 3:
        rest = [e for i, e in enumerate(els) if i not in set(food)]
        if rest:
            return rest
        # mon khong co dia: con lai manh la / vun banh det duoi day
        y0 = min(els[i]['from'][1] for i in food)
        for i in food:
            if els[i]['from'][1] <= y0 + 0.1:
                c = copy.deepcopy(els[i])
                c['to'][1] = r4(c['from'][1] + 0.3)
                rest.append(c)
        return rest
    cut = x1 - w * 0.28 * k
    cuts = [cut + NOTCH[j] * w for j in range(5)]
    strip = (z1 - z0) / 5.0
    # khoi nho (lat, rau...) nho ra khoi mat cat mot chut de khong trung mat (nhap nhay)
    vol = {i: 1.0 for i in food}
    for i in food:
        f, t = els[i]['from'], els[i]['to']
        vol[i] = (t[0] - f[0]) * (t[1] - f[1]) * (t[2] - f[2])
    rank = {i: n for n, i in enumerate(sorted(food, key=lambda i: -vol[i]))}
    used_pattern = False
    for i, e in enumerate(els):
        if i not in box and i not in rank:
            out.append(e)
            continue
        inset = min(rank[i] * 0.012, 0.25)
        f, t = e['from'], e['to']
        if not e['faces']:
            continue
        if rotated(e):
            zc = (f[2] + t[2]) / 2
            j = min(4, max(0, int((zc - z0) / strip)))
            c = clip_rotated(e, cuts[j] + inset, box.get(i))
            if c is not None:
                used_pattern = used_pattern or (c is not e and i in box)
                out.append(c)
            continue
        if t[0] <= min(cuts) + inset and 'east' in e['faces']:
            out.append(e)
            continue
        parts = []
        for a, b, j in segments(f[2], t[2], z0, strip):
            xe = min(t[0], cuts[j] + inset)
            if xe - f[0] < 0.05:
                parts.append(None)
                continue
            if parts and parts[-1] and abs(parts[-1][2] - xe) < 1e-6:
                parts[-1][1] = b
            else:
                parts.append([a, b, xe])
        for n, p in enumerate(parts):
            if p is None:
                continue
            a, b, xe = p
            nf, nt = [f[0], f[1], r4(a)], [r4(xe), t[1], r4(b)]
            c = copy.deepcopy(e)
            c['from'], c['to'] = nf, nt
            faces = {}
            for face, fd in e['faces'].items():
                if face in ('north', 'south') and abs((nf if face == 'north' else nt)[2] - (f if face == 'north' else t)[2]) > 1e-3:
                    continue
                if face == 'east':
                    continue
                g = dict(fd)
                if 'uv' in g:
                    g['uv'] = sub_uv(face, f, t, nf, nt, g['uv'])
                faces[face] = g
            clipped = xe < t[0] - 1e-6
            if clipped or 'east' not in e['faces']:
                if i in box:
                    faces['east'] = {'uv': cross_uv('east', nf, nt, box[i]), 'texture': '#in'}
                    used_pattern = True
                else:
                    src = e['faces'].get('east') or next(iter(e['faces'].values()), None)
                    if src:
                        faces['east'] = dict(src)
                        if 'uv' in faces['east'] and 'east' in e['faces']:
                            faces['east']['uv'] = sub_uv('east', f, t, nf, nt, faces['east']['uv'])
            else:
                g = dict(e['faces']['east'])
                if 'uv' in g:
                    g['uv'] = sub_uv('east', f, t, nf, nt, g['uv'])
                faces['east'] = g
            # mat lo ra o bac rang cua
            for face, m in (('north', n - 1), ('south', n + 1)):
                if 0 <= m < len(parts):
                    other = parts[m][2] if parts[m] else f[0]
                    if xe - other > 0.02:
                        lo = [r4(max(f[0], other)), nf[1], nf[2]]
                        if i in box:
                            faces[face] = {'uv': cross_uv(face, lo, nt, box[i]), 'texture': '#in'}
                            used_pattern = True
                        elif e['faces']:
                            src = e['faces'].get(face) or next(iter(e['faces'].values()))
                            faces[face] = dict(src)
                            if face in e['faces'] and 'uv' in src:
                                faces[face]['uv'] = sub_uv(face, f, t, nf, nt, src['uv'])
            c['faces'] = faces
            if clipped:
                fill_sides(c, box.get(i))
                used_pattern = used_pattern or i in box
            if len(parts) > 1:
                c['name'] = '%s_%d' % (e['name'], n)
            out.append(c)
    if used_pattern:
        model['textures'] = dict(model['textures'], **{'in': 'vn4:block/m/ruot_' + pattern})
    return grounded(out)


def stage_drink(model, ref, dish, k):
    els = model['elements']
    liquid, first = DRINK[dish]
    food = [i for i, e in enumerate(ref['elements']) if pre(e['name']) in liquid]
    y0 = min(els[i]['from'][1] for i in food)
    y1 = max(els[i]['to'][1] for i in food)
    cut = y1 - (y1 - y0) * k / 3.0
    drop = (y1 - y0) * k / 3.0
    out = []
    for i, e in enumerate(els):
        name = pre(e['name'])
        if name in first:
            continue
        if i not in food:
            out.append(e)
            continue
        if k >= 3:
            continue
        f, t = e['from'], e['to']
        if name in ('da', 'bot', 'vang'):
            # da, bot, hat rac noi tren mat nuoc: tut xuong theo muc nuoc
            c = copy.deepcopy(e)
            c['from'][1], c['to'][1] = r4(f[1] - drop), r4(t[1] - drop)
            if rotated(c):
                c['rotation']['origin'][1] = r4(c['rotation']['origin'][1] - drop)
            out.append(c)
            continue
        if f[1] >= cut - 0.02:
            continue
        if t[1] <= cut:
            out.append(e)
            continue
        c = copy.deepcopy(e)
        nt = [t[0], r4(cut), t[2]]
        c['to'] = nt
        for face, fd in c['faces'].items():
            if face in ('north', 'south', 'east', 'west') and 'uv' in fd:
                fd['uv'] = sub_uv(face, f, t, f, nt, fd['uv'])
        if 'up' not in c['faces']:
            src = next(iter(c['faces'].values()), None)
            if src:
                c['faces']['up'] = dict(src)
        out.append(c)
    if dish == 'che_ba_mau':
        out = open_glass(els, out, drop)
    return out


def open_glass(els, out, drop):
    """Che ba mau: bo nap, dung 4 cot va vanh ly; ong hut tut xuong theo muc che."""
    lid = [e for e in els if pre(e['name']) == 'kinh' and e['from'][1] > 8]
    floor = min(e['from'][1] for e in els)
    body = [e for e in els if pre(e['name']) == 'daudo']
    x0 = min(e['from'][0] for e in body)
    x1 = max(e['to'][0] for e in body)
    z0 = min(e['from'][2] for e in body)
    z1 = max(e['to'][2] for e in body)
    top = max(e['to'][1] for e in lid)
    bot = max(e['to'][1] for e in els if pre(e['name']) == 'kinh' and e['from'][1] <= floor + 0.01)
    w = (x1 - x0) * 0.07
    zc0, zc1 = z0 + (z1 - z0) * 0.02, z1 - (z1 - z0) * 0.02
    faces = lid[0]['faces']
    uv = faces.get('north', next(iter(faces.values())))

    def bar(name, f, t):
        return {'name': name, 'from': [r4(v) for v in f], 'to': [r4(v) for v in t],
                'faces': {d: dict(uv) for d in ('north', 'south', 'east', 'west', 'up', 'down')}}

    res = [e for e in out if e not in lid and pre(e['name']) != 'muongdo']
    for n, (px, pz) in enumerate([(x0 - w, zc0), (x1, zc0), (x0 - w, zc1 - w), (x1, zc1 - w)]):
        res.append(bar('coc%d' % n, [px, bot, pz], [px + w, top, pz + w]))
    res.append(bar('vanh0', [x0 - w, top - w, zc0], [x1 + w, top, zc0 + w]))
    res.append(bar('vanh1', [x0 - w, top - w, zc1 - w], [x1 + w, top, zc1]))
    res.append(bar('vanh2', [x0 - w, top - w - 0.02, zc0 + w], [x0, top - 0.02, zc1 - w]))
    res.append(bar('vanh3', [x1, top - w - 0.02, zc0 + w], [x1 + w, top - 0.02, zc1 - w]))
    for e in els:
        if pre(e['name']) == 'muongdo':
            d = min(drop, e['from'][1] - bot)
            c = copy.deepcopy(e)
            c['from'][1], c['to'][1] = r4(c['from'][1] - d), r4(c['to'][1] - d)
            if rotated(c):
                c['rotation']['origin'][1] = r4(c['rotation']['origin'][1] - d)
            res.append(c)
    return res


def stage_jar(model, k):
    """Ruou nep: hu dong kin -> mo lat, roi mo ca nut vai."""
    els = model['elements']
    top = max(e['to'][1] for e in els if pre(e['name']) == 'vaido')
    out = []
    for e in els:
        name = pre(e['name'])
        if name == 'lat':
            continue
        if name == 'vaido' and (k >= 2 or e['to'][1] >= top - 0.05):
            continue
        out.append(e)
    return out


def stage_remove(model, ref, k, dish=''):
    """Bo dan cac khoi o cao nhat (quy tac cu cua d8dat)."""
    els = model['elements']
    r = ref['elements']
    base = {i for i, e in enumerate(r) if is_base('', e)}
    food = [i for i in range(len(r)) if i not in base]
    if not base:
        base = set(sorted(food, key=lambda i: r[i]['to'][1])[:2])
        food = [i for i in food if i not in base]
    # vun rac tren cung (dua_ds) mat ngay tu mieng dau, khong tinh vao phan chia ba
    crumbs = {i for i in food if pre_d8(r[i]['name']).endswith('_ds')}
    food = [i for i in food if i not in crumbs]
    if dish.startswith('hat_'):
        # dong hat: boc dan tu mot phia cho de thay
        order = sorted(food, key=lambda i: (-(r[i]['from'][0] + r[i]['to'][0] + r[i]['to'][1]), -i))
    else:
        order = sorted(food, key=lambda i: (-r[i]['to'][1], -i))
    n = len(food) if k >= 3 else int(round(len(food) * k / 3.0))
    gone = set(order[:n]) | crumbs
    return [e for i, e in enumerate(els) if i not in gone]


def stage(model, k, dish, ref=None):
    """Tra ve mo hinh sau khi an k/3. model: khoi hoac cam tay; ref: mo hinh khoi cung thu tu phan tu."""
    ref = ref or model
    assert len(ref['elements']) == len(model['elements']), dish
    m = copy.deepcopy(model)
    if dish in BITE:
        m['elements'] = stage_bite(m, ref, dish, k)
    elif dish == 'ruou_nep':
        m['elements'] = stage_jar(m, k)
    elif dish in DRINK:
        m['elements'] = stage_drink(m, ref, dish, k)
    else:
        m['elements'] = stage_remove(m, ref, k, dish)
    m['elements'] = [e for e in m['elements'] if e.get('faces')]
    return m


# ---------------------------------------------------------------- hoa van ruot banh (16x16, mat cat)
def patterns():
    import random
    from PIL import Image

    def rgb(h):
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

    def make(name, fn):
        rnd = random.Random(name)
        im = Image.new('RGBA', (16, 16))
        for y in range(16):
            for x in range(16):
                cols = fn(x, y)
                p = rnd.random()
                im.putpixel((x, y), rgb(cols[1] if p < 0.16 else cols[2] if p < 0.28 else cols[0]))
        return name, im

    def edge(x, y, n=1):
        return x < n or y < n or x > 15 - n or y > 15 - n

    def in_box(x, y, x0, y0, x1, y1):
        return x0 <= x <= x1 and y0 <= y <= y1

    def round_(x, y, cx, cy, r):
        return (x - cx) ** 2 + (y - cy) ** 2 <= r * r

    def chung(x, y):
        if edge(x, y):
            return ('3d6b33', '4f8a40', '2f5229')
        if in_box(x, y, 5, 7, 10, 9):
            return ('b5705c', 'e8d6c4', '8e5044')
        if in_box(x, y, 3, 5, 12, 11):
            return ('dcb64a', 'ebcc6a', 'bd9636')
        return ('dfe3c6', 'f0f1dc', 'b9c79a')

    def tro(x, y):
        if edge(x, y):
            return ('8f5a14', 'a66c1c', '75480f')
        return ('cf8f22', 'e5ab3c', 'b4761a')

    def trungthu(x, y):
        if edge(x, y, 2):
            return ('8c4a14', 'a35b1d', '74390c')
        if round_(x, y, 7.5, 7.5, 3.4):
            return ('e8801c', 'f59b32', 'c96410')
        return ('cfa45a', 'ddb670', 'b58a44')

    def mi(x, y):
        if edge(x, y):
            return ('b9772a', 'cc8c38', '9c5f1f')
        return ('f0ddb0', 'faecc8', 'd9bd84')

    def gio(x, y):
        if edge(x, y):
            return ('c9ab94', 'd8bda8', 'b59279')
        return ('e8d3c2', 'f4e5d8', 'cfae98')

    def dong(x, y):
        if in_box(x, y, 2, 8, 6, 12) or in_box(x, y, 9, 4, 13, 8):
            return ('b9645a', 'e3c2b4', '95463f')
        if in_box(x, y, 8, 10, 11, 12):
            return ('3f2f28', '5a463c', '2c201b')
        return ('d8a63a', 'ecc566', 'b98a28')

    def flan(x, y):
        if y < 3:
            return ('8a4612', 'a25a1c', '6f350a')
        return ('e9c14a', 'f4d46c', 'd3a834')

    def day(x, y):
        return ('efece2', 'fbf9f2', 'd8d4c6')

    def com(x, y):
        if 6 <= y <= 9:
            return ('dcb64a', 'ebcc6a', 'bd9636')
        return ('7fae45', '9cc863', '638c33')

    def goi(x, y):
        if edge(x, y, 2):
            return ('e6e2d4', 'f4f1e6', 'cfc9b6')
        if y < 7:
            return ('5f9a3a', '7ab84e', '46782a')
        if y < 11:
            return ('e98a62', 'f7b196', 'c96a46')
        return ('ebe8da', 'faf8ee', 'd2cdb8')

    def nem(x, y):
        if edge(x, y, 3):
            return ('c4831c', 'dc9c2e', '9c6410')
        return ('8a5232', 'b07a52', '5f7a32')

    def cuon(x, y):
        if in_box(x, y, 4, 5, 11, 11):
            return ('7a4a2c', '9a6440', '4f2f1c')
        return ('eeeade', 'faf7ee', 'd4cebc')

    def khoai(x, y):
        if edge(x, y):
            return ('6e2a3c', '853648', '571e2e')
        return ('e8a82c', 'f6c44c', 'cc8c1c')

    return dict(make(f.__name__, f) for f in (chung, tro, trungthu, mi, gio, dong, flan, day, com, goi, nem, cuon, khoai))


def write_patterns(tex_dir):
    import os
    for name, im in patterns().items():
        im.save(os.path.join(tex_dir, 'ruot_%s.png' % name))
