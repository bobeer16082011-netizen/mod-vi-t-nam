#!/usr/bin/env python3
"""Animation an cho MOI mon an duoc (idempotent).
  - cam tren tay: mo hinh 3D, can/voi 1/3 o nua thoi gian an, 2/3 o 2/3 thoi gian an (cung ti le voi mo hinh day du)
  - tui do, tren dat, khung tranh (gui): icon 2D voi theo cung 3 nac
  - mieng cat (X_mieng): 2D trong tui, 3D lat banh khi cam, cung co 3 nac
Nac an sinh bang tools/eat.py tu chinh mo hinh hien tai, nen khong bao gio lech hinh so voi mon day du."""
import copy
import json
import os
import re
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eat  # noqa: E402
import feast  # noqa: E402
import furn  # noqa: E402
import jrender  # noqa: E402
import normalize  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'src/main/resources/assets/vn4')
# mieng cat lay nguyen mot lat co san trong mo hinh
PICK = {'gio_cha': lambda e: e['name'] in ('giolua27', 'giolua8', 'giolua9'),
        'banh_day': lambda e: e['name'].startswith('banhday') and (e['from'][0] + e['to'][0]) / 2 > 8,
        'banh_flan': lambda e: (e['from'][0] + e['to'][0]) / 2 > 8}
DEF_RE = re.compile(r'new Def\("(\w+)", "[^"]*", "\w+", new String\[\]\{[^}]*\}, \d+, (-?\d+), [\d.]+f, \w+, ([\d.]+)f,')


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def path(*a):
    return os.path.join(A, *a)


def m(model):
    return {"type": "minecraft:model", "model": model}


def chain(i, scale, suffix, full):
    return {"type": "minecraft:condition", "property": "minecraft:using_item",
            "on_true": {"type": "minecraft:range_dispatch", "property": "minecraft:use_duration", "scale": scale,
                        "entries": [{"threshold": 0.34, "model": m('vn4:item/%s_b1%s' % (i, suffix))},
                                    {"threshold": 0.67, "model": m('vn4:item/%s_b2%s' % (i, suffix))}],
                        "fallback": m(full)},
            "on_false": m(full)}


def item_def(i, secs):
    scale = round(1.0 / (secs * 20.0), 6)
    return {"model": {"type": "minecraft:select", "property": "minecraft:display_context",
                      "cases": [{"when": ["gui", "ground", "fixed"], "model": chain(i, scale, '_2d', 'vn4:item/%s_2d' % i)}],
                      "fallback": chain(i, scale, '', 'vn4:item/' + i)}}


def icons(full, stages, px=32, hi=512):
    """Icon cac nac, cat va thu nho theo khung cua mon day du de dia / vat khong bi phong to khi an."""
    lo = [min(0.0, min(e['from'][k] for e in full['elements'])) for k in range(3)]
    up = [max(16.0, max(e['to'][k] for e in full['elements'])) for k in range(3)]
    ghost = {"name": "khung", "from": lo, "to": up, "faces": {}}

    def draw(model):
        return jrender.render_model({"elements": model['elements'] + [ghost], "textures": model['textures']}, hi)

    box = draw(full).getbbox()
    out = []
    for model in [full] + stages:
        big = draw(model).crop(box)
        w, h = big.size
        s = (px - 2) / max(w, h)
        small = big.resize((max(1, round(w * s)), max(1, round(h * s))), Image.BOX)
        small.putalpha(small.getchannel('A').point(lambda v: 255 if v >= 128 else 0))
        img = Image.new('RGBA', (px, px), (0, 0, 0, 0))
        img.paste(small, ((px - small.width) // 2, px - small.height - 1), small)
        out.append(img)
    return out


def flat(i, tex):
    jwrite(path('models/item/%s_2d.json' % i), {"parent": "minecraft:item/generated", "textures": {"layer0": tex}})


def write_item(i, secs, full, stages):
    """full / stages: mo hinh cam tay (dict co textures, elements, display)."""
    imgs = icons(full, stages)
    for k, (st, img) in enumerate(zip(stages, imgs[1:]), 1):
        jwrite(path('models/item/%s_b%d.json' % (i, k)), st)
        img.save(path('textures/item/icon/%s_b%d.png' % (i, k)))
        flat('%s_b%d' % (i, k), 'vn4:item/icon/%s_b%d' % (i, k))
    jwrite(path('items/%s.json' % i), item_def(i, secs))
    return imgs


def turn(els):
    """Quay 180 do quanh truc dung de mat cat huong ra truoc (thay duoc ruot banh tren icon)."""
    swap = {'north': 'south', 'south': 'north', 'east': 'west', 'west': 'east'}
    for e in els:
        f, t = e['from'], e['to']
        e['from'], e['to'] = [eat.r4(16 - t[0]), f[1], eat.r4(16 - t[2])], [eat.r4(16 - f[0]), t[1], eat.r4(16 - f[2])]
        if 'rotation' in e:
            o = e['rotation']['origin']
            e['rotation']['origin'] = [eat.r4(16 - o[0]), o[1], eat.r4(16 - o[2])]
            if e['rotation'].get('axis') != 'y':
                e['rotation']['angle'] = -e['rotation']['angle']
        faces = {}
        for name, fd in e['faces'].items():
            if name in ('up', 'down') and 'uv' in fd:
                u0, v0, u1, v1 = fd['uv']
                fd['uv'] = [u1, v1, u0, v0]
            faces[swap.get(name, name)] = fd
        e['faces'] = faces
    return els


def quarter(full, pattern):
    """Banh nuong tron: mieng la 1/4 banh, hai mat cat lo nhan."""
    els = [e for e in full['elements'] if e['faces'] and not eat.rotated(e)]
    x0, x1 = min(e['from'][0] for e in els), max(e['to'][0] for e in els)
    z0, z1 = min(e['from'][2] for e in els), max(e['to'][2] for e in els)
    cx, cz = eat.r4((x0 + x1) / 2), eat.r4((z0 + z1) / 2)
    body = [e for e in els if e['to'][1] - e['from'][1] > 0.2]
    ytop = max(e['to'][1] for e in body)
    ybot = min(e['from'][1] for e in body)
    box = ([x0, ybot, z0], [x1, ytop, z1])
    out = []

    def cut_faces(c):
        if c['to'][1] - c['from'][1] <= 0.2:
            return
        if abs(c['to'][0] - cx) < 1e-6:
            c['faces']['east'] = {'uv': eat.cross_uv('east', c['from'], c['to'], box), 'texture': '#in'}
        if abs(c['from'][2] - cz) < 1e-6:
            c['faces']['north'] = {'uv': eat.cross_uv('north', c['from'], c['to'], box), 'texture': '#in'}

    for e in els:
        f, t = e['from'], e['to']
        nf, nt = [f[0], f[1], eat.r4(max(f[2], cz))], [eat.r4(min(t[0], cx)), t[1], t[2]]
        if nt[0] - nf[0] < 0.05 or nt[2] - nf[2] < 0.05:
            continue
        c = copy.deepcopy(e)
        c['from'], c['to'] = nf, nt
        for face, fd in c['faces'].items():
            if 'uv' in fd:
                fd['uv'] = eat.sub_uv(face, f, t, nf, nt, fd['uv'])
        cut_faces(c)
        out.append(c)
    # hai khoi thap bu goc cheo cho tron
    for low, high in sorted({(e['from'][1], e['to'][1]) for e in body}):
        layer = [e for e in body if e['from'][1] == low]
        if len(layer) < 1:
            continue
        ix = max(e['from'][0] for e in layer)
        iz = min(e['to'][2] for e in layer)
        ox = min(e['from'][0] for e in layer)
        oz = max(e['to'][2] for e in layer)
        if ix - ox < 0.5 or oz - iz < 0.5:
            continue
        d = 0.3
        src = layer[0]['faces']
        side = src.get('north') or next(iter(src.values()))
        top = src.get('up') or side
        out.append({'name': 'goc%d' % len(out),
                    'from': [eat.r4(ox + (ix - ox) * d), low, iz], 'to': [ix, high, eat.r4(oz - (oz - iz) * d)],
                    'faces': {'west': dict(side), 'south': dict(side), 'up': dict(top), 'down': dict(top),
                              'north': dict(side), 'east': dict(side)}})
    lo = [min(e['from'][k] for e in out) for k in range(3)]
    up = [max(e['to'][k] for e in out) for k in range(3)]
    d = [8 - (lo[0] + up[0]) / 2, -lo[1], 8 - (lo[2] + up[2]) / 2]
    fac = min(2.5, max(1.0, 9.0 / max(up[0] - lo[0], up[2] - lo[2])))
    for e in out:
        for key in ('from', 'to'):
            v = [a + b for a, b in zip(e[key], d)]
            e[key] = [eat.r4(8 + (v[0] - 8) * fac), eat.r4(v[1] * fac), eat.r4(8 + (v[2] - 8) * fac)]
    tex = dict(full['textures'], **{'in': 'vn4:block/m/ruot_' + pattern})
    return {"parent": full.get('parent', 'minecraft:block/block'), "textures": tex, "elements": out,
            "display": copy.deepcopy(full['display'])}


def slice_model(i, full, ref):
    if i == 'banh_trung_thu':
        return quarter(full, eat.INSIDE[i][1])
    """Mot mieng cat: lat ben phai (1/3 mon, bo dia la), dat giua khung cam tay."""
    food = [k for k, e in enumerate(ref['elements']) if not eat.is_base(i, e)]
    food = [k for k in food if eat.pre(ref['elements'][k]['name']) not in ('lachuoi', 'gom')]
    if i in PICK:
        food = [k for k, e in enumerate(ref['elements']) if not eat.is_base(i, e) and PICK[i](e)]
    els = full['elements']
    x0 = min(els[k]['from'][0] for k in food)
    x1 = max(els[k]['to'][0] for k in food)
    edge = x0 if i in PICK else x1 - (x1 - x0) / 3.0
    names, pattern = eat.INSIDE.get(i, (set(), None))
    body = [k for k in food if eat.pre(els[k]['name']) in names]
    box = eat.clusters(els, body)
    out = []
    for k in food:
        e = els[k]
        f, t = e['from'], e['to']
        if not e['faces']:
            continue
        if eat.rotated(e):
            if (f[0] + t[0]) / 2 >= edge:
                out.append(copy.deepcopy(e))
            continue
        if t[0] - max(f[0], edge) < 0.05:
            continue
        nf, nt = [eat.r4(max(f[0], edge)), f[1], f[2]], list(t)
        c = copy.deepcopy(e)
        c['from'], c['to'] = nf, nt
        for face, fd in c['faces'].items():
            if 'uv' in fd and face != 'west':
                fd['uv'] = eat.sub_uv(face, f, t, nf, nt, fd['uv'])
        if nf[0] > f[0] + 1e-6 or 'west' not in c['faces']:
            if k in box:
                c['faces']['west'] = {'uv': eat.cross_uv('east', nf, nt, box[k]), 'texture': '#in'}
            else:
                src = c['faces'].get('west') or next(iter(c['faces'].values()))
                c['faces']['west'] = dict(src)
        out.append(c)
    out = eat.grounded(out)
    lo = [min(e['from'][k] for e in out) for k in range(3)]
    up = [max(e['to'][k] for e in out) for k in range(3)]
    d = [8 - (lo[0] + up[0]) / 2, -lo[1], 8 - (lo[2] + up[2]) / 2]
    for e in out:
        e['from'] = [eat.r4(v + d[k]) for k, v in enumerate(e['from'])]
        e['to'] = [eat.r4(v + d[k]) for k, v in enumerate(e['to'])]
        if 'rotation' in e:
            e['rotation']['origin'] = [eat.r4(v + d[k]) for k, v in enumerate(e['rotation']['origin'])]
    # mieng nho thi phong len cho de thay khi cam
    size = max(up[0] - lo[0], up[1] - lo[1], up[2] - lo[2])
    fac = min(2.5, max(1.0, 8.0 / size))
    for e in out:
        for key in ('from', 'to'):
            v = e[key]
            e[key] = [eat.r4(8 + (v[0] - 8) * fac), eat.r4(v[1] * fac), eat.r4(8 + (v[2] - 8) * fac)]
        if 'rotation' in e:
            v = e['rotation']['origin']
            e['rotation']['origin'] = [eat.r4(8 + (v[0] - 8) * fac), eat.r4(v[1] * fac), eat.r4(8 + (v[2] - 8) * fac)]
    tex = dict(full['textures'])
    if pattern and box:
        tex['in'] = 'vn4:block/m/ruot_' + pattern
    if i not in PICK:
        turn(out)
    disp = copy.deepcopy(full['display'])
    return {"parent": full.get('parent', 'minecraft:block/block'), "textures": tex, "elements": out, "display": disp}


def bitten(piece, k):
    """Mieng banh cam tay bi can dan (can tu phia +x, mep rang cua)."""
    mdl = copy.deepcopy(piece)
    els = mdl['elements']
    x0 = min(e['from'][0] for e in els)
    x1 = max(e['to'][0] for e in els)
    z0 = min(e['from'][2] for e in els)
    z1 = max(e['to'][2] for e in els)
    w = x1 - x0
    strip = (z1 - z0) / 5.0
    # luon chua lai it nhat 1/3 de mieng banh khong dut doi
    cuts = [max(x1 - w * 0.22 * k + n * w, x0 + 0.35 * w) for n in eat.NOTCH]
    cross = ([x0, 0, z0], [x1, max(q['to'][1] for q in els), z1]) if 'in' in mdl['textures'] else None
    out = []
    for i, e in enumerate(els):
        f, t = e['from'], e['to']
        if not e['faces']:
            continue
        inset = (i % 9) * 0.02
        if eat.rotated(e):
            j = min(4, max(0, int(((f[2] + t[2]) / 2 - z0) / strip)))
            c = eat.clip_rotated(e, cuts[j] + inset, cross)
            if c is not None:
                out.append(c)
            continue
        flat_top = t[1] - f[1] < 0.2  # lop hoa van mong: cat lui vao de khong chia ra ngoai than banh
        for a, b, j in eat.segments(f[2], t[2], z0, strip):
            xe = min(t[0], cuts[j] + inset - (0.15 * w if flat_top else 0.0))
            if xe - f[0] < 0.3:
                continue
            nf, nt = [f[0], f[1], eat.r4(a)], [eat.r4(xe), t[1], eat.r4(b)]
            c = copy.deepcopy(e)
            c['from'], c['to'] = nf, nt
            for face, fd in c['faces'].items():
                if 'uv' in fd and face != 'east':
                    fd['uv'] = eat.sub_uv(face, f, t, nf, nt, fd['uv'])
            if xe < t[0] - 1e-6:
                if cross:
                    c['faces']['east'] = {'uv': eat.cross_uv('east', nf, nt, cross), 'texture': '#in'}
                eat.fill_sides(c, cross)
            if cross:
                # mat lo ra giua cac dai can phai la ruot banh, khong phai vo
                if nf[2] > f[2] + 1e-3:
                    c['faces']['north'] = {'uv': eat.cross_uv('north', nf, nt, cross), 'texture': '#in'}
                if nt[2] < t[2] - 1e-3:
                    c['faces']['south'] = {'uv': eat.cross_uv('south', nf, nt, cross), 'texture': '#in'}
            if xe >= t[0] - 1e-6 and 'east' not in c['faces']:
                c['faces']['east'] = dict(next(iter(c['faces'].values())))
            out.append(c)
    mdl['elements'] = eat.grounded(out)
    return mdl


def main():
    eat.write_patterns(path('textures/block/m'))
    with open(os.path.join(ROOT, 'src/main/java/vn/vietnam4/ItemData.java'), encoding='utf-8') as f:
        defs = {d.group(1): float(d.group(3)) for d in DEF_RE.finditer(f.read()) if int(d.group(2)) >= 0}
    done = []
    scales = normalize.load_scale()
    for i, secs in defs.items():
        rp, ip = path('models/block/%s_dat.json' % i), path('models/item/%s.json' % i)
        if i.endswith('_mieng') or not os.path.exists(rp):
            continue
        ref, full = normalize.unfit(jread(rp), scales.get(i + '_dat')), jread(ip)
        stages = []
        for k in (1, 2):
            st = eat.stage(full, k, i, ref)
            stages.append({"parent": full.get('parent', 'minecraft:block/block'), "textures": st['textures'],
                           "elements": st['elements'], "display": full['display']})
        write_item(i, secs, full, stages)
        done.append(i)
    for i in feast.SLICEABLE:
        sid = i + '_mieng'
        piece = slice_model(i, jread(path('models/item/%s.json' % i)),
                            normalize.unfit(jread(path('models/block/%s_dat.json' % i)), scales.get(i + '_dat')))
        stages = [bitten(piece, 1), bitten(piece, 2)]
        jwrite(path('models/item/%s.json' % sid), piece)
        imgs = write_item(sid, defs[sid], piece, stages)
        imgs[0].save(path('textures/item/icon/%s.png' % sid))
        flat(sid, 'vn4:item/icon/' + sid)
        done.append(sid)
    print(len(done), 'mon co animation an')
    missing = [i for i, s in defs.items() if i not in done and s > 0]
    print('an duoc ma chua co:', missing)


if __name__ == '__main__':
    main()
