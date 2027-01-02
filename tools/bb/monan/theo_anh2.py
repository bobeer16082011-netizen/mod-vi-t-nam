"""Dung 10 mon theo anh trong Blockbench (mc3.js) roi ghi vao mod.
python3 -I build3.py <repo> [mon ...] [--write]
Can may chu phuc vu Blockbench ban web o 127.0.0.1:8765."""
import base64, glob, io, json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(sys.argv[1])
WRITE = '--write' in sys.argv
OUT = os.environ.get('MONAN_OUT', HERE)
BASE = 'src/main/resources/assets/vn4/'
A = REPO + '/' + BASE
OLD = '09fedf8'
DISHES = 'banh_mi suong_sao gio_cha goi_cuon nem_ran nuoc_mia ruou_nep thit_dong xoi bun_bo_hue pho banh_day mut_tet banh_tet mam_com bat_com doi_dua ca_kho canh_kho_qua banh_cuon banh_tro banh_xeo bun_cha thot_gio thot_dong banh_chung banh_chung_ran bun_dau khoai_nuong mam_ngu_qua nuoc_mam thot_chung'.split()
ONLY = [a for a in sys.argv[2:] if not a.startswith('--')] or DISHES
NAMES = dict(re.findall(r'new Dish\(\d+, "(\w+)", "([^"]+)"', open(REPO + '/src/main/java/vn/vietnam4/Dishes.java', encoding='utf-8').read()))
dec = lambda u: base64.b64decode(u.split(',')[1])

def old_json(p):
    r = subprocess.run(['git', '-C', REPO, 'show', f'{OLD}:{BASE}{p}'], capture_output=True)
    return json.loads(r.stdout) if r.returncode == 0 else None

def y0(n): return min(e['from'][1] for e in old_json(f'models/block/{n}.json')['elements'])
DROP = {d: round(y0(f'banh_mi_dat_d{d}') - y0('banh_mi_dat'), 3) for d in range(1, 5)}

def names(folder, pattern):
    return sorted(os.path.basename(p)[:-5] for p in glob.glob(f'{A}models/{folder}/*.json') if re.fullmatch(pattern, os.path.basename(p)[:-5]))

OWNDP = {'mam_ngu_qua', 'nuoc_mam', 'mam_com', 'bat_com', 'doi_dua', 'nuoc_mia', 'ruou_nep'}
THOT = {'thot_gio': 'gio_cha', 'thot_dong': 'thit_dong', 'thot_chung': 'banh_chung'}

def plan(dish):
    files, drops = [], []
    if dish in THOT:
        return [dict(key=f'item/chopping_board/{THOT[dish]}/{k}', k=k, max=4, raw=True, shot=k in (0, 3)) for k in range(5)], []
    if dish == 'mam_ngu_qua':
        return [dict(key='block/mam_ngu_qua', k=0, max=3, shot=True, bbmodel=True, raw=True), dict(key='item/mam_ngu_qua', k=0, max=3, raw=True, item=True, shot=True)], []
    if dish == 'nuoc_mam':
        return [dict(key='item/nuoc_mam', k=0, max=3, raw=True, item=True, shot=True, bbmodel=True)], []
    if dish == 'mam_com':
        return [dict(key='block/mam_com', k=0, max=3, shot=True, bbmodel=True, raw=True), dict(key='item/mam_com', k=0, max=3, raw=True, item=True, shot=True)], []
    if dish in ('bat_com', 'doi_dua', 'banh_tet'):
        return [dict(key='item/' + dish, k=0, max=3, raw=True, item=True, shot=True, bbmodel=True)], []
    for n in names('block', dish + r'_dat(_drip)?(_d\d)?(_b\d)?'):
        if re.search(r'_d\d', n):
            drops.append(n)
            continue
        k = int(n[-1]) if re.search(r'_b\d$', n) else 0
        files.append(dict(key='block/' + n, k=k, max=3, drip='_drip' in n, shot=n == dish + '_dat', bbmodel=n == dish + '_dat'))
    for stem, mieng in ((dish, False), (dish + '_mieng', True)):
        found = names('item', stem + r'(_b\d)?')
        mx = max([int(n[-1]) for n in found if re.search(r'_b\d$', n)] or [2])
        for n in found:
            k = int(n[-1]) if re.search(r'_b\d$', n) else 0
            files.append(dict(key='item/' + n, k=k, max=max(mx, 3) if not mieng else mx, item=True, mieng=mieng, shot=True))
    return files, drops

def icon(shot, side):
    x0, t, x1, b = shot.getbbox()
    cx, cy = (x0 + x1) / 2, (t + b) / 2
    c = shot.crop((round(cx - side / 2), round(cy - side / 2), round(cx + side / 2), round(cy + side / 2)))
    c = c.convert('RGBa').resize((30, 30), Image.BOX).convert('RGBA')
    px = c.load()
    for y in range(30):
        for x in range(30):
            r, g, b_, a = px[x, y]
            px[x, y] = (0, 0, 0, 0) if a < 80 else (r, g, b_, 255 if a > 190 else a)
    out = Image.new('RGBA', (32, 32))
    out.paste(c, (1, 1))
    return out

def head_json(p):
    r = subprocess.run(['git', '-C', REPO, 'show', f'HEAD:{BASE}{p}'], capture_output=True)
    return json.loads(r.stdout) if r.returncode == 0 else None

def display(dish, name, mieng):
    if dish in OWNDP or dish in THOT:
        d = head_json(f'models/item/{name}.json') or head_json(f'models/item/{dish}.json')
    elif mieng or dish == 'ca_phe':
        d = old_json(f'models/item/{name}.json') or old_json(f'models/item/{dish}.json')
    else:
        d = old_json('models/item/thit_dong.json')
    return (d or {}).get('display')

cards, outline = [], {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 1500, 'height': 1000})
    pg.goto('http://127.0.0.1:8765/index.html')
    pg.wait_for_function('window.Blockbench && window.Formats && window.Formats.java_block && window.Preview && Preview.selected', timeout=90000)
    pg.add_script_tag(path=f'{HERE}/theo_anh2.js')
    for dish in ONLY:
        files, drops = plan(dish)
        res = pg.evaluate('a => DOT3.dish(a[0], a[1])', [dish, files])
        tex = Image.open(io.BytesIO(dec(res['url']))).convert('RGBA')
        ref = f'vn4:block/food/{dish}_anh'
        models, shots = {}, {}
        for f in files:
            r = res['files'][f['key']]
            m = {'parent': 'minecraft:block/block', 'textures': {'0': ref, 'particle': ref}, 'elements': r['elements']}
            folder, n = f['key'].split('/', 1)
            if folder == 'item':
                dp = display(dish, n, f.get('mieng'))
                if dp:
                    m['display'] = dp
            models[f['key']] = m
            if r.get('shot'):
                passes = [Image.open(io.BytesIO(dec(u))).convert('RGBA') for u in r['shot']]
                for extra in passes[1:]:
                    passes[0].alpha_composite(extra)
                shots[f['key']] = passes[0]
            if r.get('bbmodel'):
                os.makedirs(f'{OUT}/bbmodel', exist_ok=True)
                open(f'{OUT}/bbmodel/{dish}.bbmodel', 'w').write(r['bbmodel'] if isinstance(r['bbmodel'], str) else json.dumps(r['bbmodel']))
        if dish == 'canh_kho_qua':
            for f in files:
                if f['key'].startswith('block/') and f['k'] < 3:
                    m = models[f['key']]
                    m['textures']['s'] = 'vn4:block/food/hoi'
                    for q, (x0, z0, x1, z1, fs) in enumerate([(4.0, 7.0, 10.0, 7.0, ('north', 'south')), (6.5, 9.5, 12.5, 9.5, ('north', 'south')), (9.0, 4.0, 9.0, 10.0, ('west', 'east'))]):
                        m['elements'].append({'from': [x0, 4.8, z0], 'to': [x1, 12.8, z1], 'shade': False, 'faces': {d: {'uv': [0, 0, 16, 16], 'texture': '#s'} for d in fs}})
        if dish == 'khoai_nuong':
            for f in files:
                if f['key'].startswith('block/') and f['k'] < 3:
                    m = models[f['key']]
                    m['textures']['s'] = 'vn4:block/food/hoi'
                    for x0, z0, x1, z1, fs in [(4.0, 9.5, 10.0, 9.5, ('north', 'south')), (7.5, 5.0, 13.5, 5.0, ('north', 'south')), (8.0, 8.0, 8.0, 13.0, ('west', 'east'))]:
                        m['elements'].append({'from': [x0, 3.2, z0], 'to': [x1, 11.2, z1], 'shade': False, 'faces': {d: {'uv': [0, 0, 16, 16], 'texture': '#s'} for d in fs}})
        for n in drops:
            m = json.loads(json.dumps(models['block/' + re.sub(r'_d\d', '', n)]))
            dy = DROP[int(re.search(r'_d(\d)', n)[1])]
            for e in m['elements']:
                e['from'][1] = round(e['from'][1] + dy, 3)
                e['to'][1] = round(e['to'][1] + dy, 3)
                if 'rotation' in e:
                    e['rotation']['origin'][1] = round(e['rotation']['origin'][1] + dy, 3)
            models['block/' + n] = m
        icons = {}
        for key, sh in shots.items():
            if dish in THOT or (dish == 'mam_com' and key.startswith('block/')):
                cards.append((key.split('/', 1)[1], sh, icon(sh, max(sh.getbbox()[2] - sh.getbbox()[0], sh.getbbox()[3] - sh.getbbox()[1]))))
        for stem in (() if dish in THOT else (dish, dish + '_mieng')):
            if 'item/' + stem not in shots:
                continue
            bb = shots['item/' + stem].getbbox()
            side = max(bb[2] - bb[0], bb[3] - bb[1])
            for key, s in shots.items():
                if re.fullmatch('item/' + stem + r'(_b\d)?', key):
                    icons[key[5:]] = icon(s, side)
            cards.append((stem, shots['item/' + stem], icons[stem]))
        bname = dish if dish in ('mam_com', 'mam_ngu_qua') else dish + '_dat'
        els = [e for e in models.get('block/' + bname, {}).get('elements', []) if '#s' not in str(e['faces'])]
        if not els:
            bname = None
        if bname:
            lo = [min(e['from'][a] for e in els) for a in range(3)]
            hi = [max(e['to'][a] for e in els) for a in range(3)]
            outline[bname] = [round(max(0, v), 2) for v in lo] + [round(min(16, v), 2) for v in hi]
        if WRITE:
            os.makedirs(A + 'textures/block/food', exist_ok=True)
            tex.save(A + f'textures/block/food/{dish}_anh.png')
            for key, m in models.items():
                json.dump(m, open(f'{A}models/{key}.json', 'w'), separators=(',', ':'))
            for n, im in icons.items():
                path = A + f'models/item/{n}_2d.json'
                if os.path.exists(path):
                    im.save(A + 'textures/' + json.load(open(path))['textures']['layer0'].split(':')[1] + '.png')
        print(dish, len(models), tex.size, max(len(m['elements']) for m in models.values()), flush=True)
    br.close()

def font(n, b=''):
    return ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)

for page in range(0, len(cards), 6):
    part = cards[page:page + 6]
    img = Image.new('RGB', (3 * 440, ((len(part) + 2) // 3) * 430), (232, 228, 218))
    dr = ImageDraw.Draw(img)
    for i, (n, shot, ic) in enumerate(part):
        x, y = i % 3 * 440, i // 3 * 430
        s = shot.crop(shot.getbbox())
        k = min(420 / s.width, 360 / s.height)
        s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
        img.paste(s, (x + (440 - s.width) // 2, y + 6 + (368 - s.height) // 2), s)
        big = ic.resize((64, 64), Image.NEAREST)
        dr.rectangle((x + 368, y + 358, x + 432, y + 422), fill=(198, 198, 198), outline=(90, 90, 90))
        img.paste(big, (x + 368, y + 358), big)
        stem = n.replace('_mieng', '')
        dr.text((x + 10, y + 390), ('Miếng ' if n.endswith('_mieng') else '') + NAMES.get(stem, stem), font=font(20, '-Bold'), fill=(30, 30, 30))
        dr.rectangle((x, y, x + 439, y + 429), outline=(150, 145, 135))
    img.save(f'{OUT}/anh_{page // 6 + 1}.png')

if WRITE:
    path = REPO + '/src/main/java/vn/vietnam4/Decor.java'
    s = open(path, encoding='utf-8').read()
    for i, v in outline.items():
        s, n = re.subn(r'new Entry\("%s",[^)]*\)' % i, 'new Entry("%s", %s)' % (i, ', '.join(str(float(x)) for x in v)), s)
        if n != 1:
            print('khong co entry', i)
    open(path, 'w', encoding='utf-8').write(s)
    refs = ''.join(open(f, encoding='utf-8').read() for f in glob.glob(A + '**/*.json', recursive=True))
    gone = [f for f in glob.glob(A + 'textures/block/food/*.png') if 'block/food/' + os.path.basename(f)[:-4] + '"' not in refs]
    for f in gone:
        os.remove(f)
    print('xoa texture thua', len(gone))
print('ok', len(cards))
