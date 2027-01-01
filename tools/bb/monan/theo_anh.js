window.DOT3 = (() => {
const S = 2;
const H = h => [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
const RC = {};
const R = s => RC[s] || (RC[s] = s.split(' ').map(H));
const F = Math.floor;
const N = (c, sc = 4, seed = 0) => { const v = Math.sin(F(c.x * sc + .001) * 12.9898 + F(c.y * sc + .001) * 78.233 + F(c.z * sc + .001) * 37.719 + seed * 11.13) * 43758.5453; return v - F(v); };
const pick = (s, t) => { const r = R(s); return r[Math.max(0, Math.min(r.length - 1, F(t * r.length)))]; };
const T = (c, s, base = .55, amp = .35, sc = 4, seed = 0) => pick(s, base + (N(c, sc, seed) - .5) * amp);
const E = c => c.i == 0 || c.j == 0 || c.i == c.w - 1 || c.j == c.h - 1;
const mod = (a, b) => ((a % b) + b) % b;
const alpha = (rgb, a) => [rgb[0], rgb[1], rgb[2], a];
const radial = c => { const [cx, cz, r] = c.e.c || [8, 8, 7]; const dx = Math.abs(c.x - cx), dz = Math.abs(c.z - cz); return { d: Math.max(dx, dz, (dx + dz) * .7072), r, th: Math.atan2(c.z - cz, c.x - cx) }; };

const m3 = (c, s, pd = .2, pl = .2, seed = 0) => { const r = R(s), v = N(c, 2, seed); return v < pd ? r[0] : v > 1 - pl ? r[2] : r[1]; };
const C = H;
const M = {
  tre: c => c.face == 'up' ? (radial(c).d > radial(c).r - 1 && radial(c).d <= radial(c).r - .5 ? C('946620') : C(mod(F(c.x) + F(c.z), 2) ? 'd0a04a' : 'b88a38')) : C('a07428'),
  vanh: c => mod(F((c.x + c.z) * 2), 11) == 0 ? C('a83826') : C(c.face == 'up' ? 'dcae56' : c.j == c.h - 1 ? '94661f' : 'c49238'),
  dia: c => c.side && c.j == c.h - 1 ? C('c3ccd9') : m3(c, 'e8edf5 f1f4f9 ffffff', .08, .12),
  diavien: c => C(c.face == 'up' || c.j == 0 ? 'ffffff' : 'd3dbe6'),
  diacam: c => {
    if (c.face != 'up') return M.dia(c);
    const { d, r, th } = radial(c);
    if (d >= r - 1.5 && d < r - 1) return C('e8a860');
    if (d > r - 2.6 && d < r - 1.5 && mod(th + .3, 2.09) < .6) return C(N(c, 2, 3) > .45 ? '4c6c3c' : 'f1f4f9');
    return M.dia(c);
  },
  viencam: c => C(c.face == 'up' ? 'dc9438' : c.j == 0 ? 'f0b050' : 'eef2f7'),
  diaden: c => { const { d, r } = radial(c); return c.face == 'up' ? (d > r - .9 && d <= r - .4 ? C('565a64') : m3(c, '202228 272a31 30333b', .15, .15)) : C(c.j == 0 ? '6a6e78' : '1c1e23'); },
  batnau: c => c.face == 'up' ? C('96744e') : c.j == 0 ? C('86664a') : m3(c, '3a2e28 46382f 524238'),
  batbe: c => c.face == 'up' ? C('fbf2dc') : c.j == 1 && mod(F((c.x + c.z) * 2), 3) == 0 ? C('ffffff') : C(c.j == c.h - 1 ? 'c8ae86' : 'ecdcba'),
  batsu: c => c.side && c.h >= 3 && c.j == 1 ? C('4a78c0') : M.dia(c),
  bathong: c => C(c.face == 'up' || c.j == 0 ? 'fff4fa' : c.j == c.h - 1 ? 'd4bccb' : 'f2dfea'),
  giay: c => m3(c, 'c89e6c d2aa78 dcb684', .15, .15),
  giaytrang: c => m3(c, 'ece8de f5f2ea fdfbf6', .15, .15),
  cuon: c => c.face == 'up' && c.i == 0 ? C('ffffff') : N(c, 2, 5) > .85 ? C('d6c6b2') : m3(c, 'e6e1d6 f0ece3 fbf9f4'),
  cuondau: c => c.i > 0 && c.i < c.w - 1 && c.j == c.h - 1 ? C(N(c, 2, 2) > .5 ? '9c7050' : '7c5034') : C('f6f3ec'),
  hanh: c => m3(c, 'b86010 d8861c f0a838', .3, .3),
  nuocmam: c => m3(c, 'd48c1e dc9622 eaae3a', .15, .18),
  ot: c => C(c.i == 0 && c.j == 0 ? 'ff8a60' : 'd61c14'),
  toi: () => C('f8f1d8'),
  la: c => c.face == 'up' && c.j == F(c.h / 2) ? C('7cc850') : m3(c, '27782a 2f9032 3ea83c'),
  tiato: c => c.face == 'up' && c.j == F(c.h / 2) ? C('9c649c') : m3(c, '55295a 673470 7a4280'),
  xalach: c => c.face == 'up' && c.j == F(c.h / 2) ? C('c8ee90') : m3(c, '66b030 7cc63e 92d652'),
  vomi: c => {
    if (c.face == 'up') return m3(c, 'eeb450 f4c062 fcd488', .15, .18);
    const h = (c.y - c.lo[1]) / Math.max(c.hi[1] - c.lo[1], .1);
    return C(c.y < 1.35 ? 'c27c2a' : h > .6 ? 'eaae4a' : 'dc9834');
  },
  ruot: c => E(c) ? C('dc9a38') : m3(c, 'f4e0ac fbedc6 fff5da'),
  pate: c => m3(c, '86483c 96564a a66458'),
  jambon: c => c.j == 0 ? C('f2cac4') : m3(c, 'cc8a8c da9a9a e6acaa'),
  hanhla: c => m3(c, '2e9a2c 44b436 68cc44'),
  carot: c => m3(c, 'e46a0c f67c16 ff9630'),
  dualeo: c => {
    if (c.face != 'up') return C('2c7c24');
    const { d, r } = radial(c);
    if (c.e.c) return d > r - .5 ? C('348828') : d < r * .4 ? C('f4fbd8') : C('cceb98');
    return C('d6f0a4');
  },
  gio: c => {
    if (c.face == 'up') return c.i == 1 && c.j == 1 ? C('fff6c8') : c.i == 0 || c.j == 0 ? C('ffd454') : C('f6ac22');
    return c.j == 0 ? C('ffc83c') : c.j == c.h - 1 ? C('c2700c') : c.i == 1 && c.w > 3 ? C('ffd860') : C('ea9416');
  },
  matmia: c => c.face == 'up' && c.i == 1 && c.j == 1 ? C('ffd060') : C('c8760e'),
  lagoi: c => mod(F((c.x + c.z) * 2), 6) == 0 ? C('3c6a1e') : m3(c, '548a28 619a30 70aa3a', .15, .15),
  dayx: () => C('f0d058'),
  dayv: () => C('cc3c28'),
  vonuong: c => c.face == 'up' ? m3(c, 'e09024 e89c2c f2ae40', .15, .15) : C(c.j == c.h - 1 ? '94520c' : c.j == 0 ? 'f0a834' : mod(F((c.x + c.z) * 2), 3) == 0 ? 'a8600e' : 'cc7a1a'),
  vohoa: c => {
    if (c.face != 'up') return M.vonuong(c);
    const [cx, cz] = c.e.c || [8, 8], dx = Math.abs(c.x - cx), dz = Math.abs(c.z - cz), r = Math.max(dx, dz, (dx + dz) * .7);
    if (r < .6) return C('a8600e');
    if (r < 1.6 && (dx < .5 || dz < .5)) return C('ffd464');
    if (r > 1.5 && r < 2.1) return C('b46a10');
    return M.vonuong(c);
  },
  nhan: c => {
    if (E(c)) return C(c.j == c.h - 1 ? 'c4802a' : 'f0c878');
    const v = N(c, 2, 13);
    return C(v < .38 ? 'f6e0ac' : v < .58 ? 'c83c2e' : v < .72 ? '7a9c36' : 'a86c34');
  },
  banhxeo: c => {
    const [cx, cz, r] = c.e.c || [8, 8, 8], d = Math.hypot(c.lx - cx, c.lz - cz);
    if (c.face == 'up') return d > r - .75 ? C('c47a0a') : m3(c, 'f2b814 fac81e ffd838', .15, .2);
    return C(c.j == 0 ? 'f6c01a' : 'd08c0c');
  },
  tom: c => mod(F((c.lx + c.ly) * 2), 3) == 0 ? C('ffc6a0') : m3(c, 'ea581e f86c2a ff8440', .2, .2),
  gia: () => C('f6f4da'),
  soicl: c => C(['dcb464', 'f6dc94', 'eccc7c'][mod(F((c.z + c.x * .5) * 2), 3)]),
  heo: c => {
    if (c.face != 'up') return C('b47c48');
    if (E(c)) return C('b4723a');
    return N(c, 2, 6) > .86 ? C('d89a60') : m3(c, 'ecc2a4 f2ccb0 f8d8c0', .2, .2);
  },
  topmo: c => E(c) ? C('b4741a') : m3(c, 'd89a2c e6ac40 f2c056'),
  chanh: c => {
    if (c.face != 'up') return C('3e8410');
    const { d, r, th } = radial(c);
    return d > r - .5 ? C('4c9a18') : mod(th, 1.571) < .3 || d < .4 ? C('f0fccc') : C('bee052');
  },
  otdai: c => C(c.face == 'up' && c.i < 2 ? 'ff7050' : c.side && c.j == c.h - 1 ? 'a00c0a' : 'd81e14'),
  botot: c => m3(c, '9c1808 c4300c e8601c', .3, .3),
  hanhtim: c => E(c) ? C('c088b4') : C('f8eef6'),
  vien: c => m3(c, '6a3008 84400e a05416', .25, .2),
  bachi: c => {
    const d = mod(F((c.lx - c.lz) * 2), 4);
    if (c.face == 'up') return d == 0 ? C('6a2a08') : d == 2 ? C('e89840') : m3(c, 'b0520f bc5c14 c86818');
    return mod(c.j, 2) == 1 ? C('ecc490') : C('9c4a10');
  },
  dudu: () => C('dcea9c'),
  bun: c => C(['e6e2d6', 'ffffff', 'f4f2ea'][mod(F((c.z - c.x * .5) * 2), 3)]),
  dua: c => C(c.face == 'up' ? '7a4622' : '4a2812'),
  com: c => m3(c, 'dcd5bd f2eee0 ffffff', .22, .35),
  suon: c => {
    const d = mod(F((c.lx + c.lz - c.ly) * 2), 5);
    return d == 0 ? C('6a2a06') : c.face == 'up' && c.j == 0 ? C('ee9a34') : m3(c, 'aa4e0e b85a12 c86c1c');
  },
  xuong: () => C('efe4c6'),
  trang: c => c.side ? C(c.j == 0 ? 'ffffff' : 'dedace') : m3(c, 'f0efe8 f9f8f3 ffffff', .15, .3),
  longdo: c => c.face == 'up' && c.i == 0 && c.j == 0 ? C('fff2a8') : C(c.side && c.j == c.h - 1 ? 'dc8404' : 'ffb412'),
  cachua: c => {
    if (c.face != 'up') return C('bc1a0e');
    const { d, r, th } = radial(c);
    return d > r - .5 ? C('cc2012') : mod(th, 2.09) < .5 ? C('ff8458') : C('ee3a20');
  },
  dochua: c => N(c, 1, 8) > .55 ? C('fa8c20') : C('f4f2e2'),
  otmam: c => N(c, 2, 3) > .82 ? C('ffa444') : m3(c, 'b81408 d02012 e43620'),
  lasen: c => {
    const [cx, cz] = c.e.c || [8, 8], d = Math.hypot(c.x - cx, c.z - cz), th = Math.atan2(c.z - cz, c.x - cx);
    if (c.face != 'up') return C(c.j == 0 ? '52a042' : '20682a');
    return mod(th, .785) * d < .45 || d < .8 ? C('66b04a') : m3(c, '22702a 297e32 308c3a');
  },
  lakho: c => m3(c, '584828 66552f 746237'),
  comx: c => m3(c, 'b8c842 cad652 dee66c', .28, .25, 2),
  rom: () => C('98a844'),
  thoc: () => C('e4e878'),
  cafe: c => {
    if (c.face == 'up') return C('70401c');
    if (c.y > c.e.level - 2.2 && N(c, 1, 9) > .78) return C('a4744c');
    return C(c.y < 3.4 ? '2a1206' : c.y < 6.6 ? '40200c' : '5a3016');
  },
  bot: c => c.side && c.j == c.h - 1 ? C('9c683a') : m3(c, 'c49058 d2a26a e6c090', .2, .22),
  da: c => E(c) ? C('f8fdff') : c.i == c.j ? C('ffffff') : C('cce6f4'),
  nhua: c => {
    if (c.face == 'up') return alpha(C('eef8fc'), 140);
    if (c.i == 1) return alpha(C('ffffff'), 120);
    if (c.i == 0 || c.i == c.w - 1) return alpha(C('b8d4e4'), 100);
    return alpha(C('dcecf4'), 40);
  },
  vanhnhua: c => alpha(C(c.j == 0 || c.face == 'up' ? 'f4fbff' : 'c4dcea'), 190),
  tem: c => {
    if (c.face != 'south') return C('e8dcc0');
    const row = ['......', '..##..', '.###-.', '.##-#.', '.#-##.', '..##..', '......'][c.j] || '......', ch = row[c.i] || '.';
    return C(ch == '#' ? '5c2e12' : ch == '-' ? 'e8c890' : 'f8f0da');
  },
  kim: c => C(c.face == 'up' ? (E(c) ? 'eef2f6' : 'c4ccd4') : c.j == 0 ? 'e4eaf0' : '9aa2ac'),
  phin: c => c.side ? C(c.i == 1 ? 'f0f4f8' : c.j == c.h - 1 ? '646c76' : c.i >= c.w - 2 ? '848c98' : 'b4bcc4') : C('c0c8d0'),
  giot: () => [110, 60, 24, 255],
};
const BEVEL = new Set(['topmo', 'vien', 'suon', 'carot', 'jambon']);

// ---------- hinh khoi ----------
const B = (n, f, t, o) => Object.assign({ n, f, t }, o || {});
const ry = (a, cx, cz) => ['y', a, cx, 0, cz];
const disc = (n, cx, cz, r, y0, y1, o = {}) => {
  const a = Math.round(r * 4142) / 10000, oo = Object.assign({ c: [cx, cz, r] }, o);
  const q = (f, t, x) => B(n, f, t, Object.assign({}, oo, x));
  return [q([cx - r, y0, cz - a], [cx + r, y1, cz + a]), q([cx - a, y0, cz - r], [cx + a, y1 - .012, cz + r]),
    q([cx - r, y0, cz - a], [cx + r, y1 - .024, cz + a], { r: ry(45, cx, cz) }), q([cx - r, y0, cz - a], [cx + r, y1 - .036, cz + a], { r: ry(-45, cx, cz) })];
};
const ring = (n, cx, cz, r, y0, y1, th, o = {}) => {
  const a = r * .4142, out = [], oo = Object.assign({ c: [cx, cz, r] }, o);
  for (const [x0, z0, x1, z1] of [[cx - a, cz - r, cx + a, cz - r + th], [cx - a, cz + r - th, cx + a, cz + r], [cx - r, cz - a, cx - r + th, cz + a], [cx + r - th, cz - a, cx + r, cz + a]]) {
    out.push(B(n, [x0, y0, z0], [x1, y1, z1], oo), B(n, [x0, y0, z0], [x1, y1 - .015, z1], Object.assign({}, oo, { r: ry(45, cx, cz) })));
  }
  return out;
};
const G = (g, list) => list.map(e => Object.assign({}, e, { g }));
const rng = s => { let a = 7; for (const ch of s) a = (a * 31 + ch.charCodeAt(0)) | 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const ANG = [-45, -22.5, 0, 22.5, 45];
const bit = (rnd, n, x, y, z, w, h, d, o) => B(n, [x - w / 2, y, z - d / 2], [x + w / 2, y + h, z + d / 2], o || {});
const leaves = (rnd, mats, cx, cz, y, n, rad, lw = 2.2, ld = 1.3) => Array.from({ length: Math.ceil(n * .5) }, (_, i) => {
  const a = i * 2.4, q = rad * (.25 + .75 * rnd());
  return bit(rnd, mats[i % mats.length], cx + Math.cos(a) * q, y + (i % 4) * .4, cz + Math.sin(a) * q, lw * 1.1, .4, ld * 1.1, { r: ry(i % 3 == 0 ? 45 : i % 3 == 1 ? -22.5 : 0, cx + Math.cos(a) * q, cz + Math.sin(a) * q) });
});
const tray = (cx, cz, r) => [...disc('tre', cx, cz, r - .2, 0, .6), ...ring('vanh', cx, cz, r, 0, 1.15, .65)];
const sauce = (bowl, liq, cx, cz, r, y0) => [...disc(bowl, cx, cz, r - .35, y0, y0 + .4), ...ring(bowl, cx, cz, r, y0, y0 + 1.7, .5), ...disc(liq, cx, cz, r - .45, y0 + .4, y0 + 1.3)];

const D = {
  banh_cuon() {
    const rnd = rng('cuon'), out = [...tray(8, 8, 7.9)];
    out.push(B('dia', [1.8, .6, 6.2], [13.8, 1.1, 14]));
    out.push(B('diavien', [1.8, 1.1, 6.2], [13.8, 1.55, 6.7]), B('diavien', [1.8, 1.1, 13.5], [13.8, 1.55, 14]), B('diavien', [1.8, 1.1, 6.7], [2.3, 1.55, 13.5]), B('diavien', [13.3, 1.1, 6.7], [13.8, 1.55, 13.5]));
    for (let i = 0; i < 5; i++) {
      const x = 2.6 + i * 2.1, z0 = 6.9 + (i % 3) * .25, z1 = 13.2 - (i % 2) * .4, roll = [];
      roll.push(B('cuon', [x, 1.1, z0], [x + 1.9, 2.1, z1], { fm: { south: 'cuondau', north: 'cuondau' } }));
      roll.push(B('cuon', [x + .3, 2.1, z0 + .1], [x + 1.6, 2.65, z1 - .1], { fm: { south: 'cuondau', north: 'cuondau' } }));
      for (let k = 0; k < 3; k++) roll.push(bit(rnd, 'hanh', x + .6 + (k % 2) * .6, 2.65, 8.4 + k * 1.2, 1, .45, .8));
      out.push(...G(4 - i, roll));
    }
    out.push(...sauce('batsu', 'nuocmam', 4.4, 3.5, 2.7, .6));
    [[3.6, 2.9], [5.1, 3.2], [4.3, 4.4], [5.2, 4.3]].forEach(([x, z]) => out.push(bit(rnd, 'ot', x, 1.9, z, .75, .14, .75)));
    [[4.4, 3.3], [3.5, 4.0], [4.9, 2.4]].forEach(([x, z]) => out.push(bit(rnd, 'toi', x, 1.9, z, .35, .18, .35)));
    out.push(...leaves(rnd, ['la', 'la', 'xalach'], 10.9, 3.4, .6, 20, 2.6));
    return out;
  },
  banh_mi() {
    const rnd = rng('banhmi'), out = [...tray(8, 8, 7.9)];
    out.push(B('giay', [2.8, .6, 2.8], [13.2, .75, 13.2], { r: ry(-22.5, 8, 8) }));
    const loaf = (cx, cz, g0) => {
      const o = { r: ry(22.5, cx, cz) };
      [-1, 1].forEach((side, n) => {
        const seg = [], x0 = side < 0 ? -5.5 : 0, x1 = side < 0 ? 0 : 5.5;
        const bx = (m, a, b, c, d, e, f, extra) => seg.push(B(m, [cx + a, b, cz + c], [cx + d, e, cz + f], Object.assign({}, o, extra)));
        const in0 = side < 0 ? -5 : 0, in1 = side < 0 ? 0 : 5;
        bx('vomi', x0, .75, -1.7, x1, 1.9, 1.7, { fm: { up: 'ruot', east: 'ruot', west: 'ruot' } });
        bx('vomi', in0, 1.9, -1.7, in1, 3.3, -.65, { fm: { south: 'ruot', east: 'ruot', west: 'ruot' } });
        bx('vomi', in0, 1.9, .75, in1, 2.7, 1.7, { fm: { north: 'ruot', east: 'ruot', west: 'ruot' } });
        const e0 = side < 0 ? -6.0 : 5.0, tip = side < 0 ? -6.75 : 6.0;
        bx('vomi', e0, 1.2, -1.45, e0 + 1.0, 2.95, 1.45);
        bx('vomi', tip, 1.45, -.9, tip + .75, 2.5, .9);
        bx('pate', in0 + .05, 1.9, -.65, in1 - .05, 2.3, .75);
        const base = side < 0 ? -4.6 : .4;
        [0, 2.3].forEach((d, i) => {
          const x = base + d;
          bx('jambon', x, 2.3, -.65, x + 1.4, 3.6, .1);
          bx('hanhla', x + 1.0, 2.35, -.1, x + 1.9, 3.75, .55);
          bx(i ? 'carot' : 'dualeo', x, 2.3, .15, x + 1.8, 3.05, .75);
          if (i == 1) bx('otdai', x - .6, 2.9, .2, x + .4, 3.35, .7);
        });
        out.push(...G(g0 + (side > 0 ? 0 : 1), seg));
      });
    };
    loaf(8.6, 11.0, 0);
    loaf(7.4, 5.0, 2);
    return out;
  },
  banh_tro() {
    const rnd = rng('tro'), out = [...disc('diacam', 6.4, 9.6, 5.8, 0, .55), ...ring('viencam', 6.4, 9.6, 6.1, 0, .95, .6)];
    [[3.6, 8.2, 22.5], [7.0, 7.0, -22.5], [4.2, 11.8, 0], [7.6, 10.2, 45], [9.4, 13.0, -22.5], [5.6, 9.2, 0, 2.0]].forEach(([x, z, a, up], i) => {
      const y = .55 + (up || 0), r = ry(a, x, z);
      out.push(...G(i == 5 ? 0 : i + 1, [B('gio', [x - 1.5, y, z - 1.1], [x + 1.5, y + 1.6, z + 1.1], { r }), B('gio', [x - 1.2, y + 1.6, z - .8], [x + 1.2, y + 2.0, z + .8], { r })]));
    });
    out.push(B('lagoi', [7.4, 0, 1.2], [14.8, 2.4, 3.8]), B('lagoi', [7.8, 2.4, 1.6], [14.4, 2.9, 3.4]), B('lagoi', [6.8, .4, 1.7], [7.4, 2.0, 3.3]), B('lagoi', [14.8, .4, 1.7], [15.4, 2.0, 3.3]));
    [[8.6, 'dayx'], [10.9, 'dayv'], [13.2, 'dayx']].forEach(([x, m]) => out.push(B(m, [x, 0, 1.05], [x + .5, 3.05, 3.95])));
    out.push(...sauce('batsu', 'matmia', 3.2, 3.0, 2.8, 0));
    return out;
  },
  banh_trung_thu() {
    const out = [...disc('diaden', 8, 8, 7.4, 0, .7), ...ring('diaden', 8, 8, 7.7, 0, 1.15, .55)];
    const piece = (x0, z0, x1, z1, y0, y1, a, cut, top, cx, cz) => {
      const r = ry(a, cx, cz), p = [];
      const fm = {}; cut.forEach(f => fm[f] = 'nhan');
      p.push(B('vonuong', [x0, y0, z0], [x1, y1, z1], { r, fm }));
      if (top) {
        p.push(B('vohoa', [x0 + .25, y1, z0 + .25], [x1 - .25, y1 + .35, z1 - (cut.includes('south') ? 0 : .25)], { r, c: [(x0 + x1) / 2, (z0 + z1) / 2], fm: cut.includes('south') ? { south: 'nhan' } : {} }));
        if (!cut.includes('north')) for (let x = x0 + .35; x < x1 - .5; x += 1.25) p.push(B('vonuong', [x, y0, z0 - .3], [x + .75, y1, z0], { r }));
      }
      if (!cut.includes('west')) for (let z = z0 + .3; z < z1 - .5; z += 1.2) p.push(B('vonuong', [x0 - .3, y0, z], [x0, y1, z + .7], { r }));
      if (!cut.includes('east')) for (let z = z0 + .3; z < z1 - .5; z += 1.2) p.push(B('vonuong', [x1, y0, z], [x1 + .3, y1, z + .7], { r }));
      return p;
    };
    out.push(...G(3, piece(2.6, 6.6, 5.2, 10.4, .7, 4.3, 22.5, ['south', 'east'], true, 5.2, 8.5)));
    out.push(...G(2, piece(5.2, 6.6, 7.6, 10.4, .7, 4.3, 22.5, ['south'], true, 5.2, 8.5)));
    out.push(...G(1, piece(8.4, 6.8, 13.2, 10.6, .7, 4.3, -22.5, ['south', 'west'], true, 10.8, 8.7)));
    out.push(...G(0, piece(5.0, 5.0, 11.0, 8.8, 4.65, 8.0, 0, ['south'], true, 8, 7)));
    const rnd = rng('vun');
    [[4.4, 12.2], [7.8, 12.6], [9.9, 12.0], [11.6, 12.3], [6.4, 13.2]].forEach(([x, z]) => out.push(bit(rnd, 'vonuong', x, .7, z, .45, .3, .4)));
    return out;
  },
  banh_xeo() {
    const rnd = rng('xeo'), out = [...tray(8, 8, 7.9)];
    out.push(B('giaytrang', [2.6, .6, 5.6], [14.4, .74, 14.2], { r: ry(22.5, 8.5, 10) }));
    const cx = 8.6, z0 = 6.4, cake = [];
    const hw = [6.0, 5.85, 5.45, 4.8, 3.8, 2.3];
    const cuts = [2.6, 5.6, 8.6, 11.6, 14.6];
    const rows = (m, y0, y1, n, shrink, extra) => {
      for (let i = 0; i < n; i++) {
        const w = hw[i] - shrink;
        for (let s = 0; s < 4; s++) {
          const a = Math.max(cx - w, cuts[s]), b = Math.min(cx + w, cuts[s + 1]);
          if (b - a > .1) cake.push(B(m, [a, y0, z0 + i * 1.05], [b, y1, z0 + (i + 1) * 1.05], Object.assign({ g: 3 - s, c: [cx, z0, 6.2] }, extra)));
        }
      }
    };
    rows('banhxeo', .74, 1.4, 6, 0);
    rows('banhxeo', 2.55, 3.15, 4, .25);
    const seg = x => 3 - Math.max(0, Math.min(3, F((x - 2.6) / 3)));
    cake.push(...[0, 1, 2, 3].map(s => B('banhxeo', [Math.max(cx - 5.7, cuts[s]), 1.4, z0], [Math.min(cx + 5.7, cuts[s + 1]), 2.55, z0 + .6], { g: 3 - s })));
    for (let i = 0; i < 14; i++) {
      const x = 3.6 + i * .75, z = z0 + 3.2 + rnd() * 1.9 - Math.abs(x - cx) * .3;
      cake.push(bit(rnd, i % 6 == 0 ? 'hanhla' : i % 7 == 0 ? 'carot' : 'gia', x, 1.4 + rnd() * .75, z, 1.6, .45, .45, { g: seg(x) }));
    }
    [[4.6, 10.0, 22.5], [7.4, 11.2, -22.5], [10.4, 11.0, 22.5], [12.6, 9.4, -45]].forEach(([x, z, a]) => {
      const r = ry(a, x, z), g = seg(x);
      cake.push(B('tom', [x - .9, 1.45, z - .5], [x + .7, 2.45, z + .45], { r, g }), B('tom', [x + .5, 1.45, z - 1.25], [x + 1.3, 2.35, z - .25], { r, g }), B('tom', [x - .1, 1.6, z - 1.6], [x + .7, 2.2, z - 1.1], { r, g }), B('tom', [x - 1.4, 1.7, z - .25], [x - .9, 2.1, z + .55], { r, g }));
    });
    out.push(...cake);
    out.push(...leaves(rnd, ['xalach', 'la', 'xalach', 'tiato', 'la'], 4.6, 3.6, .6, 26, 2.9, 2.3, 1.5));
    [[8.4, 3.4, .75], [9.4, 4.8, 1.2]].forEach(([x, z, y]) => out.push(...disc('dualeo', x, z, 1.25, y, y + .45)));
    for (let i = 0; i < 6; i++) out.push(bit(rnd, 'carot', 10.6 + (i % 2) * .5, .75 + (i % 3) * .45, 4.4 + i * .35, 2.0, .45, .45));
    out.push(...sauce('batsu', 'nuocmam', 12.5, 3.2, 2.1, .6));
    out.push(bit(rnd, 'ot', 12.2, 1.9, 3.0, .6, .15, .6), bit(rnd, 'ot', 13.1, 1.9, 3.7, .6, .15, .6));
    return out;
  },
  cao_lau() {
    const rnd = rng('caolau'), out = [...disc('lasen', 8, 8, 8, 0, .3)];
    out.push(...disc('batbe', 8, 8, 5.4, .3, .9), ...ring('batbe', 8, 8, 5.9, .3, 1.9, 1.0), ...ring('batbe', 8, 8, 6.9, 1.7, 3.7, 1.1));
    out.push(...disc('soicl', 8, 8, 6.0, .9, 2.7));
    for (let i = 0; i < 7; i++) { const a = rnd() * 6.28, q = rnd() * 4.6; out.push(bit(rnd, 'soicl', 8 + Math.cos(a) * q, 2.7 + rnd() * .3, 8 + Math.sin(a) * q, 2.6, .5, .5)); }
    [[4.5, 8.9, 2.95], [6.3, 9.5, 3.15], [8.1, 9.8, 3.35], [9.9, 9.6, 3.55]].forEach(([x, z, y], i) => {
      const r = ry(-22.5, x, z);
      out.push(...G(i, [B('heo', [x - 1.05, y, z - 3.0], [x + 1.05, y + .55, z + 2.9], { r }), B('heo', [x - .75, y - .02, z - 3.4], [x + .75, y + .5, z - 3.0], { r }), B('heo', [x - .75, y - .02, z + 2.9], [x + .75, y + .5, z + 3.3], { r })]));
    });
    [[5.0, 4.6, 22.5, 2.8], [7.5, 3.9, -22.5, 3.2], [9.6, 5.0, 45, 2.9]].forEach(([x, z, a, y], i) => out.push(...G(i + 1, [B('topmo', [x - 1.2, y, z - 1.2], [x + 1.2, y + 1.5, z + 1.2], { r: ry(a, x, z) })])));
    out.push(...leaves(rnd, ['la', 'xalach', 'la'], 9.8, 3.4, 3.0, 12, 1.8, 1.9, 1.2));
    out.push(...G(2, disc('chanh', 11.6, 7.4, 1.8, 3.3, 4.2)));
    out.push(...G(3, [B('otdai', [7.4, 4.1, 6.0], [11.2, 4.75, 6.65], { r: ry(-22.5, 9.3, 6.3) }), B('hanhla', [11.2, 4.3, 6.1], [12.2, 4.6, 6.45], { r: ry(-22.5, 9.3, 6.3) }), B('otdai', [6.8, 4.15, 6.1], [7.4, 4.6, 6.55], { r: ry(-22.5, 9.3, 6.3) })]));
    [[11.6, 5.2], [12.4, 6.0], [10.9, 5.9]].forEach(([x, z]) => out.push(bit(rnd, 'carot', x, 3.0, z, .9, .8, .9)));
    [[3.8, 6.2], [4.5, 5.6], [12.2, 9.4]].forEach(([x, z]) => out.push(bit(rnd, 'hanhtim', x, 3.0, z, 1.2, .45, .7)));
    [[10.6, 11.2], [11.5, 11.0], [11.0, 11.8]].forEach(([x, z]) => out.push(bit(rnd, 'botot', x, 2.75, z, .9, .7, .9)));
    return out;
  },
  bun_cha() {
    const rnd = rng('buncha'), out = [];
    out.push(...disc('batnau', 6.6, 9.8, 4.2, 0, .8), ...ring('batnau', 6.6, 9.8, 4.6, 0, 1.6, .9), ...ring('batnau', 6.6, 9.8, 5.4, 1.4, 2.9, 1.0));
    out.push(...disc('nuocmam', 6.6, 9.8, 4.6, .8, 2.1));
    [[8.2, 11.4], [9.3, 9.5], [6.2, 12.0]].forEach(([x, z], i) => out.push(...G(i, [B('vien', [x - 1.15, 2.0, z - .95], [x + 1.15, 3.0, z + .95], { r: ry(ANG[i + 1], x, z) }), B('vien', [x - .85, 3.0, z - .7], [x + .85, 3.45, z + .7], { r: ry(ANG[i + 1], x, z) }), B('vien', [x - .8, 1.95, z - 1.2], [x + .8, 2.8, z + 1.2], { r: ry(ANG[i + 1], x, z) })])));
    [[4.0, 10.4, 22.5, 2.1], [6.2, 9.4, -22.5, 2.6], [4.6, 8.2, 45, 2.3]].forEach(([x, z, a, y], i) => out.push(...G(i + 1, [B('bachi', [x - 1.5, y, z - .9], [x + 1.5, y + .75, z + .9], { r: ry(a, x, z) }), B('bachi', [x - 1.1, y + .75, z - .65], [x + 1.2, y + 1.05, z + .65], { r: ry(a, x, z) })])));
    [[3.4, 12.0], [10.0, 7.6], [8.2, 6.6]].forEach(([x, z]) => [0, 45, -45].forEach((a, k) => out.push(B('carot', [x - 1.05, 2.1, z - .36], [x + 1.05, 2.5 - k * .012, z + .36], { r: ry(a, x, z) }), ...(k == 0 ? [B('carot', [x - .36, 2.1, z - 1.05], [x + .36, 2.49, z + 1.05])] : []))));
    for (let i = 0; i < 7; i++) { const a = rnd() * 6.28, q = 1 + rnd() * 2.4; out.push(bit(rnd, i % 4 == 0 ? 'ot' : i % 4 == 1 ? 'dudu' : i % 4 == 2 ? 'toi' : 'hanhla', 6.6 + Math.cos(a) * q, 2.1, 9.8 + Math.sin(a) * q, 1, .4, .8)); }
    for (let i = 0; i < 5; i++) out.push(bit(rnd, 'bun', 6.2 + (i % 2) * 1.2, 2.1 + (i % 3) * .3, 6.8 + i * .45, 2.8, .45, .5));
    out.push(...G(3, [B('dua', [1.0, 2.95, 8.4], [14.2, 3.35, 8.85], { r: ry(-22.5, 7.6, 9) }), B('dua', [1.4, 2.95, 9.4], [14.6, 3.35, 9.85], { r: ry(-22.5, 7.6, 9) })]));
    out.push(...disc('tre', 12.2, 3.6, 2.8, 0, .5), ...ring('vanh', 12.2, 3.6, 3.0, 0, 1.35, .45));
    out.push(...disc('bun', 12.2, 3.6, 2.4, .5, 2.6), ...disc('bun', 12.2, 3.6, 1.7, 2.6, 3.5), ...disc('bun', 12.1, 3.5, .9, 3.5, 4.1));
    out.push(...disc('tre', 4.0, 2.9, 2.6, 0, .5), ...ring('vanh', 4.0, 2.9, 2.8, 0, 1.35, .45));
    out.push(...leaves(rnd, ['la', 'xalach', 'la', 'tiato'], 4.0, 2.9, 1.6, 22, 2.0, 1.9, 1.2));
    return out;
  },
  ca_phe(o) {
    const out = [], k = o.k || 0;
    const full = 10.2, level = o.drip ? Math.min(5.0, [5.0, 5.0, 4.4, 3.2, 1.3][k]) : [10.2, 7.9, 5.6, 3.4, 1.3][k];
    const secs = [[.4, 3.8, 2.45], [3.8, 7.4, 2.8], [7.4, 10.8, 3.15]], W = .28;
    out.push(B('vanhnhua', [8 - 2.45, 0, 8 - 2.45], [8 + 2.45, .4, 8 + 2.45]));
    for (const [y0, y1, h] of secs) {
      const a = 8 - h, b = 8 + h;
      out.push(B('nhua', [a, y0, a], [b, y1, a + W], { faces: 'north south' }), B('nhua', [a, y0, b - W], [b, y1, b], { faces: 'north south' }),
        B('nhua', [a, y0, a + W], [a + W, y1, b - W], { faces: 'west east' }), B('nhua', [b - W, y0, a + W], [b, y1, b - W], { faces: 'west east' }));
      const iy1 = Math.min(y1, level - 1.1), q = h - W - .04;
      if (iy1 > y0) out.push(B('cafe', [8 - q, y0, 8 - q], [8 + q, iy1, 8 + q], { level, faces: 'north south east west up' }));
      const f0 = Math.max(y0, level - 1.1), f1 = Math.min(y1, level);
      if (f1 > f0) out.push(B('bot', [8 - q, f0, 8 - q], [8 + q, f1, 8 + q], { faces: 'north south east west up' }));
    }
    const top = 3.4;
    out.push(B('vanhnhua', [8 - top, 10.8, 8 - top], [8 + top, 11.25, 8 - top + .4]), B('vanhnhua', [8 - top, 10.8, 8 + top - .4], [8 + top, 11.25, 8 + top]),
      B('vanhnhua', [8 - top, 10.8, 8 - top + .4], [8 - top + .4, 11.25, 8 + top - .4]), B('vanhnhua', [8 + top - .4, 10.8, 8 - top + .4], [8 + top, 11.25, 8 + top - .4]));
    if (!o.drip) {
      const base = Math.max(.5, level - (k == 4 ? .5 : .9)), sz = k == 4 ? .8 : 1;
      [[6.6, 6.8, 22.5, 1.9, 0], [9.3, 7.0, -22.5, 1.7, .25], [7.2, 9.3, 45, 1.6, .15], [9.2, 9.2, 22.5, 1.5, -.15]].forEach(([x, z, a, s, dy]) => {
        const h = s * sz / 2;
        out.push(B('da', [x - h, base + dy, z - h], [x + h, base + dy + s * sz, z + h], { r: ry(a, x, z) }));
      });
    }
    out.push(B('tem', [6.5, 3.95, 10.82], [9.5, 7.25, 10.94], { faces: 'south east west up down' }));
    if (o.item) return out;
    if (o.drip) {
      out.push(B('kim', [4.2, 11.25, 4.2], [11.8, 11.75, 11.8]), B('phin', [5.8, 11.75, 5.8], [10.2, 14.3, 10.2]), B('kim', [5.4, 14.3, 5.4], [10.6, 14.85, 10.6]), B('phin', [7.2, 14.85, 7.2], [8.8, 15.6, 8.8]));
      out.push(B('giot', [7.8, Math.max(level, 9.2), 7.8], [8.2, 11.25, 8.2]), B('giot', [7.85, Math.max(level + .2, 6.6), 7.85], [8.15, Math.max(level + .2, 6.6) + .6, 8.15]));
    } else {
      out.push(...disc('kim', 13.4, 12.8, 2.0, 0, .45), B('phin', [12.2, .45, 11.6], [14.6, 2.7, 14.0]), B('kim', [11.9, 2.7, 11.3], [14.9, 3.2, 14.3]), B('phin', [12.9, 3.2, 12.3], [13.9, 3.9, 13.3]));
    }
    return out;
  },
  com_tam() {
    const rnd = rng('comtam'), out = [...disc('dia', 8, 8.6, 6.9, 0, .6), ...ring('diavien', 8, 8.6, 7.4, 0, 1.05, .9)];
    const mound = [[4.4, 6.0, 8.0, 11.6, .6, 1.9], [8.0, 6.0, 11.4, 11.6, .6, 1.9], [5.0, 6.6, 8.0, 10.8, 1.9, 2.7], [8.0, 6.6, 10.6, 10.8, 1.9, 2.7]];
    mound.forEach(([x0, z0, x1, z1, y0, y1], i) => out.push(B('com', [x0, y0, z0], [x1, y1, z1], { g: i % 2 ? 2 : 3 })));
    [[5.4, 7.4], [7.2, 9.8], [9.2, 7.6], [9.8, 9.6]].forEach(([x, z]) => out.push(bit(rnd, 'com', x, 2.7, z, 1.2, .45, 1.0, { g: x > 8 ? 2 : 3 })));
    const chop = (x, y, z, a, g) => {
      const r = ry(a, x, z);
      return G(g, [B('suon', [x - 2.4, y, z - 1.5], [x + 2.2, y + .95, z + 1.5], { r }), B('suon', [x - 1.9, y + .02, z - 1.95], [x + 1.4, y + .9, z - 1.5], { r }), B('suon', [x - 1.5, y + .02, z + 1.5], [x + 1.9, y + .85, z + 1.9], { r }),
        B('suon', [x - 1.8, y + .95, z - 1.0], [x + 1.4, y + 1.3, z + .9], { r }), B('xuong', [x + 2.2, y + .25, z - .45], [x + 3.2, y + .75, z + .15], { r })]);
    };
    out.push(...chop(4.6, 2.5, 6.4, 22.5, 1), ...chop(4.8, 1.9, 10.6, -22.5, 0));
    const egg = [...disc('trang', 10.0, 7.2, 2.35, 2.75, 3.2), B('trang', [11.5, 2.74, 7.6], [13.0, 3.15, 9.2], { r: ry(45, 12, 8.4), c: [10, 7.2, 2.35] }), B('trang', [7.9, 2.73, 4.9], [9.4, 3.1, 6.4], { r: ry(22.5, 8.6, 5.6), c: [10, 7.2, 2.35] }),
      B('longdo', [9.1, 3.2, 6.4], [11.0, 3.75, 8.2]), B('longdo', [9.45, 3.75, 6.75], [10.65, 4.15, 7.85])];
    out.push(...G(2, egg));
    out.push(...G(0, [...disc('dualeo', 10.6, 12.0, 1.35, .65, 1.1), ...disc('dualeo', 12.0, 11.1, 1.35, 1.05, 1.5)]));
    out.push(...G(1, disc('cachua', 8.4, 12.9, 1.25, .65, 1.2)));
    for (let i = 0; i < 6; i++) out.push(bit(rnd, i % 2 ? 'dochua' : 'carot', 12.2 + (i % 3) * .35, .65 + (i % 2) * .45, 8.4 + i * .35, 2.0, .45, .45, { g: 2 }));
    [[7.0, 8.4], [7.9, 8.9], [7.4, 9.5], [8.2, 8.1]].forEach(([x, z]) => out.push(bit(rnd, 'hanhla', x, 2.7, z, .7, .6, .7, { g: 3 })));
    out.push(...sauce('bathong', 'otmam', 11.7, 3.4, 2.3, .6));
    return out;
  },
  com_xanh() {
    const rnd = rng('com'), out = [...disc('lakho', 8.2, 8.3, 7.7, 0, .4), ...disc('lasen', 8, 8, 7.3, .4, .9)];
    const a = 7.6 * .4142;
    [[0, 2.2], [45, 1.6], [90, 1.35], [135, 1.9], [180, 1.3], [225, 1.75], [270, 2.1], [315, 1.45]].forEach(([deg, h]) => {
      const base = deg % 90 == 0 ? deg : deg - 45, diag = deg % 90 != 0;
      const f = { 0: [[8 - a, 8 - 7.6], [8 + a, 8 - 6.8]], 90: [[8 + 6.8, 8 - a], [8 + 7.6, 8 + a]], 180: [[8 - a, 8 + 6.8], [8 + a, 8 + 7.6]], 270: [[8 - 7.6, 8 - a], [8 - 6.8, 8 + a]] }[base];
      out.push(B('lasen', [f[0][0], .4, f[0][1]], [f[1][0], h - (diag ? .015 : 0), f[1][1]], { c: [8, 8], r: diag ? ry(-45, 8, 8) : undefined }));
    });
    const cuts = [0, 6, 8, 10, 16];
    const tier = (r, y0, y1) => [[r, r * .6, 0], [r * .6, r, .012], [r * .82, r * .82, .024]].forEach(([hx, hz, dy]) => {
      for (let s = 0; s < 4; s++) {
        const x0 = Math.max(8 - hx, cuts[s]), x1 = Math.min(8 + hx, cuts[s + 1]);
        if (x1 - x0 > .1) out.push(B('comx', [x0, y0, 8 - hz], [x1, y1 - dy, 8 + hz], { g: 3 - s }));
      }
    });
    tier(4.6, .9, 1.8); tier(3.4, 1.8, 2.7); tier(2.2, 2.7, 3.5); tier(1.1, 3.5, 4.1);
    for (let i = 0; i < 14; i++) {
      const th = rnd() * 6.28, q = Math.sqrt(rnd()) * 5.2, x = 8 + Math.cos(th) * q, z = 8 + Math.sin(th) * q;
      const y = q < 1.1 ? 4.1 : q < 2.2 ? 3.5 : q < 3.4 ? 2.7 : q < 4.6 ? 1.8 : .9;
      out.push(bit(rnd, 'comx', x, y, z, .8, .45, .8, { g: 3 - Math.max(0, Math.min(3, x < 6 ? 0 : x < 8 ? 1 : x < 10 ? 2 : 3)) }));
    }
    const stalk = (pts) => pts.forEach(([x, y, z, len, ang]) => out.push(B('rom', [x - len / 2, y, z - .1], [x + len / 2, y + .2, z + .1], { r: ry(ang, x, z) })));
    stalk([[3.4, 2.3, 10.4, 3.4, -45], [5.6, 2.2, 12.5, 3.4, -22.5], [8.8, 2.1, 13.2, 3.4, 0], [12.0, 2.0, 12.7, 3.2, 22.5]]);
    for (let i = 0; i < 9; i++) { const t = i / 8; out.push(bit(rnd, 'thoc', 3.0 + t * 10.4, 2.25 - t * .3, 10.0 + Math.sin(t * 3.14) * 3.2 + (i % 2 ? .35 : -.35), 0.8, .45, .5)); }
    return out;
  },
};

const MIENG = {
  banh_mi() {
    const out = [], bx = (m, a, b, c, d, e, f, fm) => out.push(B(m, [a, b, c], [d, e, f], fm ? { fm } : {}));
    bx('vomi', 5.4, 0, 6.0, 10.6, 1.3, 10.2, { up: 'ruot', east: 'ruot', west: 'ruot' });
    bx('vomi', 5.4, 1.3, 6.0, 10.6, 3.5, 7.2, { south: 'ruot', east: 'ruot', west: 'ruot' });
    bx('vomi', 5.4, 1.3, 9.0, 10.6, 2.6, 10.2, { north: 'ruot', east: 'ruot', west: 'ruot' });
    bx('pate', 5.6, 1.3, 7.2, 10.4, 2.0, 9.0);
    [5.6, 8.2].forEach((x, i) => { bx('jambon', x, 2.0, 7.3, x + 1.9, 3.8, 8.1); bx('hanhla', x + .7, 2.0, 8.0, x + 1.8, 4.0, 8.5); bx(i ? 'carot' : 'dualeo', x - .1, 2.0, 8.4, x + 2.1, 2.9, 9.0); });
    bx('otdai', 7.6, 2.8, 8.2, 8.7, 3.3, 8.8);
    return out;
  },
  banh_tro() {
    const p = (x, y, z, a) => { const r = ry(a, x, z); return [B('gio', [x - 1.7, y + .25, z - 1.2], [x + 1.7, y + 2.0, z + 1.2], { r }), B('gio', [x - 1.5, y, z - .9], [x + 1.5, y + .25, z + .9], { r }), B('gio', [x - 1.5, y + 2.0, z - .85], [x + 1.5, y + 2.45, z + .85], { r }), B('gio', [x - 1.95, y + .55, z - .8], [x - 1.7, y + 1.7, z + .8], { r }), B('gio', [x + 1.7, y + .55, z - .8], [x + 1.95, y + 1.7, z + .8], { r })]; };
    return [...G(1, p(7.6, 0, 7.2, 22.5)), ...G(0, p(8.8, 0, 10.0, -22.5))];
  },
  banh_trung_thu() {
    const half = (x0, y0, x1, y1, z0, z1, cut) => {
      const fm = {}; cut.forEach(f => fm[f] = 'nhan');
      const out = [B('vonuong', [x0, y0, z0], [x1, y1, z1], { fm }), B('vohoa', [x0 + .25, y1, z0 + .25], [x1 - .25, y1 + .35, z1], { c: [(x0 + x1) / 2, (z0 + z1) / 2], fm: { south: 'nhan' } })];
      for (let x = x0 + .35; x < x1 - .5; x += 1.25) out.push(B('vonuong', [x, y0, z0 - .3], [x + .75, y1, z0], {}));
      for (let z = z0 + .3; z < z1 - .5; z += 1.2) { out.push(B('vonuong', [x0 - .3, y0, z], [x0, y1, z + .7], {})); out.push(B('vonuong', [x1, y0, z], [x1 + .3, y1, z + .7], {})); }
      return out;
    };
    return half(5.0, 0, 11.0, 3.4, 6.0, 9.8, ['south']);
  },
};

// ---------- trang thai an ----------
function elements(dish, o) {
  let els = o.mieng ? MIENG[dish]() : D[dish](o);
  if (dish != 'ca_phe' && o.k) {
    const G_ = Math.max(...els.map(e => e.g == null ? -1 : e.g)) + 1;
    const rm = Math.min(G_ - 1, Math.ceil(G_ * o.k / ((o.max || 3) + 1)));
    els = els.filter(e => e.g == null || e.g >= rm);
  }
  return els;
}

// ---------- ve ----------
const DIRS = ['north', 'east', 'south', 'west', 'up', 'down'];
function frame(e, d) {
  const [x0, y0, z0] = e.f, [x1, y1, z1] = e.t;
  return {
    north: [[x1, y1, z0], [x0 - x1, 0, 0], [0, y0 - y1, 0]], south: [[x0, y1, z1], [x1 - x0, 0, 0], [0, y0 - y1, 0]],
    west: [[x0, y1, z0], [0, 0, z1 - z0], [0, y0 - y1, 0]], east: [[x0, y1, z1], [0, 0, z0 - z1], [0, y0 - y1, 0]],
    up: [[x0, y1, z0], [x1 - x0, 0, 0], [0, 0, z1 - z0]], down: [[x0, y0, z1], [x1 - x0, 0, 0], [0, 0, z0 - z1]],
  }[d];
}
const len = v => Math.hypot(v[0], v[1], v[2]);
function paint(e, d) {
  const [o, u, v] = frame(e, d), w = Math.max(1, Math.round(len(u) * S)), h = Math.max(1, Math.round(len(v) * S));
  const mat = (e.fm && e.fm[d]) || e.n, fn = M[mat];
  if (!fn) throw new Error('thieu chat lieu ' + mat);
  const a = e.r ? e.r[1] * Math.PI / 180 : 0, ox = e.r ? e.r[2] : 0, oz = e.r ? e.r[4] : 0, cs = Math.cos(a), sn = Math.sin(a);
  const data = new Uint8ClampedArray(w * h * 4);
  const c = { w, h, face: d, side: d != 'up' && d != 'down', e, lo: e.f, hi: e.t };
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const s = (i + .5) / w, t = (j + .5) / h;
    const lx = o[0] + u[0] * s + v[0] * t, ly = o[1] + u[1] * s + v[1] * t, lz = o[2] + u[2] * s + v[2] * t;
    c.i = i; c.j = j; c.lx = lx; c.ly = ly; c.lz = lz; c.y = ly;
    c.x = e.r ? ox + cs * (lx - ox) + sn * (lz - oz) : lx;
    c.z = e.r ? oz - sn * (lx - ox) + cs * (lz - oz) : lz;
    let [r, g, b, al = 255] = fn(c);
    if (BEVEL.has(mat) && al == 255) {
      if (h >= 3 && j == 0) { r += (255 - r) * .22; g += (248 - g) * .22; b += (220 - b) * .22; }
      else if ((h >= 3 && j == h - 1) || (w >= 3 && i == w - 1)) { r *= .8; g *= .74; b *= .7; }
    }
    data.set([r, g, b, al], (j * w + i) * 4);
  }
  return { w, h, data };
}

function pack(patches) {
  const order = patches.map((_, i) => i).sort((a, b) => patches[b].h - patches[a].h || patches[b].w - patches[a].w);
  for (const size of [64, 128, 256, 512, 1024]) {
    const pos = []; let x = 0, y = 0, row = 0, ok = true;
    for (const i of order) {
      const { w, h } = patches[i];
      if (x + w > size) { x = 0; y += row; row = 0; }
      if (w > size || y + h > size) { ok = false; break; }
      pos[i] = [x, y, w, h]; x += w; row = Math.max(row, h);
    }
    if (ok) {
      const cv = document.createElement('canvas'); cv.width = cv.height = size; const g = cv.getContext('2d');
      patches.forEach((p, i) => g.putImageData(new ImageData(p.data, p.w, p.h), pos[i][0], pos[i][1]));
      return { size, pos, url: cv.toDataURL() };
    }
  }
  throw new Error('atlas qua lon');
}

const R3 = v => Math.round(v * 1000) / 1000;
function scale(e, k) {
  const f = p => [R3((p[0] - 8) * k + 8), R3(p[1] * k), R3((p[2] - 8) * k + 8)];
  const out = Object.assign({}, e, { f: f(e.f), t: f(e.t) });
  if (e.r) { const o = f([e.r[2], e.r[3], e.r[4]]); out.r = ['y', e.r[1], ...o]; }
  return out;
}

async function show(name, els, faces, atlas, wantShot, wantBB) {
  newProject(Formats.java_block); Project.name = name; unselectAll();
  Project.texture_width = atlas.size; Project.texture_height = atlas.size;
  const tex = new Texture({ name: name + '.png', folder: 'block/food', namespace: 'vn4' }).fromDataURL(atlas.url).add(false);
  tex.uv_width = atlas.size; tex.uv_height = atlas.size;
  const cubes = els.map((e, n) => {
    const c = new Cube({ name: (e.n || 'c') + '_' + n, from: e.f.map(R3), to: e.t.map(R3), autouv: 0, box_uv: false, origin: e.r ? [e.r[2], e.r[3], e.r[4]] : [8, 8, 8], rotation: e.r ? [0, e.r[1], 0] : [0, 0, 0] }).init();
    for (const d of DIRS) {
      const p = faces[n][d];
      if (p == null) { c.faces[d].texture = null; continue; }
      const [x, y, w, h] = atlas.pos[p];
      c.faces[d].texture = tex.uuid; c.faces[d].uv = [x, y, x + w, y + h];
    }
    return c;
  });
  await new Promise(r => setTimeout(r, 220));
  Canvas.updateAll(); unselectAll();
  try { three_grid.visible = false; } catch (e) {}
  let shot = null;
  if (wantShot) {
    const P = Preview.selected, box = new THREE.Box3(); cubes.forEach(c => box.expandByObject(c.mesh)); const mid = box.getCenter(new THREE.Vector3());
    P.camPers.fov = 22; P.camPers.updateProjectionMatrix(); P.controls.target.copy(mid);
    P.camPers.position.copy(mid).addScaledVector(new THREE.Vector3(-.5, .78, 1).normalize(), 66); P.controls.update();
    const clear = els.map(e => e.n == 'nhua' || e.n == 'vanhnhua');
    cubes.forEach((c, i) => { c.mesh.visible = !clear[i]; }); P.render();
    shot = [P.canvas.toDataURL()];
    if (clear.some(x => x)) {
      const depth = new THREE.MeshBasicMaterial({ colorWrite: false }), keep = cubes.map(c => c.mesh.material);
      cubes.forEach((c, i) => { c.mesh.visible = true; if (!clear[i]) { c.mesh.material = depth; c.mesh.renderOrder = -1; } }); P.render();
      shot.push(P.canvas.toDataURL());
      cubes.forEach((c, i) => { c.mesh.material = keep[i]; c.mesh.renderOrder = 0; });
    }
  }
  const bb = wantBB ? Codecs.project.compile() : null;
  Project.saved = true; Project.close(true);
  return { shot, bb };
}

/* files: [{key, k, max, drip, item, mieng, shot, bbmodel}] */
async function dish(name, files) {
  const patches = [], index = new Map(), built = {};
  const add = p => { const k = p.w + 'x' + p.h + ':' + p.data.join(','); if (!index.has(k)) { index.set(k, patches.length); patches.push(p); } return index.get(k); };
  for (const f of files) {
    const els = elements(name, f);
    const faces = els.map(e => {
      const list = (e.faces || (e.f[1] < .05 ? 'north east south west up down' : 'north east south west up')).split(' ');
      return Object.fromEntries(list.map(d => [d, add(paint(e, d))]));
    });
    const k = f.mieng ? 1.4 : f.item && name != 'ca_phe' ? 1.15 : 1;
    built[f.key] = { els: els.map(e => k == 1 ? e : scale(e, k)), faces, f };
  }
  const atlas = pack(patches), out = {};
  for (const [key, { els, faces, f }] of Object.entries(built)) {
    const json = els.map((e, n) => {
      const jf = {};
      for (const d in faces[n]) {
        const [x, y, w, h] = atlas.pos[faces[n][d]];
        jf[d] = { uv: [x * 16 / atlas.size, y * 16 / atlas.size, (x + w) * 16 / atlas.size, (y + h) * 16 / atlas.size], texture: '#0' };
      }
      const je = { from: e.f.map(R3), to: e.t.map(R3), faces: jf };
      if (e.r && e.r[1]) je.rotation = { angle: e.r[1], axis: 'y', origin: [R3(e.r[2]), R3(e.r[3]), R3(e.r[4])] };
      return je;
    });
    const r = f.shot || f.bbmodel ? await show(f.bbmodel ? name : key, els, faces, atlas, f.shot, f.bbmodel) : {};
    out[key] = { elements: json, shot: r.shot, bbmodel: r.bb };
  }
  return { url: atlas.url, size: atlas.size, files: out };
}
return { names: Object.keys(D), mieng: Object.keys(MIENG), dish };
})();
