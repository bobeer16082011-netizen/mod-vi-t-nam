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


# ---------------- den_dau (sang) va den_dau_tat: den bao (den dau hoa) dong, bau thuy tinh ho phach, quai xach cao ----------------
def den_dau(lit):
    D = []
    D += octo('bd', 8.6, 0, 1.0, 'dongsang')
    D += octo('bt', 8.0, 1.0, 2.9, 'dongsang')
    D += octo('bl', 7.0, 2.9, 3.4, 'dongden')
    D += [box('khung_t', [3.5, 2.6, 7.0], [4.7, 9.2, 9.0], 'dongden'), box('khung_p', [11.3, 2.6, 7.0], [12.5, 9.2, 9.0], 'dongden'),
          box('kinh_0', [5.0, 3.9, 5.0], [5.9, 7.9, 5.9], 'kinh'), box('kinh_1', [10.1, 3.9, 5.0], [11.0, 7.9, 5.9], 'kinh'),
          box('kinh_2', [5.0, 3.9, 10.1], [5.9, 7.9, 11.0], 'kinh'), box('kinh_3', [10.1, 3.9, 10.1], [11.0, 7.9, 11.0], 'kinh'),
          box('kinh_day', [4.8, 3.4, 4.8], [11.2, 3.9, 11.2], 'kinh'), box('kinh_nap', [4.8, 7.9, 4.8], [11.2, 8.4, 11.2], 'kinh'),
          box('day_b', [4.9, 5.7, 4.9], [11.1, 6.1, 5.3], 'day'), box('day_n', [4.9, 5.7, 10.7], [11.1, 6.1, 11.1], 'day'),
          box('day_t', [4.9, 5.7, 5.3], [5.3, 6.1, 10.7], 'day'), box('day_d', [10.7, 5.7, 5.3], [11.1, 6.1, 10.7], 'day'),
          ['x_b1', [5.2, 5.7, 4.72], [10.8, 6.1, 5.04], 'day', [2, 45, 8.0, 5.9, 4.88], ''],
          ['x_b2', [5.2, 5.7, 4.76], [10.8, 6.1, 5.08], 'day', [2, -45, 8.0, 5.9, 4.92], ''],
          ['x_n1', [5.2, 5.7, 10.96], [10.8, 6.1, 11.28], 'day', [2, 45, 8.0, 5.9, 11.12], ''],
          ['x_n2', [5.2, 5.7, 10.92], [10.8, 6.1, 11.24], 'day', [2, -45, 8.0, 5.9, 11.08], ''],
          box('co_1', [4.4, 8.4, 4.4], [11.6, 9.0, 11.6], 'dongden'), box('co_2', [5.2, 9.0, 5.2], [10.8, 9.8, 10.8], 'dongden'),
          box('ong', [6.0, 9.8, 6.0], [10.0, 10.8, 10.0], 'dongsang'), box('mu', [6.8, 10.8, 6.8], [9.2, 11.5, 9.2], 'dongden'),
          box('vong_t', [7.0, 11.5, 7.7], [7.5, 13.1, 8.3], 'dongden'), box('vong_p', [8.5, 11.5, 7.7], [9.0, 13.1, 8.3], 'dongden'),
          box('vong_tren', [7.0, 13.1, 7.7], [9.0, 13.6, 8.3], 'dongden'),
          box('tay_t', [3.5, 9.2, 7.7], [4.2, 14.3, 8.3], 'day'), box('tay_p', [11.8, 9.2, 7.7], [12.5, 14.3, 8.3], 'day'),
          ['tay_ct', [3.6, 14.55, 7.72], [5.4, 15.15, 8.28], 'day', [2, 45, 4.5, 14.85, 8.0], ''],
          ['tay_cp', [10.6, 14.55, 7.72], [12.4, 15.15, 8.28], 'day', [2, -45, 11.5, 14.85, 8.0], ''],
          box('tay_tren', [5.2, 15.1, 7.74], [10.8, 15.7, 8.26], 'day'),
          box('nap_dau', [12.0, 1.3, 7.2], [13.2, 2.5, 8.8], 'thau'), box('nut_bac', [2.8, 1.5, 7.4], [4.0, 2.5, 8.6], 'thau'),
          box('bac', [7.6, 3.9, 7.6], [8.4, 4.6, 8.4], 'day')]
    kinh = ['a84a08', 'd8761a', 'ffa832', 'ffe08a', 'gloss'] if lit else ['4a2a10', '6a3c18', '8a5426', 'a8723c', 'gloss']
    P = {'dongsang': ['5a2c14', '8a4824', 'b8682e', 'e4944c', 'gloss'], 'dongden': ['2a1810', '46281a', '6a3e24', '8c5a38', 'gloss'],
         'kinh': kinh, 'day': ['16120e', '261c16', '3a2c22', '54402f', 'plain'], 'thau': ['6a4a12', '9a7020', 'caa032', 'f0d060', 'gloss']}
    name = 'den_dau' if lit else 'den_dau_tat'
    save(name, D, P)
    ap = os.path.join(HERE, 'bb', name + '.anim.json')
    if lit:
        fl = [['a84a08', 'd8761a', 'ffa832', 'ffe08a'], ['b4520c', 'e48220', 'ffb440', 'fff0a8'], ['a84a08', 'd8761a', 'ffa832', 'ffe08a'],
              ['9a4206', 'c86a16', 'f09a2a', 'ffd878']]
        json.dump({'frametime': 4, 'frames': [{'kinh': c + ['gloss']} for c in fl]}, open(ap, 'w'), separators=(',', ':'))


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
    D = [['ladong0', [0.9, 1.2, 0.9], [15.1, 10.2, 15.1], 'la', 0], ['ladong1', [1.5, 10.2, 1.5], [14.5, 10.8, 14.5], 'la2', 0],
         ['ladong28', [0.15, 5.4, 0.15], [1.3, 9.6, 1.3], 'tai', 0], ['ladong29', [14.7, 5.4, 0.15], [15.85, 9.6, 1.3], 'tai', 0],
         ['ladong210', [0.15, 5.4, 14.7], [1.3, 9.6, 15.85], 'tai', 0], ['ladong211', [14.7, 5.4, 14.7], [15.85, 9.6, 15.85], 'tai', 0],
         ['lat4', [4.6, 1.3, 0.7], [6.0, 10.7, 15.3], 'lat', 0], ['lat5', [10.0, 1.3, 0.7], [11.4, 10.7, 15.3], 'lat', 0],
         ['lat6', [0.7, 1.35, 4.6], [15.3, 10.65, 6.0], 'lat', 0], ['lat7', [0.7, 1.35, 10.0], [15.3, 10.65, 11.4], 'lat', 0],
         ['lat8', [4.6, 10.8, 0.9], [6.0, 11.2, 15.1], 'lat', 0], ['lat9', [10.0, 10.8, 0.9], [11.4, 11.2, 15.1], 'lat', 0],
         ['lat10', [0.9, 10.84, 4.6], [15.1, 11.24, 6.0], 'lat', 0], ['lat11', [0.9, 10.84, 10.0], [15.1, 11.24, 11.4], 'lat', 0],
         ['lat12', [0.55, 3.0, 0.55], [15.45, 4.2, 15.45], 'lat', 0], ['lat13', [0.55, 7.2, 0.55], [15.45, 8.4, 15.45], 'lat', 0]]
    P = {'la': ['5a8030', '6f9a40', '88b456', 'a8d072', 'gan'], 'la2': ['6a9238', '84ae4c', 'a0ca64', 'c0e488', 'gan'],
         'tai': ['3a5a20', '4e7428', '628a34', '78a444', 'plain'], 'lat': ['b0a07c', 'd4c8a0', 'ece4c4', 'fff8e0', 'plain']}
    json.dump(D, open(os.path.join(HERE, 'bb', 'banh_chung_dat.defs.json'), 'w'), separators=(',', ':'))
    json.dump(P, open(os.path.join(HERE, 'bb', 'banh_chung_dat.pal.json'), 'w'), separators=(',', ':'))
    print('banh_chung_dat', len(D), 'khoi')


def banh_tro():
    def f(D, P):
        P['hophach'] = ['4c5f20', '6a8825', '7e9830', '9db644', 'gan']
        P['lachuoi'] = ['596a27', '6a8825', '88a638', 'a8c850', 'gan']
        P['matmia'] = ['aa9971', 'dcc88c', 'f4dc9c', 'fffdb4', 'rope']
        return D, P
    _rw('banh_tro_dat', f)


# ---------------- mut_tet: mam tre dan tron, tung phan mut nhu anh mau (rau cau, mo say, gung, dua, nho, hat, soi gung) ----------------
def mut_tet():
    out = []

    def bar(nm, cx, cz, y0, y1, lx, lz, mat, rot=0.0):
        rot = ((rot + 90) % 180) - 90
        if rot > 45:
            rot -= 90
            lx, lz = lz, lx
        elif rot < -45:
            rot += 90
            lx, lz = lz, lx
        rot = min((-45, -22.5, 0, 22.5, 45), key=lambda q: abs(q - rot))
        r = 0 if rot == 0 else [1, int(rot) if rot == int(rot) else rot, cx, round((y0 + y1) / 2, 4), cz]
        out.append([nm, [cx - lx / 2, y0, cz - lz / 2], [cx + lx / 2, y1, cz + lz / 2], mat, r, ''])

    for n0, args in ((10, (11.4, 0, 0.8, 'trevien')), (20, (14.8, 0.8, 1.8, 'tre'))):
        for i, e in enumerate(octo('x', *args)):
            e[0] = 'khay_do%d' % (n0 + i)
            out.append(e)
    w, th, y0, y1 = 15.6, 0.9, 1.8, 2.9
    s = w * 0.41421356
    L = s + 0.9
    a = w / 2 - th / 2
    k = 0.70710678
    out.append(['khay_do30', [8 - L / 2, y0, 8 - a - th / 2], [8 + L / 2, y1, 8 - a + th / 2], 'trevien', 0, ''])
    out.append(['khay_do31', [8 - L / 2, y0 + 0.003, 8 + a - th / 2], [8 + L / 2, y1 - 0.003, 8 + a + th / 2], 'trevien', 0, ''])
    out.append(['khay_do32', [8 - a - th / 2, y0 + 0.006, 8 - L / 2], [8 - a + th / 2, y1 - 0.006, 8 + L / 2], 'trevien', 0, ''])
    out.append(['khay_do33', [8 + a - th / 2, y0 + 0.009, 8 - L / 2], [8 + a + th / 2, y1 - 0.009, 8 + L / 2], 'trevien', 0, ''])
    for i, (sx, sz, ang) in enumerate(((1, -1, 45), (-1, 1, 45), (-1, -1, -45), (1, 1, -45))):
        cx, cz = 8 + sx * a * k, 8 + sz * a * k
        e = 0.012 * (i + 1)
        out.append(['khay_do4%d' % i, [cx - L / 2, y0 + e, cz - th / 2], [cx + L / 2, y1 - e, cz + th / 2], 'trevien',
                    [1, ang, round(cx, 4), round((y0 + y1) / 2, 4), round(cz, 4)], ''])

    def cube(nm, x0, z0, sz, hh, mat, base=1.8):
        out.append([nm, [x0, base, z0], [x0 + sz, base + hh, z0 + sz], mat, 0, ''])

    cube('rau1', 3.0, 6.4, 1.5, 1.5, 'rauxanh'); cube('rau2', 4.5, 6.9, 1.5, 1.5, 'raumau')
    cube('rau3', 3.2, 7.9, 1.5, 1.5, 'raukem'); cube('rau4', 4.7, 8.5, 1.5, 1.5, 'rauxanh')
    cube('rau5', 3.4, 9.5, 1.5, 1.5, 'rautrang'); cube('rau6', 3.5, 8.1, 1.1, 1.0, 'raumau', 3.3)
    cube('rau7', 4.7, 7.1, 1.1, 1.0, 'rautrang', 3.3); cube('rau8', 5.0, 9.9, 1.4, 1.4, 'raukem')
    for i, (x, z, r) in enumerate(((10.2, 12.0, 15), (12.0, 11.6, -20), (8.6, 13.2, 30), (11.0, 13.5, 5), (8.0, 8.8, -10))):
        bar('mo%d' % i, x, z, 1.8, 2.8, 2.6, 2.6, 'mo', r)
    for i, (x, z, r) in enumerate(((5.6, 12.4, 25), (6.6, 13.8, -15), (4.6, 11.7, 60))):
        bar('gung%d' % i, x, z, 1.8, 2.5, 3.0, 2.3, 'gungduong', r)
    for i in range(6):
        ang = math.radians(i * 60)
        cx, cz = 11.2 + 1.4 * math.cos(ang), 8.4 + 1.4 * math.sin(ang)
        dx, dz = -math.sin(ang), math.cos(ang)
        bar('dua%d' % i, round(cx, 3), round(cz, 3), 1.8, 2.4, 2.0, 0.6, 'dua', round(math.degrees(math.atan2(-dz, dx)), 1))
    for i, (x, z, h) in enumerate(((11.0, 3.8, 0.9), (12.0, 3.6, 0.9), (11.6, 4.6, 1.0), (12.6, 4.6, 0.9), (10.8, 5.0, 0.9), (12.2, 5.6, 0.9), (11.2, 5.9, 1.0))):
        cube('nho%d' % i, x - 0.45, z - 0.45, 0.9, h, 'nho')
    for i, (x, z, r) in enumerate(((7.4, 3.9, 20), (9.0, 4.6, -30), (8.2, 6.0, 70), (7.0, 7.6, 15), (9.4, 7.4, -25))):
        bar('dieu%d' % i, x, z, 1.8, 2.8, 1.7, 1.0, 'dieu', r)
    for i, (x, z, r) in enumerate(((6.6, 5.2, 10), (9.8, 3.6, 40), (8.0, 4.8, -10), (9.6, 6.4, 55))):
        bar('hanh%d' % i, x, z, 1.8, 2.7, 1.4, 0.9, 'hanhnhan', r)
    for i, (x, z, r, lv) in enumerate(((4.8, 4.4, 10, 0), (5.2, 4.9, 70, 0), (4.4, 3.9, -40, 0), (5.8, 3.8, 25, 0), (4.2, 5.2, 100, 0),
                                       (5.0, 4.4, -20, 1), (4.6, 4.6, 50, 1), (5.4, 4.2, 120, 1), (4.0, 4.3, 160, 1))):
        bar('soi%d' % i, x, z, 1.8 + 0.4 * lv, 2.2 + 0.4 * lv, 3.0, 0.4, 'soigung', r)
    P = {'tre': ['6a4a22', '8a6430', 'a88244', 'c8a062', 'weave'], 'trevien': ['5a3c1a', '7a5628', '9a7238', 'b8904e', 'rope'],
         'rauxanh': ['6a9a2a', '8cc03c', 'b0e060', 'd8f8a0', 'dom'], 'raumau': ['c86a88', 'e890a8', 'f8b4c8', 'ffe0e8', 'dom'],
         'raukem': ['d8c070', 'ecd890', 'f8ecb0', 'fffad8', 'dom'], 'rautrang': ['d8d4c4', 'ece8da', 'faf6ea', 'ffffff', 'dom'],
         'mo': ['a8480c', 'd06a14', 'ee8a22', 'ffb050', 'gloss'], 'gungduong': ['a88a30', 'cdb04c', 'e8d47c', 'fff4b8', 'dom'],
         'dua': ['c8c0aa', 'e4dcc8', 'f8f0de', 'ffffff', 'plain'], 'nho': ['8a5a10', 'b07e1c', 'd8a62c', 'f4cc58', 'gloss'],
         'dieu': ['a47a44', 'c89c60', 'e4bc80', 'f8d8a4', 'plain'], 'hanhnhan': ['4e2c14', '6e4220', '8c5a30', 'ac7a48', 'grain'],
         'soigung': ['9a4c10', 'be6a1c', 'e08c2e', 'f8b860', 'rope']}
    json.dump([[r[0], [R4(v) for v in r[1]], [R4(v) for v in r[2]]] + list(r[3:]) for r in out],
              open(os.path.join(HERE, 'bb', 'mut_tet_dat.defs.json'), 'w'), separators=(',', ':'))
    json.dump(P, open(os.path.join(HERE, 'bb', 'mut_tet_dat.pal.json'), 'w'), separators=(',', ':'))
    print('mut_tet_dat', len(out), 'khoi')


ghe_dau(); lu_gom(); trong_ech(); tho_ngoc(); den_dau(True); den_dau(False); long_den()
banh_chung(); banh_tro(); mut_tet()
