"""Dot 7 (phan 2): viet defs/pal cho ghe_dau, lu_gom, trong_ech, tho_ngoc, den_dau, den_dau_tat, long_den.
Chay mot lan; ghi tools/bb/NAME.defs.json, NAME.pal.json, NAME.anim.json (neu co dua tua dung dua)."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.path.join(HERE, '..', 'src', 'main', 'resources', 'assets', 'vn4', 'models', 'block')
R4 = lambda v: round(v, 4)


def save(name, defs, pal, frames=0, frametime=5):
    json.dump([[r[0], [R4(v) for v in r[1]], [R4(v) for v in r[2]]] + list(r[3:]) for r in defs],
              open(os.path.join(HERE, 'bb', name + '.defs.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(pal, open(os.path.join(HERE, 'bb', name + '.pal.json'), 'w', encoding='utf-8'), separators=(',', ':'))
    ap = os.path.join(HERE, 'bb', name + '.anim.json')
    if frames:
        json.dump({'frametime': frametime, 'frames': [{} for _ in range(frames)]}, open(ap, 'w'), separators=(',', ':'))
    elif os.path.exists(ap):
        os.remove(ap)
    print(name, len(defs), 'khoi')


def octo(name, w, y0, y1, mat, cx=8.0, cz=8.0, skip=''):
    """Khoi tru bat giac deu (flat-to-flat = w): 2 hop vuong goc + 2 hop xoay 45 do."""
    d = w * 0.41421356
    ym = (y0 + y1) / 2
    out = []
    for i in range(4):
        a, b = y0 + 0.003 * i, y1 - 0.003 * i
        if i == 0:
            out.append([name + '_0', [cx - w / 2, a, cz - d / 2], [cx + w / 2, b, cz + d / 2], mat, 0, skip])
        elif i == 1:
            out.append([name + '_1', [cx - d / 2, a, cz - w / 2], [cx + d / 2, b, cz + w / 2], mat, 0, skip])
        else:
            out.append([name + '_%d' % i, [cx - w / 2, a, cz - d / 2], [cx + w / 2, b, cz + d / 2], mat,
                        [1, 45 if i == 2 else -45, cx, R4(ym), cz], skip])
    return out


def box(name, f, t, mat, skip=''):
    return [name, f, t, mat, 0, skip]


def from_model(name, matfn):
    m = json.load(open(os.path.join(HERE, 'bb', name + '.src.json'), encoding='utf-8'))
    out = []
    for e in m['elements']:
        r = e.get('rotation')
        ro = 0
        if r:
            ang = r['angle']
            ang = int(ang) if ang == int(ang) else ang
            ro = ['xyz'.index(r['axis']), ang] + list(r['origin'])
        out.append([e['name'], e['from'], e['to'], matfn(e['name']), ro, ''])
    return out


def base(n):
    s = n.rstrip('0123456789')
    return s[:-1] if s.endswith('_') else s


# ---------------- ghe_dau: ghe dau dang ghe tua (go nau sam, mat dan, vien do) ----------------
def ghe_dau():
    D = []
    legs = [(1.0, 1.0), (11.0, 1.0), (1.0, 11.0), (11.0, 11.0)]
    for k, (x, z) in enumerate(legs):
        D.append(box('chan_%d_ban' % k, [x, 0, z], [x + 4, 1, z + 4], 'gomun'))
        D.append(box('chan_%d' % k, [x + 0.5, 1, z + 0.5], [x + 3.5, 7, z + 3.5], 'go'))
    D += [box('thanh_truoc', [4.5, 5, 2.4], [11.5, 7, 3.6], 'go'), box('thanh_sau', [4.5, 5, 12.4], [11.5, 7, 13.6], 'go'),
          box('thanh_trai', [2.4, 5, 4.5], [3.6, 7, 11.5], 'go'), box('thanh_phai', [12.4, 5, 4.5], [13.6, 7, 11.5], 'go'),
          box('gia_truoc', [4.5, 2.2, 2.6], [11.5, 3.2, 3.4], 'gomun'), box('gia_sau', [4.5, 2.2, 12.6], [11.5, 3.2, 13.4], 'gomun'),
          box('gia_trai', [2.6, 2.2, 4.5], [3.4, 3.2, 11.5], 'gomun'), box('gia_phai', [12.6, 2.2, 4.5], [13.4, 3.2, 11.5], 'gomun'),
          box('mat_day', [1.5, 7, 1.5], [14.5, 8.5, 14.5], 'go'),
          box('mat_dan', [3, 8.5, 3], [13, 9, 13], 'dan'),
          box('vien_truoc', [1.5, 8.5, 1.5], [14.5, 9.4, 3], 'go'), box('vien_sau', [1.5, 8.5, 13], [14.5, 9.4, 14.5], 'go'),
          box('vien_trai', [1.5, 8.5, 3], [3, 9.4, 13], 'go'), box('vien_phai', [13, 8.5, 3], [14.5, 9.4, 13], 'go'),
          box('ngoc_den', [6.7, 5.2, 2.25], [9.3, 6.8, 2.4], 'do'),
          box('ngoc_vang', [7.6, 5.7, 2.15], [8.4, 6.3, 2.25], 'vang')]
    P = {'gomun': ['241408', '33200f', '47301a', '5c4226', 'grain'], 'go': ['2e1c10', '42291a', '5c3a1f', '7a4f2a', 'grain'],
         'dan': ['9c7a44', 'bf9a5c', 'd9b878', 'f0d898', 'weave'], 'do': ['4d0c0a', '7a1612', 'a1231a', 'd04a30', 'gloss'],
         'vang': ['7a5412', 'b08420', 'dcb040', 'fcdc78', 'gloss']}
    save('ghe_dau', D, P)


# ---------------- lu_gom: chum men nau, dai men kem, nap tre dan ----------------
def lu_gom():
    D = []
    D += octo('chan', 7.2, 0, 1.2, 'men2')
    D += octo('duoi', 10.4, 1.2, 3.0, 'men')
    D += octo('bung_a', 13.2, 3.0, 5.0, 'men')
    D += octo('bung_b', 14.4, 5.0, 8.0, 'men')
    D += octo('bung_c', 13.2, 8.0, 9.6, 'men')
    D += octo('dai', 14.8, 6.1, 6.9, 'kem')
    D += octo('vai', 11.6, 9.6, 11.2, 'men')
    D += octo('co', 8.6, 11.2, 12.4, 'men2')
    D += octo('day', 9.2, 11.55, 12.0, 'day')
    D += octo('mieng', 10.0, 12.4, 13.4, 'men2')
    D += octo('nap', 9.2, 13.4, 14.2, 'nap')
    D += [box('nut', [7, 14.2, 7], [9, 15.4, 9], 'day'),
          box('tai_trai', [1.4, 9.8, 6.8], [2.6, 11.4, 9.2], 'men2'), box('tai_phai', [13.4, 9.8, 6.8], [14.6, 11.4, 9.2], 'men2')]
    P = {'men': ['3a1e10', '5a2e18', '7c4626', 'a66a38', 'gloss'], 'men2': ['2a140a', '422212', '5e341c', '7e4c2a', 'dom'],
         'kem': ['8a6c44', 'b8965e', 'dcc18a', 'f2e6b4', 'dom'], 'nap': ['6a4a22', '8c6a34', 'b08e4c', 'd6b872', 'weave'],
         'day': ['2e1e10', '46301a', '62482a', '82643c', 'rope']}
    save('lu_gom', D, P)


# ---------------- trong_ech: do dac, vien vang ----------------
def trong_ech():
    M = {'chan': 'chan', 'chan_vien': 'vang', 'than': 'do', 'gan_giua': 'vang', 'vai': 'dosam', 'tang': 'do', 'tang_gan': 'vang',
         'mat_de': 'vang', 'mat': 'vang|do|vang|vang|vang', 'mat_hoa_van': 'hoavang', 'ech_than': 'vang', 'ech_dau': 'vang', 'quai': 'vang', 'quai_b': 'vang'}
    D = from_model('trong_ech', lambda n: M[base(n)])
    P = {'do': ['5c0c16', '8c1620', 'c4241e', 'ee5a36', 'min'], 'dosam': ['3e0810', '5e1018', '86181a', 'ac2420', 'rope'],
         'vang': ['7a4a10', 'b07a1c', 'e0a82e', 'ffd860', 'gloss'], 'chan': ['3a0c10', '560f14', '761a1a', '98281f', 'grain'],
         'hoavang': ['8a5a14', 'c08a22', 'eab238', 'fff0a0', 'hoa']}
    save('trong_ech', D, P)


# ---------------- tho_ngoc: tho ngoc trang, mat do, tai hong ----------------
def tho_ngoc():
    M = {'de': 'go', 'de2': 'vang', 'thana': 'ngoc', 'thanb': 'ngoc', 'thanc': 'ngoc', 'dui_ta': 'ngoc', 'dui_tb': 'ngoc', 'dui_tc': 'ngoc',
         'dui_pa': 'ngoc', 'dui_pb': 'ngoc', 'dui_pc': 'ngoc', 'daua': 'ngoc', 'daub': 'ngoc', 'dauc': 'ngoc', 'tai_t': 'ngoc', 'tai_p': 'ngoc',
         'tai_trong_t': 'hong', 'tai_trong_p': 'hong', 'chan_t': 'ngoc', 'chan_p': 'ngoc', 'duoia': 'bong', 'duoib': 'bong', 'duoic': 'bong',
         'mat_t': 'mat', 'mat_p': 'mat', 'mui': 'hong', 'rau_t': 'rau', 'rau_p': 'rau'}
    D = from_model('tho_ngoc', lambda n: M[n if n in M else base(n)])
    ins = {'thanb': (.01, 0, .01), 'thanc': (.02, .01, 0), 'dui_tb': (0, 0, .01), 'dui_tc': (.01, .01, 0),
           'dui_pb': (0, 0, .01), 'dui_pc': (.01, .01, 0)}
    for r in D:
        if r[0] in ins:
            a = ins[r[0]]
            r[1] = [r[1][i] + a[i] for i in range(3)]
            r[2] = [r[2][i] - a[i] for i in range(3)]
    P = {'go': ['3a1410', '5c2418', '7e3a22', 'a05a34', 'grain'], 'vang': ['7a4a10', 'b07a1c', 'e0a82e', 'ffd860', 'gloss'],
         'ngoc': ['80b09a', 'b0d8c4', 'dcf2e4', 'fffbea', 'gloss'], 'hong': ['b85a6e', 'dc8296', 'f4a8b8', 'ffd2dc', 'plain'],
         'mat': ['520812', '8a1020', 'c81e34', 'ff6070', 'min'], 'rau': ['8aa898', 'b8d0c4', 'dcece4', 'ffffff', 'min'],
         'bong': ['a8c8b8', 'cce4d8', 'e8f8f0', 'fffff0', 'sui']}
    save('tho_ngoc', D, P)


# ---------------- den_dau (sang) va den_dau_tat: kieu long den Minecraft, tay cam, tua do dung dua ----------------
def den_dau(lit):
    D = [box('de', [4.4, 0, 4.4], [11.6, 1.0, 11.6], 'sat'), box('de2', [5.0, 1.0, 5.0], [11.0, 1.6, 11.0], 'dong'),
         box('cot_0', [5.2, 1.6, 5.2], [6.0, 8.2, 6.0], 'dong'), box('cot_1', [10.0, 1.6, 5.2], [10.8, 8.2, 6.0], 'dong'),
         box('cot_2', [5.2, 1.6, 10.0], [6.0, 8.2, 10.8], 'dong'), box('cot_3', [10.0, 1.6, 10.0], [10.8, 8.2, 10.8], 'dong'),
         box('chen', [6.4, 1.6, 6.4], [9.6, 2.8, 9.6], 'dau'),
         box('mu_duoi', [4.6, 8.2, 4.6], [11.4, 9.0, 11.4], 'dong'), box('mu_tren', [5.6, 9.0, 5.6], [10.4, 9.8, 10.4], 'dongsang'),
         box('mu_nut', [7.0, 9.8, 7.0], [9.0, 10.6, 9.0], 'dong'),
         box('tay_trai', [4.9, 9.0, 7.5], [5.7, 12.8, 8.5], 'dong'), box('tay_phai', [10.3, 9.0, 7.5], [11.1, 12.8, 8.5], 'dong'),
         box('tay_ngang', [4.9, 12.8, 7.5], [11.1, 13.6, 8.5], 'dong'), box('tay_cong', [5.7, 13.6, 7.5], [10.3, 14.2, 8.5], 'dong'),
         box('day_tua', [7.7, 13.0, 4.0], [8.3, 13.6, 7.5], 'tuado'), box('nut_tua', [7.4, 12.4, 3.9], [8.6, 13.0, 4.3], 'tuado'),
         box('tua', [6.6, 7.9, 4.0], [9.4, 12.4, 4.2], 'tuaD', 'ewud')]
    if not lit:
        D.append(box('bac', [7.7, 2.8, 7.7], [8.3, 4.2, 8.3], 'tim'))
    P = {'sat': ['1e1a1c', '2e282c', '42383c', '5a4e52', 'gloss'], 'dong': ['5c3a10', '8a5a1a', 'b8842a', 'e8b44a', 'gloss'],
         'dongsang': ['7a5014', 'a87424', 'd4a03c', 'fcd478', 'gloss'], 'dau': ['6a3a08', '9a5a10', 'c88420', 'f4b840', 'min'],
         'tim': ['2a1a14', '3c2a20', '54402e', '6e5640', 'min'], 'tuado': ['5a0c14', '8a1420', 'bc2228', 'e65a38', 'rope'],
         'tuaD': ['5a0c14', '8a1420', 'bc2228', 'ee6a3c', 'tua']}
    save('den_dau' if lit else 'den_dau_tat', D, P, frames=4, frametime=5)


# ---------------- long_den: long den vuong don gian, co khung vang, o do, hoa van, tua do dung dua ----------------
def long_den():
    D = [box('moc', [7.7, 15.6, 7.7], [8.3, 16.0, 8.3], 'dong'), box('vong', [7.4, 14.6, 7.4], [8.6, 15.6, 8.6], 'vang'),
         box('mai_a', [3.4, 13.2, 3.4], [12.6, 14.0, 12.6], 'vang'), box('mai_b', [4.6, 14.0, 4.6], [11.4, 14.6, 11.4], 'dong'),
         box('vien_tren', [2.6, 12.2, 2.6], [13.4, 13.2, 13.4], 'dong'), box('vien_duoi', [2.6, 4.8, 2.6], [13.4, 5.8, 13.4], 'dong'),
         box('day_a', [3.4, 4.0, 3.4], [12.6, 4.8, 12.6], 'vang'),
         box('cot_0', [2.8, 5.8, 2.8], [4.0, 12.2, 4.0], 'dong'), box('cot_1', [12.0, 5.8, 2.8], [13.2, 12.2, 4.0], 'dong'),
         box('cot_2', [2.8, 5.8, 12.0], [4.0, 12.2, 13.2], 'dong'), box('cot_3', [12.0, 5.8, 12.0], [13.2, 12.2, 13.2], 'dong'),
         box('o_bac', [4.0, 5.8, 3.2], [12.0, 12.2, 3.8], 'do'), box('o_nam', [4.0, 5.8, 12.2], [12.0, 12.2, 12.8], 'do'),
         box('o_tay', [3.2, 5.8, 4.0], [3.8, 12.2, 12.0], 'do'), box('o_dong', [12.2, 5.8, 4.0], [12.8, 12.2, 12.0], 'do')]
    # hoa van + dai vang tren moi mat (dat truoc o do 0.1)
    face = {'b': (3.1, 3.2, 'x'), 'n': (12.8, 12.9, 'x'), 't': (3.1, 3.2, 'z'), 'd': (12.8, 12.9, 'z')}
    for key, (z0, z1, ax) in face.items():
        def bx(nm, a0, a1, y0, y1, mat):
            if ax == 'x':
                return box('%s_%s' % (nm, key), [a0, y0, z0], [a1, y1, z1], mat)
            return box('%s_%s' % (nm, key), [z0, y0, a0], [z1, y1, a1], mat)
        D.append(bx('hoa', 6.0, 10.0, 7.0, 11.0, 'hoavang'))
        D.append(bx('dai_tren', 4.0, 12.0, 11.3, 12.2, 'vang'))
        D.append(bx('dai_duoi', 4.0, 12.0, 5.8, 6.7, 'vang'))
    D += [box('nut_tua', [7.0, 3.4, 7.0], [9.0, 4.0, 9.0], 'tuado'),
          box('tua_a', [6.0, 0.0, 7.9], [10.0, 3.4, 8.1], 'tuaD', 'ewud'), box('tua_b', [7.9, 0.0, 6.0], [8.1, 3.4, 10.0], 'tuaD', 'nsud')]
    P = {'dong': ['5c3a10', '8a5a1a', 'b8842a', 'e8b44a', 'gloss'], 'vang': ['7a4a10', 'b07a1c', 'e0a82e', 'ffd860', 'gloss'],
         'do': ['6a0c10', '94161a', 'c42626', 'ee5a40', 'gloss'], 'hoavang': ['8a5a14', 'c08a22', 'eab238', 'fff0a0', 'hoa'],
         'tuado': ['5a0c14', '8a1420', 'bc2228', 'e65a38', 'rope'], 'tuaD': ['5a0c14', '8a1420', 'bc2228', 'ee6a3c', 'tua']}
    save('long_den', D, P, frames=4, frametime=5)


# ---------------- banh_chung / banh_tro: ve hinh dang goc (la xanh phang, day lat kem; thap la olive buoc day kem) ----------------
def _rw(name, fn):
    dp = os.path.join(HERE, 'bb', name + '.defs.json')
    pp = os.path.join(HERE, 'bb', name + '.pal.json')
    D = json.load(open(dp, encoding='utf-8'))
    P = json.load(open(pp, encoding='utf-8'))
    D, P = fn(D, P)
    json.dump(D, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(P, open(pp, 'w', encoding='utf-8'), separators=(',', ':'))
    print(name, len(D), 'khoi')


def banh_chung():
    def f(D, P):
        P['ladong'] = ['3a7d3b', '3e8e41', '4fa14f', '5cb55c', 'plain']
        P['ladong2'] = ['1e4d21', '2a662d', '2d6f30', '3a7d3b', 'plain']
        P['lat'] = ['b8a46c', 'dcca99', 'e6d3a0', 'f4e6bc', 'plain']
        return D, P
    _rw('banh_chung_dat', f)


def banh_tro():
    def f(D, P):
        P['hophach'] = ['4c5f20', '6a8825', '7e9830', '9db644', 'gan']
        P['lachuoi'] = ['596a27', '6a8825', '88a638', 'a8c850', 'gan']
        P['matmia'] = ['aa9971', 'dcc88c', 'f4dc9c', 'fffdb4', 'rope']
        return D, P
    _rw('banh_tro_dat', f)


# ---------------- mut_tet: khay do + 9 o mut (them lop duong, hat sen, soi dua, bat hat dua) ----------------
def mut_tet():
    def f(D, P):
        tray = []
        for r in D[:16]:
            r = list(r)
            if r[0].startswith('vang'):
                r[0] = 'khay_do9' + r[0][4:]
            tray.append(r)
        P = {k: P[k] for k in ('khay_do', 'khay_do2', 'vang', 'hatdua')}
        P.update({'mutrang': ['cfc8b4', 'e8e2cc', 'fff5de', 'ffffff', 'dom'], 'mutcam': ['b8501a', 'e07a22', 'ffa023', 'ffe0a0', 'dom'],
                  'mutxanh': ['2c7a2a', '46b83a', '62d452', 'c0f4a8', 'dom'], 'mutim': ['6a2262', 'a44192', 'c25ead', 'f4c0e8', 'dom'],
                  'mutvang': ['9a6a10', 'd09a1c', 'f0c030', 'fff0a0', 'dom'], 'mutdau': ['9a2038', 'd03a58', 'ee6c80', 'ffc8d2', 'dom'],
                  'sen': ['d8d0b8', 'efe8d0', 'fff8e8', 'ffffff', 'gloss'], 'hatdua2': ['b81420', 'e02a30', 'ff5a50', 'ffb0a8', 'gloss']})
        out = list(tray)

        def candy(nm, cx, cz, mat, s=2.8):
            h = s / 2
            out.append([nm + '_a', [cx - h, 2.16, cz - h], [cx + h, 3.06, cz + h], mat, 0, ''])
            out.append([nm + '_b', [cx - h + 0.6, 3.06, cz - h + 0.6], [cx + h - 0.6, 3.76, cz + h - 0.6], mat, 0, ''])
            out.append([nm + '_c', [cx - 0.35, 3.76, cz - 0.35], [cx + 0.35, 4.1, cz + 0.35], mat, 0, ''])

        candy('rang', 4.3, 4.3, 'mutrang')
        out.append(['rang_s1', [2.9, 4.1, 3.95], [5.7, 4.4, 4.65], 'mutrang', [1, 45, 4.3, 4.25, 4.3], ''])
        out.append(['rang_s2', [2.9, 4.12, 3.95], [5.7, 4.38, 4.65], 'mutrang', [1, -45, 4.3, 4.25, 4.3], ''])
        candy('cam', 8.0, 4.0, 'mutcam', 2.6)
        candy('ging', 11.7, 4.3, 'mutvang')
        candy('xanh', 4.0, 8.0, 'mutxanh', 2.6)
        candy('tim', 12.0, 8.0, 'mutim')
        candy('dau', 4.3, 11.7, 'mutdau')
        candy('cam2', 8.0, 12.0, 'mutcam', 2.6)
        for k, (x0, z0, w) in enumerate(((10.5, 11.0, 1.5), (12.1, 10.7, 1.3), (11.4, 12.4, 1.4), (12.3, 12.2, 1.2))):
            out.append(['sen%d' % k, [x0, 2.16, z0], [x0 + w, 2.16 + w * 0.9, z0 + w], 'sen', 0, ''])
        out.append(['bat_a', [6.0, 2.16, 6.0], [10.0, 3.0, 10.0], 'vang', 0, ''])
        out.append(['hat_a', [6.4, 3.0, 6.4], [9.6, 3.5, 9.6], 'hatdua', 0, ''])
        out.append(['hat_b', [7.0, 3.5, 7.0], [9.0, 3.9, 9.0], 'hatdua', 0, ''])
        out.append(['hat_c', [7.4, 3.9, 7.5], [8.1, 4.2, 8.2], 'hatdua2', 0, ''])
        out.append(['hat_d', [8.4, 3.9, 8.3], [9.0, 4.15, 8.9], 'hatdua2', 0, ''])
        return out, P
    _rw('mut_tet_dat', f)


ghe_dau(); lu_gom(); trong_ech(); tho_ngoc(); den_dau(True); den_dau(False); long_den()
banh_chung(); banh_tro(); mut_tet()
