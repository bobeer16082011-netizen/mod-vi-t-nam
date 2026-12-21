#!/usr/bin/env python3
"""He thong bay co (idempotent): vat pham mieng cat (X_mieng) cho cac mon cat duoc bang dao, lang, mo hinh,
tag tuong thich (farmersdelight:feasts, c:foods/edible_when_placed)."""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'src/main/resources')
JAVA = os.path.join(ROOT, 'src/main/java/vn/vietnam4')
SLICEABLE = ['banh_chung', 'banh_tro', 'banh_trung_thu', 'gio_cha', 'thit_dong', 'banh_flan', 'banh_day', 'banh_mi']
DEF_RE = re.compile(r'new Def\("(\w+)", "([^"]*)", "(\w+)", new String\[\]\{[^}]*\}, \d+, (-?\d+), ([\d.]+)f,')


def jwrite(p, d, indent=1, nl=True):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, indent=indent, ensure_ascii=False) + ('\n' if nl else ''))


def jread(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def jstr(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def dish_defs():
    s = open(os.path.join(JAVA, 'ItemData.java'), encoding='utf-8').read()
    return {m.group(1): (m.group(2), m.group(3), int(m.group(4)), float(m.group(5))) for m in DEF_RE.finditer(s)}


def add_defs(defs):
    p = os.path.join(JAVA, 'ItemData.java')
    s = open(p, encoding='utf-8').read()
    marker = '\n    };\n\n    static final String[] RAW'
    assert marker in s
    new = []
    for i in SLICEABLE:
        name, col, nut, sat = defs[i]
        sid = i + '_mieng'
        if 'new Def("%s"' % sid in s:
            continue
        new.append('        new Def(%s, %s, %s, new String[]{%s, %s}, 1, %d, %sf, false, 1.6f, "eat", "", false, 0, false, "")'
                   % (jstr(sid), jstr('Miếng ' + name[0].lower() + name[1:]), jstr(col),
                      jstr('Cắt từ món bày trên bàn bằng dao'), jstr('Ăn ngay: chuột phải'),
                      max(2, (nut + 2) // 3), round(sat / 3.0, 1)))
    if new:
        s = s.replace(marker, ',\n' + ',\n'.join(new) + marker)
        open(p, 'w', encoding='utf-8').write(s)
    return len(new)


def add_assets(defs):
    for i in SLICEABLE:
        sid = i + '_mieng'
        jwrite(os.path.join(RES, 'assets/vn4/items/%s.json' % sid),
               {"model": {"type": "minecraft:model", "model": "vn4:item/" + sid}})
        jwrite(os.path.join(RES, 'assets/vn4/models/item/%s.json' % sid),
               {"parent": "minecraft:item/generated", "textures": {"layer0": "vn4:item/icon/%s_b2" % i}})
    for f, pre in (('vi_vn.json', 'Miếng '), ('en_us.json', 'Slice of ')):
        p = os.path.join(RES, 'assets/vn4/lang', f)
        d = jread(p)
        for i in SLICEABLE:
            name = defs[i][0]
            d['item.vn4.%s_mieng' % i] = pre + (name[0].lower() + name[1:] if pre == 'Miếng ' else name)
        jwrite(p, d)


def add_tags():
    blocks = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(RES, 'assets/vn4/models/block/*_dat.json'))
                    if os.path.basename(p)[:-5] not in ('noi_dat', 'co_dat'))
    jwrite(os.path.join(RES, 'data/farmersdelight/tags/block/feasts.json'),
           {"replace": False, "values": ["vn4:" + b for b in blocks]}, indent=2, nl=False)
    jwrite(os.path.join(RES, 'data/c/tags/item/foods/edible_when_placed.json'),
           {"replace": False, "values": ["vn4:" + b for b in blocks]}, indent=2, nl=False)
    return len(blocks)


if __name__ == '__main__':
    defs = dish_defs()
    n = add_defs(defs)
    add_assets(defs)
    print('def moi:', n, '| khoi bay co trong tag:', add_tags())
