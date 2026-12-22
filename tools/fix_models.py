#!/usr/bin/env python3
"""Sua loi khien client hien khoi tim-den (idempotent):
  - khoi khong co mat nao (Minecraft tu choi ca mo hinh)
  - mo hinh tron texture cua 2 atlas block/ va item/
va cho mon an hien icon 2D khi o tui do, nam duoi dat, treo khung (gui / ground / fixed)."""
import glob
import json
import os
import shutil

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/main/resources/assets/vn4')
FLAT = ['gui', 'ground', 'fixed']


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jwrite(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    empty = mixed = flat = 0
    for p in glob.glob(os.path.join(A, 'models/**/*.json'), recursive=True):
        m = jread(p)
        changed = False
        els = m.get('elements')
        if els and any(not e.get('faces') for e in els):
            m['elements'] = [e for e in els if e.get('faces')]
            empty += 1
            changed = True
        tex = m.get('textures', {})
        kinds = {v.split(':')[-1].split('/')[0] for v in tex.values() if not v.startswith('#')}
        if {'block', 'item'} <= kinds and os.sep + 'item' + os.sep in p:
            for k, v in list(tex.items()):
                if v.startswith('vn4:block/'):
                    name = 'mix_' + v.rsplit('/', 1)[1]
                    shutil.copyfile(os.path.join(A, 'textures', v[4:] + '.png'),
                                    os.path.join(A, 'textures/item', name + '.png'))
                    tex[k] = 'vn4:item/' + name
            mixed += 1
            changed = True
        if changed:
            jwrite(p, m)
    for p in glob.glob(os.path.join(A, 'items/*.json')):
        m = jread(p).get('model', {})
        if m.get('type') != 'minecraft:select' or m.get('property') != 'minecraft:display_context':
            continue
        name = os.path.basename(p)[:-5]
        food = os.path.exists(os.path.join(A, 'models/item/%s_b1.json' % name)) or \
            (name.endswith('_dat') and name not in ('noi_dat', 'co_dat'))
        if food and m['cases'][0]['when'] != FLAT:
            d = jread(p)
            d['model']['cases'][0]['when'] = FLAT
            jwrite(p, d)
            flat += 1
    print('khoi 0 mat: %d mo hinh, tron atlas: %d, icon 2D: %d' % (empty, mixed, flat))


if __name__ == '__main__':
    main()
