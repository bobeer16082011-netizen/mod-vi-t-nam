"""Giai doan 1: sinh mo hinh an dan (bites 1..3) va ha thap (drop 1..2) cho 25 mon *_dat, blockstate moi, loot chi roi khi chua an.
Idempotent: chay lai nhieu lan van ra cung ket qua (khong sua mo hinh goc NAME_dat.json)."""
import copy, glob, json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources')
BLOCK = os.path.join(ROOT, 'assets', 'vn4', 'models', 'block')
STATES = os.path.join(ROOT, 'assets', 'vn4', 'blockstates')
LOOT = os.path.join(ROOT, 'data', 'vn4', 'loot_table', 'blocks')
DROP_PX = [0.0, 5.3, 10.5, 8.0, 1.5]
SKIP = {'noi_dat', 'co_dat'}
HAND = {'ca_kho_dat': 4}  # nac an ve tay (Blockbench), chi sinh ban ha thap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eat  # noqa: E402
import normalize  # noqa: E402


def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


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
    eat.write_patterns(os.path.join(ROOT, 'assets', 'vn4', 'textures', 'block', 'm'))
    n = 0
    scales = normalize.load_scale()
    for path in sorted(glob.glob(os.path.join(BLOCK, '*_dat.json'))):
        base = os.path.basename(path)[:-5]
        if base in SKIP:
            continue
        model = json.load(open(path, encoding='utf-8'))
        top = HAND.get(base, 3)
        for d in range(len(DROP_PX)):
            for b in range(top + 1):
                if d == 0 and (b == 0 or base in HAND):
                    continue
                if base in HAND and b:
                    m = json.load(open(os.path.join(BLOCK, name(base, 0, b) + '.json'), encoding='utf-8'))
                else:
                    # nac an tinh tren kich co goc roi thu lai theo tools/scale.json
                    rec = scales.get(base)
                    m = normalize.fit(eat.stage(normalize.unfit(model, rec), b, base[:-4]), rec) if b else model
                if d:
                    m = lower(m, DROP_PX[d])
                dump(os.path.join(BLOCK, name(base, d, b) + '.json'), m)
                n += 1
        variants = {}
        for d in range(len(DROP_PX)):
            for b in range(top + 1):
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
