import base64, io, json, os, re, glob, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gal import start, run, dec, H
from playwright.sync_api import sync_playwright
R = '/home/claude/mod-vi-t-nam'
A = R + '/src/main/resources/assets/vn4'
J = lambda p: json.load(open(p, encoding='utf-8'))
W = lambda p, d: json.dump(d, open(p, 'w'), separators=(',', ':'))
r3 = lambda v: round(v, 3)
PAL = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in 'FCE4A6 E5A93C 9E5B17 FFFFFF EAE6DF B8B0A4 F2A68D C95B42 7A291D 8CD656 4A9E28 225914 D9822B 7D3C12 381708 F0F4F8 9FB3C8 334E68'.split()]
os.makedirs(A + '/textures/block/food', exist_ok=True)
y0 = lambda n: min(e['from'][1] for e in J(f'{A}/models/block/{n}.json')['elements'])
DROP = {d: r3(y0(f'banh_mi_dat_d{d}') - y0('banh_mi_dat')) for d in range(1, 5)}
print('drop', DROP)
assert all(v < 0 for v in DROP.values())

def model(r, display=None):
    for k, u in r['png'].items():
        open(f'{A}/textures/block/food/{k}.png', 'wb').write(dec(u))
    m = r['model']
    m['textures'] = {k: v.replace('vn4:item/food/', 'vn4:block/food/') for k, v in m['textures'].items()}
    if display:
        m['display'] = display
    return m

def shot(r):
    return Image.open(io.BytesIO(dec(r['shot']))).convert('RGBA')

def icon(name, img, size):
    p = f'{A}/models/item/{name}_2d.json'
    if not os.path.exists(p):
        return
    path = J(p)['textures']['layer0'].split(':')[1]
    x0, t, x1, b = img.getbbox()
    cx, cy = (x0 + x1) / 2, (t + b) / 2
    c = img.crop((round(cx - size / 2), round(cy - size / 2), round(cx + size / 2), round(cy + size / 2))).convert('RGBa').resize((30, 30), Image.BOX).convert('RGBA')
    px = c.load()
    for y in range(30):
        for x in range(30):
            r, g, b_, a = px[x, y]
            px[x, y] = (0, 0, 0, 0) if a < 90 else min(PAL, key=lambda q: 2 * (q[0] - r) ** 2 + 4 * (q[1] - g) ** 2 + 3 * (q[2] - b_) ** 2) + (255,)
    out = Image.new('RGBA', (32, 32))
    out.paste(c, (1, 1))
    out.save(f'{A}/textures/{path}.png')

def side(img):
    x0, t, x1, b = img.getbbox()
    return max(x1 - x0, b - t)

def display(name, base):
    for n in (name, base):
        p = f'{A}/models/item/{n}.json'
        if os.path.exists(p) and 'display' in J(p):
            return J(p)['display']

def suffixes(name):
    return sorted(m.group(1) or '' for f in os.listdir(A + '/models/item') if (m := re.fullmatch(name + r'(_b\d)?\.json', f)))

with sync_playwright() as p:
    br, pg = start(p)
    ids = pg.evaluate('DOT1.names')
    outline, maxb, missing = {}, {}, []
    for i in ids:
        bs = f'{A}/blockstates/{i}_dat.json'
        if not os.path.exists(bs):
            continue
        parsed = []
        for n in sorted(set(re.findall(r'vn4:block/(\w+)', open(bs).read()))):
            m = re.fullmatch(i + r'_dat(_drip)?(?:_d(\d))?(?:_b(\d))?', n)
            if m:
                parsed.append((n, bool(m[1]), int(m[2] or 0), int(m[3] or 0)))
            else:
                missing.append(n)
        maxb[i] = max(b for *_, b in parsed) or 3
        cache = {}
        for n, drip, d, b in parsed:
            if (drip, b) not in cache:
                cache[drip, b] = run(pg, i, k=b, max=maxb[i], drip=drip, quick=True)
            m = model(json.loads(json.dumps(cache[drip, b])))
            if d:
                for e in m['elements']:
                    for key in ('from', 'to'):
                        e[key][1] = r3(e[key][1] + DROP[d])
                    if 'rotation' in e:
                        e['rotation']['origin'][1] = r3(e['rotation']['origin'][1] + DROP[d])
            W(f'{A}/models/block/{n}.json', m)
        els = cache[False, 0]['model']['elements']
        outline[i + '_dat'] = [r3(max(0, min(e['from'][a] for e in els))) for a in range(3)] + [r3(min(16, max(e['to'][a] for e in els))) for a in range(3)]
        print(i, len(parsed), flush=True)
    for name in ids:
        if name == 'bat_com':
            continue
        sufs = suffixes(name)
        if not sufs:
            missing.append(name)
            continue
        mx = maxb.get(name) or max(int(s[2:] or 0) for s in sufs) or 2
        size = None
        for s in sufs:
            k = int(s[2:] or 0)
            r = run(pg, name, k=k, max=mx, drip=False)
            icon_r = run(pg, name, drip=True) if name == 'ca_phe' and not k else r
            img = shot(icon_r)
            size = size or side(img)
            W(f'{A}/models/item/{name}{s}.json', model(r, display(name + s, name)))
            icon(name + s, img, size)
    for s, o in {'': {}, '_an4': dict(noStick=True), '_an3': dict(noStick=True, k=1), '_an2': dict(noStick=True, k=2), '_an1': dict(noStick=True, k=3), '_an0': dict(noStick=True, k=4)}.items():
        r = run(pg, 'bat_com', max=3, **o)
        if not s:
            img = shot(r)
            icon('bat_com', img, side(img))
        W(f'{A}/models/item/bat_com{s}.json', model(r, display('bat_com' + s, 'bat_com')))
    br.close()
top = 6.25
for f in glob.glob(A + '/models/item/bat_com_p_*.json'):
    d = J(f)
    els = d.get('elements')
    if not els:
        continue
    dy = top - 0.1 - min(e['from'][1] for e in els)
    if abs(dy) > 0.05:
        for e in els:
            for key in ('from', 'to'):
                e[key][1] = r3(e[key][1] + dy)
            if 'rotation' in e and 'origin' in e['rotation']:
                e['rotation']['origin'][1] = r3(e['rotation']['origin'][1] + dy)
        W(f, d)
p = R + '/src/main/java/vn/vietnam4/Decor.java'
s = open(p, encoding='utf-8').read()
for i, v in outline.items():
    s, n = re.subn(r'new Entry\("%s",[^)]*\)' % i, 'new Entry("%s", %s)' % (i, ', '.join(str(float(x)) for x in v)), s)
    if n != 1:
        print('khong co entry', i)
open(p, 'w', encoding='utf-8').write(s)
refs = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(A + '/**/*.json', recursive=True))
gone = [f for f in glob.glob(A + '/textures/block/m/*_bb.png') if 'block/m/' + os.path.basename(f)[:-4] + '"' not in refs]
for f in gone:
    os.remove(f)
print('xoa', len(gone), 'thieu', missing)
