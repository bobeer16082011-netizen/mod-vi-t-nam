"""Giai doan 1: sinh mo hinh an dan (bites 1..3) va ha thap (drop 1..2) cho 25 mon *_dat, blockstate moi, loot chi roi khi chua an.
Idempotent: chay lai nhieu lan van ra cung ket qua (khong sua mo hinh goc NAME_dat.json)."""
import copy, glob, json, math, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources')
BLOCK = os.path.join(ROOT, 'assets', 'vn4', 'models', 'block')
STATES = os.path.join(ROOT, 'assets', 'vn4', 'blockstates')
LOOT = os.path.join(ROOT, 'data', 'vn4', 'loot_table', 'blocks')
DROP_PX = [0.0, 5.3, 10.5, 8.0]
SKIP = {'noi_dat', 'co_dat'}
BASE = {'gom', 'xanh', 'xanh_vien', 'kinh', 'sanh', 'sanh_toi', 'sanh_dai', 'noidat', 'noidat_d', 'noidat_vien',
        'khay_do', 'la_than', 'khaygo', 'lachuoi', 'nhom', 'nhom_toi', 'de_a', 'de_b'}


def pre(n):
    return re.sub(r'\d+$', '', n)


def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def stage(model, k):
    """Giu lai phan con lai sau k/3 phan da an: bo dan cac khoi o cao nhat."""
    m = copy.deepcopy(model)
    els = m['elements']
    base = [e for e in els if pre(e['name']) in BASE or e['to'][1] <= 1.6]
    food = [e for e in els if not any(e is b for b in base)]
    if not base:
        low = sorted(food, key=lambda e: e['to'][1])[:2]
        base = low
        food = [e for e in food if not any(e is b for b in base)]
    order = sorted(range(len(food)), key=lambda i: (-food[i]['to'][1], -i))
    n_remove = len(food) if k >= 3 else int(round(len(food) * k / 3.0))
    gone = {id(food[i]) for i in order[:n_remove]}
    m['elements'] = [e for e in els if id(e) not in gone]
    return m


def lower(model, px):
    m = copy.deepcopy(model)
    for e in m['elements']:
        e['from'][1] = round(e['from'][1] - px, 4)
        e['to'][1] = round(e['to'][1] - px, 4)
        r = e.get('rotation')
        if r and 'origin' in r:
            r['origin'][1] = round(r['origin'][1] - px, 4)
    return m


def name(base, d, b):
    s = base
    if d:
        s += '_d%d' % d
    if b:
        s += '_b%d' % b
    return s


def main():
    n = 0
    for path in sorted(glob.glob(os.path.join(BLOCK, '*_dat.json'))):
        base = os.path.basename(path)[:-5]
        if base in SKIP:
            continue
        model = json.load(open(path, encoding='utf-8'))
        for d in range(4):
            for b in range(4):
                if d == 0 and b == 0:
                    continue
                m = stage(model, b) if b else model
                if d:
                    m = lower(m, DROP_PX[d])
                dump(os.path.join(BLOCK, name(base, d, b) + '.json'), m)
                n += 1
        variants = {}
        for d in range(4):
            for b in range(4):
                for i, f in enumerate(['north', 'east', 'south', 'west']):
                    v = {'model': 'vn4:block/' + name(base, d, b)}
                    if i:
                        v['y'] = 90 * i
                    variants['facing=%s,bites=%d,drop=%d' % (f, b, d)] = v
        dump(os.path.join(STATES, base + '.json'), {'variants': variants})
        lp = os.path.join(LOOT, base + '.json')
        loot = json.load(open(lp, encoding='utf-8'))
        conds = [c for c in loot['pools'][0].get('conditions', []) if c.get('condition') != 'minecraft:block_state_property']
        conds.append({'condition': 'minecraft:block_state_property', 'block': 'vn4:' + base, 'properties': {'bites': '0'}})
        loot['pools'][0]['conditions'] = conds
        dump(lp, loot)
    print('models', n)


main()
