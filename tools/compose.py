#!/usr/bin/env python3
"""Do noi that 2 o, ghep tu cac mo hinh da co (khong ve moi):
 - chong tre, phan go: keo dai theo z thanh hai nua (foot o gan nguoi dat, head o xa)
 - tu go: keo cao theo y; ke sach: chong hai ke; bo ban ghe: ghe_tre (foot) + ban_tre (head)
Ghi mo hinh NAME_foot / NAME_head, blockstate (part=single giu ngoai hinh cu) va loot (chi phan khong phai head roi do).
Chay lai nhieu lan van ra cung ket qua.
"""
import copy
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import eat  # noqa: E402
import normalize as N  # noqa: E402

RES = os.path.join(HERE, '..', 'src', 'main', 'resources')
STATES = os.path.join(RES, 'assets', 'vn4', 'blockstates')
LOOT = os.path.join(RES, 'data', 'vn4', 'loot_table', 'blocks')
# mat vuong goc voi truc (mat o dau nho, mat o dau lon)
ENDS = {1: ('down', 'up'), 2: ('north', 'south')}
LONG = 6.0


def span(el, a, lo, hi, src, offset=0.0):
    """Ban sao cua `el` chiem [lo, hi] tren truc a; uv cat tu doan [src, src+dai] cua phan tu goc (khong keo gian)."""
    out = copy.deepcopy(el)
    f, t = el['from'], el['to']
    out['from'][a], out['to'][a] = round(lo - offset, 4), round(hi - offset, 4)
    length = hi - lo
    if length < t[a] - f[a] - 1e-4:
        nf, nt = list(f), list(t)
        nf[a], nt[a] = src, src + length
        for face, d in out['faces'].items():
            if face not in ENDS[a]:
                d['uv'] = [round(v, 4) for v in eat.sub_uv(face, f, t, nf, nt, d['uv'])]
    return out


def halves(el, a, lo, hi):
    """Chia phan tu (o he 0..32, tu lo den hi) thanh (foot, head)."""
    f, t = el['from'][a], el['to'][a]
    size = t - f
    if hi <= 16:
        return [span(el, a, lo, hi, f)], []
    if lo >= 16:
        return [], [span(el, a, lo, hi, f, 16)]
    near = span(el, a, lo, 16, f)
    far = span(el, a, 16, hi, max(f, t - (hi - 16)), 16)
    # hai mat o cho noi nam ben trong, bo di
    near['faces'].pop(ENDS[a][1], None)
    far['faces'].pop(ENDS[a][0], None)
    return ([near] if size else []), [far]


def stretch(model, a, slats=None):
    foot, head = [], []
    rows = [e for e in model['elements'] if slats and re.match(slats, e.get('name') or '')]
    for e in model['elements']:
        if e in rows:
            continue
        f, t = e['from'][a], e['to'][a]
        if t <= 8:
            pieces = halves(e, a, f, t)
        elif f >= 8:
            pieces = halves(e, a, f + 16, t + 16)
        elif t - f >= LONG:
            pieces = halves(e, a, f, t + 16)
        else:
            pieces = halves(e, a, f + 8, t + 8)
        foot += pieces[0]
        head += pieces[1]
    if rows:
        start, depth = rows[0]['from'][a], rows[0]['to'][a] - rows[0]['from'][a]
        end = rows[-1]['to'][a] + 16
        gap = rows[1]['from'][a] - rows[0]['from'][a]
        count = int((end - start - depth) / gap) + 1
        gap = (end - start - depth) / (count - 1)
        for i in range(count):
            e = copy.deepcopy(rows[i % len(rows)])
            e['name'] = 'nan%d' % i
            lo = start + i * gap
            e['from'][a], e['to'][a] = e['from'][a], e['from'][a] + depth
            pieces = halves(e, a, lo, lo + depth)
            foot += pieces[0]
            head += pieces[1]
    out = []
    for part in (foot, head):
        m = copy.deepcopy(model)
        m.pop('groups', None)
        m['elements'] = part
        out.append(m)
    return out


def block(name):
    return N.jread(os.path.join(N.BLOCK, name + '.json'))


def states(name, foot, head, foot_turn=0):
    variants = {}
    for i, f in enumerate(['north', 'east', 'south', 'west']):
        for part, model, turn in (('single', name, 0), ('foot', foot, foot_turn), ('head', head, 0)):
            v = {'model': 'vn4:block/' + model}
            y = (90 * i + turn) % 360
            if y:
                v['y'] = y
            variants['facing=%s,part=%s' % (f, part)] = v
    N.jwrite(os.path.join(STATES, name + '.json'), {'variants': variants})
    lp = os.path.join(LOOT, name + '.json')
    loot = N.jread(lp)
    head_only = {'condition': 'minecraft:block_state_property', 'block': 'vn4:' + name, 'properties': {'part': 'head'}}
    conds = [c for c in loot['pools'][0].get('conditions', []) if c.get('condition') != 'minecraft:inverted']
    conds.append({'condition': 'minecraft:inverted', 'term': head_only})
    loot['pools'][0]['conditions'] = conds
    N.jwrite(lp, loot)


def trays():
    """Am chen, bat dua ha theo mat ban nhu cac mon (DROP 1..4, cung bang voi FoodDatBlock.DROP_PX)."""
    for name in ('am_chen', 'bat_dua'):
        model = block(name)
        variants = {}
        for d, px in enumerate([0.0, 5.3, 10.5, 8.0, 1.5]):
            low = name
            if d:
                low = '%s_d%d' % (name, d)
                m = copy.deepcopy(model)
                for e in m['elements']:
                    for p in (e['from'], e['to']) + ((e['rotation']['origin'],) if 'rotation' in e else ()):
                        p[1] = round(p[1] - px, 4)
                N.jwrite(os.path.join(N.BLOCK, low + '.json'), m)
            for i, f in enumerate(['north', 'east', 'south', 'west']):
                v = {'model': 'vn4:block/' + low}
                if i:
                    v['y'] = 90 * i
                variants['drop=%d,facing=%s' % (d, f)] = v
        N.jwrite(os.path.join(STATES, name + '.json'), {'variants': variants})


def main():
    trays()
    for name, a, slats in (('choung_tre', 2, r'nan\d+$'), ('phan_go', 2, None), ('tu_go', 1, None)):
        foot, head = stretch(block(name), a, slats)
        N.jwrite(os.path.join(N.BLOCK, name + '_foot.json'), foot)
        N.jwrite(os.path.join(N.BLOCK, name + '_head.json'), head)
        states(name, name + '_foot', name + '_head')
    states('ke_sach', 'ke_sach', 'ke_sach')
    states('bo_ban_ghe', 'ghe_tre', 'ban_tre', foot_turn=180)
    for n in ('choung_tre_foot', 'choung_tre_head', 'phan_go_foot', 'phan_go_head', 'tu_go_foot', 'tu_go_head',
              'ke_sach', 'ghe_tre', 'ban_tre', 'bo_ban_ghe', 'choung_tre', 'phan_go', 'tu_go', 'ban_tra'):
        lo, hi = N.bounds(block(n))
        print(n, len(block(n)['elements']), [round(max(0, v), 2) for v in lo], [round(min(16, v), 2) for v in hi])


if __name__ == '__main__':
    main()
