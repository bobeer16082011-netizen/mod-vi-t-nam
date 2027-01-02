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
    const clear = els.map(e => ['nhua','vanhnhua','thuy','thuyday','vanhthuy','ruou'].includes(e.n));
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
    const k = f.raw ? 1 : f.mieng ? 1.4 : f.item && name != 'ca_phe' && name != 'nuoc_mia' && name != 'ruou_nep' ? 1.15 : 1;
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
const ang = (c, cx, cz) => Math.atan2(c.z - cz, c.x - cx);
const arcOf = c => { const [cx, cz, r] = c.e.c || [8, 8, 6]; return ang(c, cx, cz) * r; };
const inward = c => {
  const n = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] }[c.face];
  if (!n) return false;
  const [cx, cz] = c.e.c || [8, 8], a = c.e.r ? c.e.r[1] * Math.PI / 180 : 0, cs = Math.cos(a), sn = Math.sin(a);
  return (cs * n[0] + sn * n[1]) * (c.x - cx) + (-sn * n[0] + cs * n[1]) * (c.z - cz) < 0;
};
const pal = (c, s, sc, seed) => { const r = R(s); return r[F(N(c, sc, seed) * r.length) % r.length]; };
const edge = (c, w = .55) => { const { d, r } = radial(c); return d > r - w; };
const su = c => {
  const k = F(arcOf(c) * 2);
  if (c.face == 'up') return C(edge(c) ? '1e3a78' : 'dfe7f4');
  if (inward(c)) {
    if (c.e.rim && c.j == 0) return C(mod(k, 4) < 3 ? '22407f' : '5a78b8');
    if (c.e.rim && c.j == 1) return C(mod(k + 2, 4) < 1 ? '22407f' : 'e6ecf8');
    return C(mod(k + c.j, 5) < 2 ? 'a4b8da' : 'dce5f2');
  }
  if (c.e.rim) return C(c.j == 0 ? '22407f' : mod(k, 7) == 0 && c.j == c.h - 1 ? '7c92c0' : 'e4e9ef');
  return C(c.j == c.h - 1 ? 'c3ccd9' : mod(k, 5) < 2 && c.j == c.h - 2 || mod(k, 5) == 2 && c.j == c.h - 3 ? '2a4a8e' : 'dce2ea');
};
const grain = (c, s, sc = 2, seed = 0) => m3(c, s, .18, .22, seed);
Object.assign(M, {
  su, batsu: su,
  suday: c => {
    if (c.face != 'up') return su(c);
    const { d, r, th } = radial(c);
    if (d < r * .2) return C('e8eef8');
    if (d < r * .66) return C(Math.cos(th * 6) + d / r > .55 ? '22407f' : Math.cos(th * 6) > 0 ? 'c8d4ec' : '3c5c9c');
    if (d < r * .82) return C('22407f');
    return C(mod(F(th * r * 1.5), 5) < 2 ? 'a4b8da' : 'dce5f2');
  },
  trangsu: c => c.face == 'up' ? grain(c, 'f4f6fa fbfcfe ffffff') : inward(c) ? C('e9edf3') : C(c.j == 0 ? 'ffffff' : c.j == c.h - 1 ? 'c9d0da' : 'e3e8ee'),
  viencobalt: c => C(c.face == 'up' ? '243a8c' : c.j == 0 ? '2c449c' : 'e3e8ee'),
  suxanh: c => {
    const stroke = mod(F(arcOf(c) * 1.6), 9) < 2;
    if (c.face == 'up') return C(stroke ? '3a64c0' : 'f2f5fa');
    if (inward(c)) return C(stroke && c.j == 0 ? '6c8cd0' : 'e6ebf3');
    return C(c.j == 0 ? 'f6f8fc' : 'd4dbe6');
  },
  suhoa: c => {
    if (c.face == 'up') return C(edge(c) ? '4a3020' : 'f2f4f8');
    if (inward(c)) return C('e9edf4');
    if (c.e.rim && c.j == 0) return C('4a3020');
    const k = F(arcOf(c) * 2), u = mod(k, 5), v = mod(F(c.y * 2) + (mod(F(k / 5), 2) ? 2 : 0), 4);
    if (u == 2 && (v == 0 || v == 2) || v == 1 && (u == 1 || u == 3)) return C('22418c');
    if (u == 2 && v == 1) return C('ffffff');
    return grain(c, 'e2e8f0 e8edf4 f4f7fb');
  },
  dianet: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'f4f6fa' : 'c9d0da');
    const { d, r, th } = radial(c), k = F(th * r * 1.5);
    if (d > r - .45) return C('22449a');
    if (d > r - 1.7) return C(mod(k + F(d * 2), 3) == 0 ? '2c50a8' : mod(k, 3) == 1 ? 'a8bce0' : 'eef2f9');
    return grain(c, 'f0f3f8 f8fafd ffffff');
  },
  diakem: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'f6e8c0' : 'd0bc88');
    const { d, r, th } = radial(c);
    return d > r - 1.6 && mod(F(th * r * 1.3), 4) < 2 ? C(d > r - .8 ? '24468c' : '5678b4') : grain(c, 'ecdcaa f4e6bc faf0d0');
  },
  dua: c => C(c.face == 'up' ? '4a4c56' : c.side && c.j == 0 ? '34363e' : c.face == 'west' || c.face == 'north' ? '24262c' : '15161a'),
  duad: c => C(c.face == 'up' ? '4a4c56' : c.face == 'north' || c.face == 'west' ? (c.i == 0 ? '4a4c56' : '24262c') : (c.i == 0 ? '30323a' : '121317')),
  thot: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'c8904e' : mod(F((c.x + c.z) * 1.5), 5) == 0 ? '7c4c24' : '9a6430');
    const band = mod(F(c.z * 1.4 + Math.sin(c.x * .55) * .8), 5);
    return N(c, 2, 11) > .93 ? C('94602c') : C(['bc8446', 'c99356', 'b47c40', 'd29e62', 'c08a4c'][band]);
  },
  lo: () => C('4a2a10'),
  vo: c => {
    if (c.face == 'up') { const s = mod(F((c.lx + c.lz * .9) * 1.4), 5); const q = mod(F((c.lx + c.lz * .9) * 1.4), 8); return q == 0 ? C('f8d484') : q == 1 ? C('cc8024') : C(N(c, 2, 3) > .85 ? 'eaa840' : 'e29a32'); }
    const h = (c.y - c.lo[1]) / Math.max(c.hi[1] - c.lo[1], .1);
    return C(h > .66 ? 'e49c34' : h > .33 ? 'd4862a' : 'b86c1e');
  },
  sua: c => grain(c, 'eeeadc f8f5ec fffdf8'),
  thach: c => {
    if (c.face != 'up') return C(c.j == 0 ? '3c3244' : c.i == 1 ? '2a222e' : '0f0a10');
    if (c.i == 0 && c.j < 2) return C('b4b4c4');
    return C(c.i == 0 || c.j == 0 ? '50485a' : N(c, 2, 5) > .82 ? '2c2432' : '181218');
  },
  bacha: c => c.face != 'up' ? C('2e6a20') : c.j == F(c.h / 2) || mod(c.i * 2 + c.j, 4) == 0 ? C('8cc850') : grain(c, '3c8a2a 4a9c30 5cb03a'),
  thuy: c => {
    if (c.face == 'up') return alpha(C('f4fbff'), 150);
    if (c.i == 0 || c.i == c.w - 1) return alpha(C('b4cedd'), 130);
    return mod(c.i, 3) == 1 ? alpha(C('ffffff'), 100) : alpha(C('e4f0f6'), 30);
  },
  thuyday: c => alpha(C(c.face == 'up' ? 'e8f6fc' : c.j == 0 ? 'ffffff' : mod(c.i, 2) ? 'b0cada' : 'd8eaf4'), 165),
  vanhthuy: c => alpha(C(c.face == 'up' ? 'ffffff' : 'cfe4f0'), 200),
  mia: c => c.face == 'up' ? grain(c, 'b8cc40 c8da4c dcea6c') : C(c.y < 1.9 ? '2c360c' : c.y < 2.9 ? '4c580a' : c.y < 4.4 ? '707e0e' : c.y > c.e.lv - .9 ? 'b8cc38' : '98ac1e'),
  caymia: c => C(mod(F(c.y * 1.3), 5) == 0 ? 'dcdc98' : c.face == 'up' ? 'e8eeb8' : c.i == 0 ? 'b8cc60' : '94a83c'),
  chanhlat: c => {
    const u = (c.i + .5) / c.w * 2 - 1, v = (c.j + .5) / c.h * 2 - 1, d = Math.max(Math.abs(u), Math.abs(v), (Math.abs(u) + Math.abs(v)) * .72);
    if (d > 1.03) return [0, 0, 0, 0];
    return d > .8 ? C('6c9414') : d > .62 ? C('f4fac8') : mod(Math.atan2(v, u) + .3, 1.047) < .22 || d < .16 ? C('f0f8c0') : C('cce050');
  },
  chum: c => {
    if (c.face == 'up') return C('5a3426');
    if (c.y > 6 && N(c, 2.2, 8) > .86) return C('d8a84a');
    return c.face == 'south' && c.i == 1 ? C('94685a') : grain(c, '4a2a20 573024 66382a');
  },
  chumco: c => C(c.face == 'up' ? '6a4030' : '341c14'),
  nodo: c => c.face == 'up' ? grain(c, 'd02818 dc3020 f04838') : grain(c, 'a01408 c02010 d42c1c'),
  novang: c => c.face == 'up' ? grain(c, 'f6c610 ffd420 ffe860') : grain(c, 'd09800 e4ac00 f4c410'),
  ruou: c => alpha(C(c.face == 'up' ? 'f4fcff' : c.j == 0 ? 'e4f4fa' : c.face == 'south' ? 'b8d8e8' : '98c0d4'), c.face == 'up' || c.j == 0 ? 240 : 205),
  dong: c => {
    if (c.y - c.lo[1] < .45 && c.lo[1] < 1) return C('5a3418');
    const Y = c.face == 'up' ? 0 : c.y * 1.1, wave = Math.abs(Math.sin(c.x * .8 + Math.sin(c.z * 1.1 + Y) * 1.7 + Y * .5));
    if (wave < .15 && N(c, .5, 5) > .42) return C(c.face == 'up' && c.i % 3 == 0 ? '6c3c1c' : '40200c');
    const v = N(c, .42, 21);
    if (c.face == 'up') return c.i % 5 == 0 && c.j % 4 == 0 ? C('fcf4e0') : v > .55 ? grain(c, 'e8d4b4 ecd8ba f0dec2') : grain(c, 'c49c6c cca676 d4b080');
    const t = v > .55 ? 'dcc49c e0c8a2 e4cea8' : 'ac8050 b28656 b88c5c';
    return c.i == 1 && c.w > 3 ? C('ecdcbc') : grain(c, t);
  },
  nep: c => m3(c, 'd4d0be f1eee2 ffffff', .22, .36),
  lachuoi: c => {
    if (c.face != 'up') return C('34701e');
    if (Math.abs(c.x - 8) < .4) return C('b8d870');
    return mod(F((c.x * .45 + c.z) * 2), 5) == 0 ? C('74ac38') : grain(c, '4a8824 529028 5c9c2e');
  },
  lapxuong: c => {
    if (c.face != 'up') return C('8a1c10');
    const { d, r } = radial(c);
    return d > r - .55 ? C('96200e') : N(c, 1.8, 3) > .74 ? C('f0b890') : grain(c, 'bc2c14 cc3c1c dc542c');
  },
  ruoc: c => pal(c, 'c8a060 e4c890 b08040 f0dcae', 2.4, 17),
  patexoi: c => grain(c, 'a8766e bc8a82 cc9e96'),
  hanhphi: c => pal(c, 'a85408 d88818 f4b040', 2, 23),
  hanhxanh: c => c.face == 'up' ? pal(c, '2c8424 48a830 c8e890', 1.6, 2) : grain(c, '1c6418 2c8424 44a030'),
  to: c => {
    if (c.face == 'up') return C(edge(c) ? 'b89c74' : '5c4430');
    const s = N(c, 2, 13);
    if (inward(c)) return C(s > .82 ? '6a5038' : c.e.rim && c.j == 0 ? '584230' : '38281c');
    return C(c.e.rim && c.j == 0 ? 'bca47c' : s > .85 ? '907250' : c.j == c.h - 1 ? '20140c' : '40301f');
  },
  nuocbo: c => { const v = N(c, 1.1, 7); return N(c, 2.5, 3) > .87 ? C('ffa830') : C(v > .62 ? 'd4560c' : v > .3 ? 'bc3e06' : 'a23004'); },
  soibun: c => C(['fff8e8', 'ecdcbc', 'ffffff'][mod(F((c.x * 1.4 + c.z * .7) * 1.4), 3)]),
  bo: c => {
    if (c.face != 'up') return C(mod(c.j, 2) ? '6c3e2a' : '523022');
    const s = mod(F((c.lx + c.lz * .6) * 1.7), 4);
    return s == 0 ? C('c8a088') : grain(c, '84503c 9a644e a87660');
  },
  gioheo: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'f4cc90' : 'c88c50');
    const { d, r } = radial(c);
    return d < r * .26 ? C('fbf2dc') : d < r * .42 ? C('a87448') : d > r - .55 ? C('d49040') : grain(c, 'e0ac68 ecc080 f6d8a0');
  },
  chalua: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'f0d8cc' : 'd4aa98');
    const { d, r } = radial(c);
    return d > r - .55 ? C('d4a492') : N(c, 2, 19) > .87 ? C('a88880') : grain(c, 'ecd4c8 f4e0d6 fceee6');
  },
  giahue: c => grain(c, 'b89468 d8c49c f2e8c8'),
  ngoc: c => {
    if (c.face == 'up') return C(edge(c) ? 'e4f0bc' : 'b4cc88');
    if (inward(c)) return C(c.e.rim && c.j == 0 ? 'c8dc98' : '9cba70');
    return C(c.e.rim && c.j == 0 ? 'e4f0bc' : c.j == c.h - 1 ? '66884a' : N(c, 2, 12) > .82 ? '9cbc6c' : '88aa5a');
  },
  nuocpho: c => { const w = N(c, 2.5, 29); return C(w > .9 ? 'fff2b8' : w < .1 ? 'bc9038' : N(c, 1, 3) > .5 ? 'deba58' : 'd0a844'); },
  bobap: c => {
    if (c.face != 'up') return C(mod(c.j, 2) ? '78403a' : '5c2c24');
    const s = N(c, 1.3, 51);
    return C(s > .8 ? 'e4c4ac' : s < .2 ? '783830' : mod(F((c.lx - c.lz) * 1.8), 5) == 0 ? 'bc8878' : '9c5a4c');
  },
  hanhtay: c => C(c.face == 'up' ? (mod(F((c.x + c.z) * 2), 3) == 0 ? 'd8d8c4' : 'fbfaf2') : 'ccccb8'),
  otlat: c => c.face != 'up' ? C('a81006') : E(c) ? C('d41808') : C(mod(c.i + c.j, 2) ? 'ffc878' : 'f04018'),
  day: c => c.face == 'up' ? grain(c, 'f0e9d6 f7f1e2 fdf9ee') : C(c.j == 0 ? 'fbf7ea' : c.j == c.h - 1 ? 'd0c4a4' : 'ebe2ca'),
  chaque: c => {
    if (c.face == 'up') { const { d, r } = radial(c); return d > r - .5 ? C('d48414') : grain(c, 'f0d4bc f8e2ce fcefe0'); }
    return C(c.j == 0 ? 'f4ac30' : c.j == c.h - 1 ? 'a45808' : mod(F((c.x + c.z) * 2), 4) == 0 ? 'c06c0c' : 'e08c18');
  },
  mutcam: c => c.face == 'up' ? (E(c) ? C('ec6408') : grain(c, 'ff8418 ff9428 ffbc64')) : C('c84c04'),
  mutgung: c => grain(c, 'e4bc50 f4d470 fcea9c'),
  mutdua: c => c.face == 'up' ? grain(c, 'eeece4 f8f7f2 ffffff') : C('d4d0c4'),
  lac: c => c.face == 'up' && c.i == 0 && c.j == 0 ? C('ffffff') : c.side && c.j == c.h - 1 ? C('c8c2b4') : C('efece4'),
  sen: c => c.face == 'up' && c.i == 0 && c.j == 0 ? C('fff4c0') : c.side && c.j == c.h - 1 ? C('c49830') : C('f0d268'),
  omai: c => c.face == 'up' && c.i == 0 && c.j == 0 ? C('e88050') : grain(c, '521006 74200e 94301a'),
  labt: c => mod(F((c.ly + c.lz) * 2.2), 4) == 0 ? C('504c14') : N(c, 1.2, 8) > .62 ? C('8c7c2c') : grain(c, '605c1c 6c681f 7a7426'),
  lat: c => C(c.face == 'up' || c.j == 0 ? 'e4c87c' : 'c4a050'),
  mattet: c => {
    const [cy, cw, r, ax] = c.e.ax, dy = Math.abs(c.ly - cy), dw = Math.abs((ax == 'x' ? c.lz : c.lx) - cw), d = Math.max(dy, dw, (dy + dw) * .7072) / r;
    if (d > .86) return C('55510f');
    if (d > .72) return grain(c, '6c8030 7c9038 8ca044');
    if (d > .38) return grain(c, 'a4aa68 bcbc80 d0cc98');
    if (d > .3) return C('dcbc60');
    return grain(c, '84202e a43848 c05c68');
  },
  giovo: c => { const v = N(c, 1.15, 91); return v > .8 ? C('a87464') : v > .68 ? C('c89888') : grain(c, 'e4c4b4 ecd0c4 f4ded4'); },
  giothu: c => {
    const { d, r } = radial(c);
    if (c.face != 'up') return C(c.j == 0 ? 'f4ded2' : 'd4ac9c');
    if (d > r - .5) return C('dcb4a2');
    const v = N(c, 1.15, 91);
    return v > .76 ? C('96665a') : v > .64 ? C('c09080') : N(c, 1.7, 3) > .84 ? C('fff8f0') : grain(c, 'ead0c4 f0d8cc f6e4da');
  },
  giomat: c => {
    const [cy, cw, r] = c.e.ax, dy = Math.abs(c.ly - cy), dw = Math.abs(c.lz - cw), d = Math.max(dy, dw, (dy + dw) * .7072) / r;
    if (d > .85) return C('d4aa98');
    const v = N(c, 1.15, 91);
    return v > .74 ? C('96665a') : v > .6 ? C('c09080') : grain(c, 'ead0c4 f0d8cc f8e8de');
  },
  dat: c => c.face == 'up' ? grain(c, 'cc7c50 d88458 e49468') : N(c, 3, 6) > .88 ? C('94462a') : inward(c) ? C('9c4c2c') : grain(c, 'b86038 c87048 d47c52'),
  nuockho: c => { const w = N(c, 2, 14); return C(w > .87 ? 'b4581a' : w > .45 ? '5a2206' : '3a1202'); },
  cakho: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'c87018' : '84400a');
    const { d, r } = radial(c);
    return d > r - .6 ? C(mod(F((c.x + c.z) * 2), 3) == 0 ? 'c0c4b8' : '6c766c') : d < r * .2 ? C('f8dca4') : mod(F(ang(c, c.e.c[0], c.e.c[1]) * 2.5), 2) && d < r * .6 ? C('e4a030') : grain(c, 'b8680c cc7e14 e09a2c');
  },
  datv: c => c.face == 'up' ? grain(c, 'a86434 b46e3c c07a46') : c.e.band ? C(c.j == 0 ? 'b06c3c' : '74401f') : inward(c) ? C('6c3a1c') : mod(c.j, 4) == 2 ? C('7a4424') : grain(c, '8c4e2a 9a5830 a66434'),
  nuockq: c => { const w = N(c, 2.2, 33); return C(w > .9 ? 'dce088' : w < .12 ? '6a7220' : N(c, 1, 2) > .5 ? '969a30' : '87892a'); },
  kqvo: c => c.face == 'up' ? pal(c, '5ca02c 86c444 4c8c24', 2, 6) : c.j == c.h - 1 ? C('2c5c14') : pal(c, '3c7a1c 5ca02c 7cbc3c', 2.2, 6),
  kqmat: c => {
    const e = Math.min(c.i, c.j, c.w - 1 - c.i, c.h - 1 - c.j);
    if (e == 0) return pal(c, '4c8c24 6cac34 3c741c', 2, 4);
    if (e == 1) return C('c8e490');
    return grain(c, 'b45c50 c8786c dc9488');
  },
  nuoccanh: c => grain(c, 'a8bc50 bccc64 d0dc80'),
  xiu: c => pal(c, '8c7c70 aa9c90 ccc0b4 5c4c42', 2.2, 7),
  rauxanh: c => grain(c, '3c8c2c 58a838 7cc44c'),
  ngo: c => c.face == 'up' && mod(c.i, 2) ? C('fff0a0') : grain(c, 'e4c040 f4d458 fce47c'),
  thitxao: c => grain(c, '8c7468 a89082 c4ac9c'),
  duamuoi: c => c.face == 'up' ? grain(c, 'b8c05c ccd074 e4e49c') : grain(c, '8c9838 a4ac48 bcc460'),
  thitkho: c => c.face == 'up' ? (N(c, 2, 12) > .8 ? C('d4904c') : grain(c, '6a2c0a 84400f 9c5018')) : C(mod(c.j, 3) == 1 ? 'c89060' : '5a2406'),
  trungkho: c => c.face == 'up' && c.i == 0 && c.j == 0 ? C('fce0a8') : c.side && c.j == c.h - 1 ? C('8c5014') : grain(c, 'c07c28 d08c34 e0a448'),
  mamgo: c => {
    if (c.face != 'up') return C(c.j == 0 ? '8a5c34' : '503018');
    const { d } = radial(c);
    return mod(F(d * 2.2), 5) == 0 ? C('543418') : N(c, 2, 15) > .86 ? C('7c522e') : C('694226');
  },
  mamvanh: c => C(c.face == 'up' ? '94663c' : c.j == 0 ? 'a87444' : '503018'),
  banhtrang: c => {
    if (c.face == 'down') return C('d4dace');
    const L = c.lz - (c.e.f[2] + c.e.t[2]) / 2, X = c.lx - (c.e.f[0] + c.e.t[0]) / 2, Y = c.face == 'up' ? X : c.ly - 1.6, p = mod(L + 4.4, 4.4);
    if (p < 2.2) {
      const d = Math.hypot(p - 1.1, Y - .35);
      if (d < 1.35 && d > .25) return C(mod(F(Math.atan2(Y - .35, p - 1.1) * 2.6), 3) == 0 ? 'fcdcc8' : d > .95 ? 'e87444' : 'f4a478');
    } else if (p > 2.7 && p < 4.1 && Math.abs(Y - (p - 3.4) * .7) < .6) return C(Math.abs(Y - (p - 3.4) * .7) < .2 ? '9cbc80' : '5c8c48');
    return C(N(c, 1.5, 71) > .8 ? 'fbfdf6' : 'e6ede2');
  },
  cuonmat: c => {
    if (E(c)) return C('e4ebe0');
    const v = N(c, 2, 27);
    return v > .68 ? C('f08c58') : v > .36 ? pal(c, '4c8c2c 6cac3c', 2, 5) : C('f6f6ec');
  },
  sotlac: c => grain(c, '7c3c0a 8e4a10 a25c18'),
  lacbam: c => pal(c, 'e8c888 d4a860 f4dca8', 2, 3),
  nemran: c => { const v = N(c, 2, 43); return C(v > .88 ? 'fcc454' : v < .1 ? 'b86808' : c.face == 'up' ? 'e89c24' : 'd48414'); },
  nemcut: c => E(c) ? C('c87408') : pal(c, '5c2c0c 8c4c18 b47830 d09c48', 2, 44),
});
['nemran', 'chaque', 'thitkho', 'gioheo', 'mutcam', 'kqvo'].forEach(m => BEVEL.delete(m));
['nemran', 'thitkho', 'vo'].forEach(m => BEVEL.add(m));

const bowl = (m, md, cx, cz, r, y0, h) => [
  ...disc(m, cx, cz, r * .58, y0, y0 + .5),
  ...disc(md, cx, cz, r - 1.4, y0 + .5, y0 + h * .3),
  ...ring(m, cx, cz, r - .9, y0 + .45, y0 + h * .56, .75),
  ...ring(m, cx, cz, r, y0 + h * .54, y0 + h, 1.15, { rim: true }),
];
const inR = r => r - 1.1;
const disc2 = (m, cx, cz, r, y0, y1, o = {}) => {
  const a = r * .5, oo = Object.assign({ c: [cx, cz, r] }, o);
  return [B(m, [cx - r, y0, cz - a], [cx + r, y1, cz + a], oo), B(m, [cx - a, y0, cz - r], [cx + a, y1 - .012, cz + r], oo), B(m, [cx - r * .82, y0, cz - r * .82], [cx + r * .82, y1 - .024, cz + r * .82], oo)];
};
const plate = (m, rim, cx, cz, r, y0, h) => [...disc2(m, cx, cz, r - .5, y0, y0 + .45), ...ring(rim, cx, cz, r, y0, y0 + h, .7)];
const khoi = (m, cx, cz, tiers, cuts) => {
  const out = [];
  tiers.forEach(([r, y0, y1]) => [[r, r * .55, 0], [r * .55, r, .012], [r * .8, r * .8, .024]].forEach(([hx, hz, dy]) => {
    for (let s = 0; s < cuts.length - 1; s++) {
      const x0 = Math.max(cx - hx, cuts[s]), x1 = Math.min(cx + hx, cuts[s + 1]);
      if (x1 - x0 > .1) out.push(B(m, [x0, y0, cz - hz], [x1, y1 - dy, cz + hz], { g: cuts.length - 2 - s, c: [cx, cz, r] }));
    }
  }));
  return out;
};
const cum = (rnd, m, cx, cz, rad, n, w, h, d, y, lift = .35) => Array.from({ length: n }, (_, i) => {
  const a = i * 2.4 + rnd() * .5, q = rad * Math.sqrt((i + .5) / n), x = cx + Math.cos(a) * q, z = cz + Math.sin(a) * q;
  return bit(rnd, m, x, y + (1 - q / rad) * lift * 2 + (i % 3) * .11, z, w, h, d, { r: ry(ANG[F(rnd() * 5)], x, z) });
});
const box = (m, x, y, z, w, h, d, a = 0, o = {}) => B(m, [x - w / 2, y, z - d / 2], [x + w / 2, y + h, z + d / 2], Object.assign(a ? { r: ry(a, x, z) } : {}, o));
const doidua = (cx, cz, y, a, len) => {
  const r = ry(a, cx, cz), h = len / 2, out = [];
  [-.5, .5].forEach(dz => out.push(B('dua', [cx - h, y, cz + dz - .18], [cx, y + .38, cz + dz + .18], { r }), B('dua', [cx, y - .01, cz + dz - .27], [cx + h, y + .46, cz + dz + .27], { r })));
  return out;
};
const glass = (cx, cz, hw, y0, h) => {
  const W = .26, t = .5, a = cx - hw, b = cx + hw, c0 = cz - hw, d = cz + hw, y1 = y0 + h, out = [B('thuyday', [a + .1, y0, c0 + .1], [b - .1, y0 + .8, d - .1])];
  out.push(B('thuy', [a + t, y0 + .8, c0], [b - t, y1, c0 + W], { faces: 'north south' }), B('thuy', [a + t, y0 + .8, d - W], [b - t, y1, d], { faces: 'north south' }),
    B('thuy', [a, y0 + .8, c0 + t], [a + W, y1, d - t], { faces: 'west east' }), B('thuy', [b - W, y0 + .8, c0 + t], [b, y1, d - t], { faces: 'west east' }));
  [[a + .15, c0 + .15], [b - .55, c0 + .15], [a + .15, d - .55], [b - .55, d - .55]].forEach(([x, z]) => out.push(B('thuy', [x, y0 + .8, z], [x + .4, y1, z + .4], { faces: 'north south east west' })));
  out.push(B('vanhthuy', [a + t, y1, c0 - .05], [b - t, y1 + .3, c0 + .35]), B('vanhthuy', [a + t, y1, d - .35], [b - t, y1 + .3, d + .05]),
    B('vanhthuy', [a - .05, y1, c0 + t], [a + .35, y1 + .3, d - t]), B('vanhthuy', [b - .35, y1, c0 + t], [b + .05, y1 + .3, d - t]));
  [[a + .1, c0 + .1], [b - .6, c0 + .1], [a + .1, d - .6], [b - .6, d - .6]].forEach(([x, z]) => out.push(B('vanhthuy', [x, y1, z], [x + .5, y1 + .29, z + .5])));
  return out;
};
const liq = (m, cx, cz, hw, y0, y1) => B(m, [cx - hw, y0, cz - hw], [cx + hw, y1, cz + hw], { faces: 'north south east west up', lv: y1 });

Object.assign(D, {
  banh_mi() {
    const out = [B('thot', [.5, 0, 2.0], [13.6, 1.1, 14.4]), B('thot', [13.6, .15, 6.4], [16, .95, 10.0]), B('thot', [.9, 1.1, 2.4], [13.2, 1.14, 14.0]), B('lo', [14.5, .96, 7.7], [15.3, .98, 8.7])];
    const loaf = (cx, cz, g0) => {
      const r = ry(22.5, cx, cz);
      [-1, 1].forEach(s => {
        const seg = [], bx = (m, x0, y0, z0, x1, y1, z1, fm) => seg.push(B(m, [cx + (s < 0 ? -x1 : x0), y0, cz + z0], [cx + (s < 0 ? -x0 : x1), y1, cz + z1], fm ? { r, fm } : { r }));
        bx('vo', 0, 1.14, -1.75, 4.5, 2.3, 1.75, { up: 'ruot' });
        bx('vo', 4.5, 1.3, -1.45, 5.4, 2.85, 1.45);
        bx('vo', 5.4, 1.55, -1.0, 6.0, 2.65, 1.0);
        bx('vo', 6.0, 1.8, -.55, 6.45, 2.4, .55);
        bx('vo', 0, 2.3, -1.75, 4.5, 3.6, -.6, { south: 'ruot' });
        bx('vo', 0, 3.6, -1.55, 4.3, 4.15, -.75);
        bx('vo', 0, 2.3, 1.1, 4.5, 2.8, 1.75, { north: 'ruot' });
        bx('pate', 0, 2.3, -.6, 4.45, 2.65, 1.1);
        [0, 2.2].forEach(d => {
          bx('jambon', d + .15, 2.65, -.55, d + 1.35, 3.75, -.05);
          bx('dualeo', d + .8, 2.65, .5, d + 2.3, 3.35, .95);
          bx('dochua', d + .25, 2.65, -.05, d + 1.95, 3.15, .5);
          bx('rauxanh', d + 1.35, 3.1, -.5, d + 2.15, 3.8, .25);
        });
        bx('otdai', .8, 3.15, .2, 2.0, 3.55, .65);
        bx('rauxanh', 4.3, 2.85, -.1, 5.1, 3.25, .95);
        out.push(...G(g0 + (s > 0 ? 0 : 1), seg));
      });
    };
    loaf(7.2, 5.9, 0);
    loaf(6.9, 10.8, 2);
    return out;
  },
  suong_sao(o) {
    const k = o.k || 0, lv = [3.6, 3.1, 2.6, 2.1, 1.7][k];
    const out = [...disc('trangsu', 8, 8, 7.4, 0, .45), ...ring('trangsu', 8, 8, 7.8, 0, .85, .6), ...bowl('trangsu', 'trangsu', 8, 8, 6.3, .45, 4.3)];
    if (k < 4) {
      out.push(...disc('sua', 8, 8, inR(6.3), 1.6, lv));
      [[5.8, 6.4, 22.5], [10.2, 7.4, 45], [5.6, 9.2, -45], [9.6, 10.2, 22.5], [8.8, 5.4, -22.5], [7.4, 10.8, -22.5], [7.6, 8.2, 0], [6.8, 5.0, 45]].slice(0, [8, 6, 4, 2][k]).forEach(([x, z, a], i) => out.push(box('thach', x, lv - .8 + (i % 3) * .27, z, 2.3, 1.45, 1.35, a)));
      if (k < 3) [[8.2, 7.6, 2.8, 1.3, 0], [8.3, 7.7, 1.3, 2.8, 22.5], [9.3, 6.6, 2.0, 1.1, -45], [7.0, 8.8, 2.0, 1.1, -45]].forEach(([x, z, w, d, a], i) => out.push(box('bacha', x, lv + .95 + i * .09, z, w, .22, d, a)));
    }
    return out;
  },
  gio_cha() {
    const rnd = rng('giothu'), out = [...disc('trangsu', 8, 8, 7.5, 0, .5), ...ring('viencobalt', 8, 8, 7.95, 0, .95, .55)];
    for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283 - .6, x = 8 + Math.cos(a) * 4.5, z = 8 + Math.sin(a) * 4.5; out.push(...G(3 - F(i / 2.5), disc('giothu', x, z, 2.7, .5 + i * .11, 1.15 + i * .11))); }
    out.push(...leaves(rnd, ['rauxanh', 'la', 'rauxanh', 'xalach'], 8, 8, 1.4, 34, 2.4, 1.9, 1.3));
    return out;
  },
  goi_cuon() {
    const rnd = rng('goicuon'), out = [...disc('diaden', 8, 8, 7.8, 0, .6), ...ring('diaden', 8, 8, 8, 0, 1.05, .55)];
    [[3.3, 9.2], [6.1, 8.6], [8.9, 8.0], [11.7, 7.4]].forEach(([x, z], i) => {
      const r = ry(-22.5, x, z), fm = { south: 'cuonmat', north: 'cuonmat' };
      out.push(...G(i, [B('banhtrang', [x - 1.0, .6, z - 4.4], [x + 1.0, 2.1, z + 4.4], { r, fm }), B('banhtrang', [x - .65, 2.1, z - 4.2], [x + .65, 2.7, z + 4.2], { r, fm })]));
    });
    out.push(...sauce('su', 'sotlac', 12.6, 12.5, 2.4, .6));
    [[12.2, 12.2], [13.1, 12.7], [12.4, 13.2], [13.0, 11.9]].forEach(([x, z]) => out.push(box('lacbam', x, 1.85, z, .6, .3, .55, 22.5)));
    out.push(...leaves(rnd, ['bacha', 'la', 'bacha'], 3.6, 3.2, .7, 22, 2.4, 2.0, 1.3));
    return out;
  },
  nem_ran() {
    const rnd = rng('nemran'), out = [...disc('trangsu', 7.3, 8.6, 6.9, 0, .5), ...ring('suxanh', 7.3, 8.6, 7.3, 0, 1.0, .65)];
    [[4.2, 4.6, 0], [7.4, 3.6, 22.5], [10.4, 5.0, -22.5], [2.8, 8.2, -45], [12.2, 8.4, 45]].forEach(([x, z, a], i) => out.push(box('xalach', x, .5 + i * .12, z, 3.8, .45, 2.8, a)));
    out.push(...leaves(rnd, ['bacha', 'la', 'rauxanh'], 6.8, 3.8, 1.2, 20, 2.6, 1.6, 1.1));
    const roll = (x, y, z0, z1, g) => {
      const fm = { south: 'nemcut', north: 'nemcut' };
      return G(g, [B('nemran', [x - .98, y + .35, z0], [x + .98, y + 1.55, z1], { fm }), B('nemran', [x - .62, y, z0 + .01], [x + .62, y + 1.9, z1 - .01], { fm })]);
    };
    [3.5, 6.05, 8.6, 11.15].forEach((x, i) => out.push(...roll(x, .55, 6.6 + (i % 2) * .4, 13.8 + (i % 2) * .4, 3 + i)));
    [4.75, 7.3, 9.85].forEach((x, i) => out.push(...roll(x, 2.4, 6.0 + (i % 2) * .5, 13.0 + (i % 2) * .5, i)));
    out.push(...sauce('su', 'nuocmam', 13.3, 2.9, 2.5, 0));
    [[12.8, 2.5], [13.9, 3.3], [13.4, 2.2], [12.7, 3.6]].forEach(([x, z], i) => out.push(box(i % 2 ? 'toi' : 'ot', x, 1.25, z, .6, .18, .6, 45)));
    return out;
  },
  nuoc_mia(o) {
    const k = o.k || 0, lv = [8.4, 6.8, 5.1, 3.3, 0][k], out = glass(8, 8, 3.5, 0, 9.6);
    if (k < 4) {
      out.push(liq('mia', 8, 8, 3.1, .8, lv));
      [[6.6, 6.8, 22.5], [9.3, 7.1, -22.5], [9.2, 9.4, 45], [7.1, 9.3, 0]].slice(0, [4, 4, 3, 2][k]).forEach(([x, z, a], i) => out.push(box('da', x, lv - .55 + i * .12, z, 1.7, 1.25, 1.7, a)));
    }
    out.push(box('caymia', 5.9, 1.0, 7.9, .95, 12.6, .95));
    out.push(B('chanhlat', [9.4, 8.4, 11.45], [13.4, 12.4, 11.8], { faces: 'north south' }));
    return out;
  },
  ruou_nep(o) {
    const k = o.k || 0, lv = [4.5, 3.6, 2.7, 1.8, 0][k];
    const cz = 5.8, out = [...disc('chum', 8, cz, 3.1, 0, .9), ...disc('chum', 8, cz, 4.2, .9, 2.5), ...disc('chum', 8, cz, 5.0, 2.5, 6.7), ...disc('chum', 8, cz, 4.4, 6.7, 8.3), ...disc('chum', 8, cz, 3.2, 8.3, 9.3), ...disc('chumco', 8, cz, 2.6, 9.3, 10.3), ...disc('nodo', 8, cz, 3.3, 10.3, 11.2)];
    [-1, 1].forEach(s => {
      out.push(B('nodo', [8 + s * 3.2 - .5, 9.4, cz - .9], [8 + s * 3.2 + .5, 10.4, cz + .9]));
      out.push(box('novang', 8 + s * 1.9, 11.2, cz, 2.6, .7, 1.4, s * 22.5), box('novang', 8 + s * 3.0, 11.6, cz - .5 * s, 1.0, .8, 1.4, s * 22.5), box('novang', 8 + s * .9, 9.4, cz + 3.35, .8, 1.9, .35));
    });
    out.push(box('novang', 8, 11.2, cz, 1.3, 1.1, 1.5));
    out.push(...glass(10.6, 12.9, 2.25, 0, 5.2));
    if (k < 4) out.push(liq('ruou', 10.6, 12.9, 1.9, .8, lv));
    return out;
  },
  thit_dong() {
    const out = [...disc('dianet', 8, 8, 7.4, 0, .45), ...ring('dianet', 8, 8, 7.85, 0, .95, .65)];
    out.push(...khoi('dong', 8, 8, [[5.4, .45, 2.9], [4.8, 2.9, 4.4], [3.4, 4.4, 5.35]], [0, 6, 8, 10, 16]));
    return out;
  },
  xoi() {
    const rnd = rng('xoi'), seg = x => 3 - Math.max(0, Math.min(3, F((x - 2.6) / 2.75)));
    const out = [B('lachuoi', [1.6, 0, .6], [14.4, .35, 15.4]), B('lachuoi', [.4, .02, 2.4], [15.6, .33, 13.6])];
    out.push(...khoi('nep', 8, 8.5, [[5.9, .35, 1.8], [5.1, 1.8, 2.8], [3.9, 2.8, 3.5]], [0, 5.4, 8, 10.6, 16]));
    for (let i = 0; i < 16; i++) { const a = i * 2.4, q = 4 + (i % 3) * .7, x = 8 + Math.cos(a) * q, z = 8.5 + Math.sin(a) * q; out.push(box('nep', x, q > 5 ? 1.5 : 2.6, z, .8, .45, .6, ANG[i % 5], { g: seg(x) })); }
    [[4.9, 5.7, 3.45], [6.5, 4.9, 3.7], [5.6, 7.3, 3.6]].forEach(([x, z, y]) => out.push(...G(seg(x), disc('lapxuong', x, z, 1.55, y, y + .55))));
    [[10.4, 5.9, 3.4, 3.2, 1.0, 3.0], [10.3, 5.8, 4.4, 2.3, .6, 2.0]].forEach(([x, z, y, w, h, d]) => out.push(box('patexoi', x, y, z, w, h, d, 22.5, { g: seg(x) })));
    cum(rnd, 'ruoc', 9.2, 9.0, 2.7, 30, 1.5, .35, .4, 3.35).forEach(e => out.push(Object.assign(e, { g: seg(e.f[0] + .7) })));
    cum(rnd, 'hanhphi', 7.2, 7.4, 1.6, 12, .9, .4, .55, 3.7).forEach(e => out.push(Object.assign(e, { g: seg(e.f[0] + .4) })));
    cum(rnd, 'hanhxanh', 7.2, 11.4, 2.6, 24, .95, .7, .75, 3.1).forEach(e => out.push(Object.assign(e, { g: seg(e.f[0] + .4) })));
    return out;
  },
  bun_bo_hue() {
    const rnd = rng('bunbo'), out = [...bowl('to', 'to', 8, 8, 7.9, 0, 5.8), ...disc('nuocbo', 8, 8, inR(7.9), 1.7, 4.4)];
    [[3.9, 9.4, 45], [4.6, 11.2, 22.5], [7.4, 12.6, 0], [10.4, 12.0, -22.5], [12.0, 10.2, -45], [3.8, 6.2, -45], [9.0, 11.2, -22.5], [6.0, 12.0, 22.5]].forEach(([x, z, a], i) => out.push(box('soibun', x, 4.25 + (i % 3) * .08, z, 3.0, .38, .45, a)));
    out.push(...G(1, [box('bo', 5.4, 4.4, 8.6, 3.6, .8, 2.9, -22.5), box('bo', 5.0, 5.2, 8.4, 2.4, .25, 1.9, -22.5)]));
    out.push(...G(0, [box('bo', 7.4, 4.55, 10.5, 3.5, .8, 2.7, 22.5)]));
    out.push(...G(2, disc('gioheo', 11.0, 9.2, 2.25, 4.3, 5.7)));
    out.push(...G(3, disc('chalua', 10.8, 5.0, 2.35, 4.3, 4.95)));
    cum(rnd, 'giahue', 7.2, 6.2, 2.2, 22, 2.2, .35, .35, 4.5, .9).forEach(e => out.push(Object.assign(e, { g: 2 })));
    out.push(...G(3, leaves(rnd, ['la', 'bacha', 'rauxanh'], 6.6, 4.8, 5.3, 20, 2.2, 1.8, 1.2)));
    [[8.4, 8.2], [9.0, 7.0], [7.0, 7.9], [11.2, 11.0]].forEach(([x, z], i) => out.push(box(i % 2 ? 'hanhxanh' : 'ot', x, 4.6 + i * .08, z, .8, .35, .6, 45, { g: 1 })));
    return out;
  },
  pho() {
    const rnd = rng('pho'), out = [...bowl('ngoc', 'ngoc', 8, 8, 7.9, 0, 5.4), ...disc('nuocpho', 8, 8, inR(7.9), 1.6, 4.15)];
    [[4.2, 9.8, 45], [5.4, 11.6, 22.5], [8.2, 12.4, 0], [4.0, 6.6, -45], [5.0, 5.2, -22.5], [10.6, 11.4, -22.5]].forEach(([x, z, a], i) => out.push(box('soibun', x, 4.0 + (i % 3) * .08, z, 3.0, .35, .5, a)));
    [[4.9, 8.4, -22.5, 4.2, 0], [7.0, 9.1, -22.5, 4.55, 1], [9.1, 9.9, -22.5, 4.9, 2]].forEach(([x, z, a, y, g]) => out.push(...G(g, [box('bobap', x, y, z, 2.2, .6, 4.6, a), box('bobap', x, y - .02, z, 2.8, .55, 3.0, a)])));
    [[11.6, 7.4, 2.6], [11.9, 8.8, 3.2], [11.4, 10.2, 2.4], [10.6, 6.4, 2.2]].forEach(([x, z, l], i) => out.push(box('hanhtay', x, 4.3 + i * .14, z, l, .32, .5, i % 2 ? 22.5 : -22.5, { g: 3 }), box('hanhtay', x + .9, 4.35 + i * .13, z + .65, .5, .32, 1.6, i % 2 ? -22.5 : 22.5, { g: 3 })));
    for (let i = 0; i < 7; i++) out.push(box('hanhxanh', 6.0 + i * .75, 4.35 + (i % 3) * .2, 4.0 + (i % 2) * .6, .4, .35, 4.0, i % 2 ? 45 : 22.5, { g: 3 }));
    out.push(...G(3, leaves(rnd, ['la', 'rauxanh', 'la'], 10.4, 4.8, 4.5, 22, 2.2, 1.5, 1.0)));
    [[7.4, 6.6, 5.0], [8.8, 7.4, 5.3], [6.9, 7.9, 5.25]].forEach(([x, z, y], i) => out.push(...G(i % 3, disc2('otlat', x, z, .85, y, y + .3))));
    return out;
  },
  banh_day() {
    const out = [...disc('diakem', 8, 8, 7.6, 0, .55), ...ring('diakem', 8, 8, 7.95, 0, 1.05, .6)];
    [[4.4, 5.8], [8.4, 4.2], [11.9, 6.6], [5.9, 10.9], [10.6, 10.8]].forEach(([x, z], i) => {
      out.push(box('lachuoi', x, .55 + i * .03, z, 4.0, .25, 4.0, ANG[(i * 2) % 5]));
      out.push(...G(i, [...disc('day', x, z, 1.65, .8, 1.8), ...disc('chaque', x, z, 1.85, 1.8, 3.25), ...disc('day', x, z, 1.65, 3.25, 4.15), ...disc('day', x, z, 1.1, 4.15, 4.55)]));
    });
    return out;
  },
  mut_tet() {
    const rnd = rng('mut'), out = [...tray(8, 8, 7.9)];
    const put = (g, list) => out.push(...G(g, list));
    put(0, [...disc2('mutcam', 4.3, 8.8, 1.6, .6, 1.15), ...disc2('mutcam', 5.3, 11.0, 1.6, .85, 1.4), ...disc2('mutcam', 3.9, 10.9, 1.5, 1.2, 1.75), ...disc2('mutcam', 4.9, 9.7, 1.5, 1.5, 2.05)]);
    put(1, cum(rnd, 'mutgung', 5.2, 5.1, 2.1, 14, 1.4, .55, 1.1, .6, .6));
    put(2, cum(rnd, 'mutdua', 9.0, 4.0, 2.0, 16, 2.4, .35, .5, .6, .7));
    put(3, cum(rnd, 'lac', 11.8, 7.5, 2.2, 22, 1.05, .8, .85, .6, .5));
    put(4, cum(rnd, 'sen', 9.9, 11.5, 2.1, 18, 1.0, .9, 1.0, .6, .5));
    put(5, cum(rnd, 'omai', 8.0, 8.0, 1.5, 9, 1.4, .9, 1.2, .6, .6));
    return out;
  },
  banh_tet() {
    const out = [], axis = (x0, x1, y0, z, R0, m, fm, o, g) => {
      const cy = y0 + R0;
      return [[R0 * .45, R0, 0], [R0, R0 * .45, .012], [R0 * .78, R0 * .78, .024]].map(([hz, hy, dy]) => B(m, [x0 + dy, cy - hy, z - hz], [x1 - dy, cy + hy, z + hz], Object.assign({ fm, ax: [cy, z, R0, 'x'], g }, o)));
    };
    const ends = { east: 'mattet', west: 'mattet' };
    [[1.2, 7.8, 2], [7.8, 14.4, 3]].forEach(([x0, x1, g]) => {
      out.push(...axis(x0, x1, 0, 11.4, 2.5, 'labt', ends, {}, g));
      for (let x = x0 + .7; x < x1 - .5; x += 1.9) out.push(...axis(x, x + .38, -.02, 11.4, 2.62, 'lat', {}, {}, g));
    });
    out.push(box('lat', 7.8, 5.0, 11.4, 12.4, .22, .3, 0, { g: 2 }));
    const slice = (cx, z0, z1, g, R0) => {
      const cy = R0;
      return [[R0 * .45, R0, 0], [R0, R0 * .45, .012], [R0 * .78, R0 * .78, .024]].map(([hx, hy, dz]) => B('labt', [cx - hx, cy - hy, z0 + dz], [cx + hx, cy + hy, z1 - dz], { fm: { south: 'mattet', north: 'mattet' }, ax: [cy, cx, R0, 'z'], g }));
    };
    out.push(...slice(4.9, 4.0, 6.4, 0, 2.7), ...slice(10.8, 4.4, 6.8, 1, 2.7));
    return out;
  },
  mam_com() {
    const rnd = rng('mam'), out = [...disc('mamgo', 8, 8, 7.7, 0, .65), ...ring('mamvanh', 8, 8, 8, 0, 1.15, .55)];
    const dish = (cx, cz, r, h) => out.push(...plate('trangsu', 'suxanh', cx, cz, r, .65, Math.max(.8, h * .62)));
    dish(8.0, 3.9, 3.35, 2.6);
    out.push(...disc('nuoccanh', 8, 3.9, 2.75, 1.1, 2.0));
    [[7.0, 2.9], [9.2, 3.2], [7.5, 5.0], [9.1, 4.9]].forEach(([x, z]) => out.push(...disc2('xiu', x, z, .65, 1.7, 2.75)));
    [[8.2, 2.5, 'carot'], [6.5, 4.0, 'carot'], [8.4, 4.0, 'rauxanh'], [9.9, 4.1, 'rauxanh'], [7.9, 5.9, 'rauxanh']].forEach(([x, z, m], i) => out.push(box(m, x, 1.98 + i * .03, z, 1.2, .25, .6, ANG[i])));
    dish(3.8, 8.1, 3.1, 1.15);
    ['thitxao', 'carot', 'rauxanh', 'ngo', 'thitxao', 'carot'].forEach((m, i) => out.push(...cum(rnd, m, 3.8 + Math.cos(i) * .7, 8.1 + Math.sin(i) * .7, 2.0, 6, m == 'ngo' ? 1.7 : 1.15, m == 'carot' ? .35 : .55, m == 'ngo' ? .45 : .9, 1.1 + i * .12, .5)));
    dish(12.4, 5.9, 2.55, 1.15);
    out.push(...cum(rnd, 'duamuoi', 12.4, 5.9, 1.6, 12, 2.0, .55, .6, 1.1, .6), box('ot', 12.0, 2.75, 5.5, .6, .2, .4, 45), box('ot', 13.0, 2.6, 6.4, .6, .2, .4, -45));
    dish(8.2, 8.5, 1.65, 1.35);
    out.push(...disc2('nuocmam', 8.2, 8.5, 1.15, 1.1, 1.75), box('ot', 7.9, 1.75, 8.3, .5, .15, .4, 45), box('ot', 8.6, 1.75, 8.8, .5, .15, .4, -22.5));
    dish(10.3, 11.6, 3.25, 1.6);
    out.push(...disc2('nuockho', 10.3, 11.6, 2.7, 1.1, 1.5));
    [[9.0, 10.6, 22.5], [10.9, 10.2, -22.5], [10.0, 12.2, 45], [11.6, 12.6, 0], [9.2, 13.0, -22.5]].forEach(([x, z, a], i) => out.push(box('thitkho', x, 1.4 + (i % 2) * .25, z, 1.7, 1.3, 1.25, a)));
    [[11.9, 11.2], [8.8, 11.7], [10.6, 13.6], [10.4, 11.2]].forEach(([x, z], i) => out.push(...disc2('trungkho', x, z, .72, 1.4 + (i == 3 ? 1.0 : 0), 2.75 + (i == 3 ? 1.0 : 0))));
    dish(13.4, 9.5, 1.95, .95);
    out.push(...leaves(rnd, ['la', 'rauxanh', 'la'], 13.4, 9.5, 1.1, 14, 1.3, 1.4, .9), box('carot', 13.2, 2.5, 9.3, 1.1, .35, 1.1, 45));
    out.push(...bowl('suxanh', 'trangsu', 4.7, 11.9, 2.55, .65, 2.5), ...disc2('com', 4.7, 11.9, 1.95, 1.4, 3.2), ...disc2('com', 4.7, 11.9, 1.4, 3.2, 3.9), ...disc2('com', 4.7, 11.9, .75, 3.9, 4.4));
    out.push(B('dua', [6.9, 1.2, 10.2], [7.25, 1.6, 15.9]), B('dua', [7.5, 1.2, 10.2], [7.85, 1.6, 15.9]));
    return out;
  },
  bat_com() {
    const rnd = rng('batcom'), out = [...bowl('suhoa', 'suhoa', 8, 8, 6.7, 0, 5.0)];
    out.push(...disc('com', 8, 8, inR(6.7) + .15, 1.5, 4.85), ...disc('com', 8, 8, 4.25, 4.85, 5.6), ...disc('com', 8, 8, 2.9, 5.6, 6.14));
    for (let i = 0; i < 18; i++) { const a = i * 2.4, q = 1.2 + rnd() * 3.4, x = 8 + Math.cos(a) * q, z = 8 + Math.sin(a) * q; out.push(box('com', x, q > 4 ? 4.8 : q > 2.8 ? 5.4 : 6.0, z, 1.0, .35, .5, ANG[i % 5])); }
    out.push(...doidua(8, 2.7, 5.0, 0, 14.4));
    return out;
  },
  doi_dua() {
    const out = [];
    [6.4, 9.6].forEach(x => [[0, 6, .9], [6, 11, .72], [11, 16, .54]].forEach(([y0, y1, w]) => out.push(B('duad', [x - w / 2, y0, 8 - w / 2], [x + w / 2, y1, 8 + w / 2], { faces: 'north south east west up down' }))));
    return out;
  },
  ca_kho(o) {
    const k = o.k || 0, out = [...bowl('dat', 'dat', 8, 8, 7.35, 0, 5.4)];
    out.push(B('dat', [0, 3.6, 6.4], [1.1, 4.8, 9.6]), B('dat', [14.9, 3.6, 6.4], [16, 4.8, 9.6]));
    out.push(...disc('nuockho', 8, 8, inR(7.35), 1.6, k < 4 ? 3.35 : 2.0));
    const parts = [
      [box('bachi', 4.2, 3.2, 9.8, 2.6, 1.0, 1.8, 45), box('bachi', 11.6, 3.2, 6.0, 2.6, 1.0, 1.8, -45), box('bachi', 6.0, 3.1, 12.0, 2.4, 1.0, 1.7, -22.5)],
      disc('cakho', 9.9, 10.0, 2.7, 3.0, 4.6),
      [box('thitkho', 12.4, 3.2, 9.2, 1.8, 1.0, 1.4, 22.5), box('thitkho', 4.6, 3.1, 7.4, 1.7, 1.0, 1.4, -22.5)],
      [...disc('cakho', 7.2, 6.2, 3.1, 3.2, 4.9)],
    ];
    parts.slice(k).forEach(p => out.push(...p));
    if (k < 3) [[6.2, 5.0, 45], [9.0, 6.6, -22.5], [10.4, 10.6, 22.5], [6.8, 9.4, -45]].slice(k).forEach(([x, z, a], i) => out.push(box('otdai', x, 4.9 + i * .03, z, 2.6, .4, .75, a)));
    if (k < 4) [[7.6, 4.6], [5.4, 7.0], [8.8, 8.6], [11.0, 9.2], [9.2, 11.6], [6.4, 10.8], [8.0, 6.0]].slice(k).forEach(([x, z], i) => out.push(box('hanhxanh', x, k < 2 ? 4.95 : 3.4, z, .75, .35, .75, ANG[i % 5])));
    return out;
  },
  canh_kho_qua() {
    const out = [B('datv', [3.2, 0, 3.2], [12.8, 1.2, 12.8]), B('datv', [3, 1.2, 3], [13, 1.7, 13])];
    const walls = (a, b, y0, y1, o) => out.push(B('datv', [a, y0, a], [b, y1, a + 1.2], o), B('datv', [a, y0, b - 1.2], [b, y1, b], o), B('datv', [a, y0, a + 1.2], [a + 1.2, y1, b - 1.2], o), B('datv', [b - 1.2, y0, a + 1.2], [b, y1, b - 1.2], o));
    walls(2.3, 13.7, 1.2, 2.6, { c: [8, 8] });
    walls(1.9, 14.1, 2.6, 4.9, { c: [8, 8] });
    walls(1.4, 14.6, 4.9, 5.8, { c: [8, 8], band: true });
    out.push(B('nuockq', [3.05, 1.7, 3.05], [12.95, 4.5, 12.95], { faces: 'up' }));
    [[5.7, 5.5, 3.9, 2.9], [10.6, 5.9, 2.9, 3.9], [5.4, 10.1, 2.9, 3.9], [10.3, 10.5, 3.9, 2.9]].forEach(([x, z, w, d], i) => out.push(box('kqvo', x, 3.5, z, w, 2.2, d, 0, { g: i, fm: { up: 'kqmat' } })));
    [[8.0, 7.9], [7.6, 4.0], [12.0, 8.4], [4.0, 7.8], [8.4, 12.0], [8.6, 8.8], [3.9, 12.0], [12.1, 3.9]].forEach(([x, z], i) => out.push(box('hanhxanh', x, 4.4, z, .7, .35, .7, ANG[i % 5])));
    return out;
  },
  thot_gio(o) {
    const k = o.k || 0, out = [], piece = (x0, x1) => [[1.0, 2.2, 0], [2.2, 1.0, .012], [1.7, 1.7, .024]].forEach(([hz, hy, dy]) => out.push(B('giovo', [x0 + dy, 2.2 - hy, 8 - hz], [x1 - dy, 2.2 + hy, 8 + hz], { fm: { east: 'giomat', west: 'giomat' }, ax: [2.2, 8, 2.2] })));
    const w = 1.5, whole = 9.6 - k * w, start = 2.2;
    piece(start, start + whole);
    for (let i = 0; i < k; i++) piece(start + whole + .55 + i * (w + .45), start + whole + .55 + i * (w + .45) + w);
    return out;
  },
  thot_dong(o) {
    const k = o.k || 0, n = [1, 2, 3, 4, 4][k], gap = [0, .6, .5, .45, .9][k], w = 8.8 / n, out = [];
    for (let i = 0; i < n; i++) {
      const x0 = 8 - (8.8 + gap * (n - 1)) / 2 + i * (w + gap), z = k == 4 ? (i % 2 ? .6 : -.6) : 0;
      out.push(B('dong', [x0, 0, 5.4 + z], [x0 + w, 2.6, 10.6 + z]), B('dong', [x0 + .01, 2.6, 6.0 + z], [x0 + w - .01, 3.4, 10.0 + z]));
    }
    return out;
  },
});

Object.assign(MIENG, {
  banh_mi() {
    const out = [], bx = (m, a, b, c, d, e, f, fm) => out.push(B(m, [a, b, c], [d, e, f], fm ? { fm } : {}));
    bx('vo', 4.4, 0, 6.1, 10.8, 1.2, 9.9, { up: 'ruot', west: 'ruot' });
    bx('vo', 10.8, .15, 6.4, 11.7, 1.75, 9.6);
    bx('vo', 11.7, .4, 6.9, 12.3, 1.5, 9.1);
    bx('vo', 4.4, 1.2, 6.1, 10.8, 2.5, 7.3, { south: 'ruot', west: 'ruot' });
    bx('vo', 4.4, 2.5, 6.3, 10.6, 3.05, 7.15, { west: 'ruot' });
    bx('vo', 4.4, 1.2, 9.1, 10.8, 1.7, 9.9, { north: 'ruot', west: 'ruot' });
    bx('pate', 4.4, 1.2, 7.3, 10.7, 1.55, 9.1);
    [4.3, 6.5, 8.7].forEach(x => { bx('jambon', x, 1.55, 7.35, x + 1.2, 2.65, 7.85); bx('dualeo', x + .5, 1.55, 8.5, x + 2.0, 2.25, 8.95); bx('dochua', x + .1, 1.55, 7.85, x + 1.7, 2.05, 8.45); bx('rauxanh', x + 1.1, 2.0, 7.5, x + 1.9, 2.7, 8.2); });
    bx('otdai', 5.2, 2.05, 8.1, 6.4, 2.45, 8.6);
    return out;
  },
  gio_cha() { return [...G(1, disc('giothu', 7.2, 7.6, 3.1, 0, .9)), ...G(0, disc('giothu', 9.0, 8.6, 3.1, .9, 1.8))]; },
  thit_dong() {
    return [...G(1, [B('dong', [3.8, 0, 5.4], [8.2, 2.6, 10.2]), B('dong', [4.4, 2.6, 6.0], [7.8, 3.5, 9.6])]), ...G(0, [B('dong', [8.8, 0, 6.2], [12.6, 2.4, 10.6], { r: ry(-22.5, 10.7, 8.4) }), B('dong', [9.2, 2.4, 6.8], [12.0, 3.1, 10.0], { r: ry(-22.5, 10.7, 8.4) })])];
  },
  banh_day() {
    return [...disc('day', 8, 8, 2.5, 0, 1.3), ...disc('chaque', 8, 8, 2.8, 1.3, 3.3), ...disc('day', 8, 8, 2.5, 3.3, 4.5), ...disc('day', 8, 8, 1.7, 4.5, 5.1)];
  },
  banh_tet() {
    const slice = (cx, z0, z1, g) => [[1.35, 3.0, 0], [3.0, 1.35, .012], [2.35, 2.35, .024]].map(([hx, hy, dz]) => B('labt', [cx - hx, 3.0 - hy, z0 + dz], [cx + hx, 3.0 + hy, z1 - dz], { fm: { south: 'mattet', north: 'mattet' }, ax: [3.0, cx, 3.0, 'z'], g }));
    return [...slice(8, 6.0, 7.8, 1), ...slice(8.6, 8.4, 10.2, 0)];
  },
});

// ---------- dot 3: banh chung, bun dau, khoai nuong, mam ngu qua, nuoc mam ----------
const ball = (m, x, y, z, r) => {
  const a = r * .68, o = { c: [x, z, r] };
  return [B(m, [x - r, y + r - a, z - a], [x + r, y + r + a, z + a], o), B(m, [x - a, y, z - a + .012], [x + a, y + 2 * r, z + a - .012], o), B(m, [x - a + .012, y + r - a + .012, z - r], [x + a - .012, y + r + a - .012, z + r], o)];
};
const qua = (hi, mid, lo, spec) => c => c.face == 'up' ? (c.i == 1 && c.j == 1 && c.w > 3 ? C(spec) : grain(c, hi)) : c.h > 2 && c.j == c.h - 1 ? C(lo) : c.h > 3 && c.j == 0 ? grain(c, hi) : grain(c, mid);
const side = c => c.face == 'east' || c.face == 'west';
const ruotBC = (c, u, v, la) => {
  if (v < .5 || v > 4.1 || u > la) return C('2c5c1e');
  if (v < 1.0 || v > 3.6 || u > la - .5) return grain(c, 'a8c06c b4cc78 c0d484');
  if (u < la * .68 && v > 1.4 && v < 3.15) {
    if (u < la * .45 && v > 1.9 && v < 2.75) return grain(c, mod(F(u * 2 + v), 3) == 0 ? 'f4d8c8 fae8dc fff4ea' : 'b4645a c47466 d48878');
    return grain(c, 'dcac24 ecc030 f8d248');
  }
  return grain(c, 'dce4bc e8eecc f6f8e2');
};
const plate2 = (m, rim, cx, cz, r, y0, h) => [...disc(m, cx, cz, r - .3, y0, y0 + .45), ...ring(rim, cx, cz, r, y0, y0 + h, .7)];
const mid2 = (c, a) => (c.e.f[a] + c.e.t[a]) / 2;
Object.assign(M, {
  bcquay: c => ruotBC(c, Math.abs(side(c) ? c.lz - mid2(c, 2) : c.lx - mid2(c, 0)), c.ly - .45, 3.4),
  thanhlong: qua('ec3c84 f4509a fc68ac', 'd4246c dc2c74 e43880', '8c1044', 'ffc0dc'),
  vaytl: c => C(c.face == 'up' ? 'a8dc50' : c.j == 0 ? '8cc83c' : '589428'),
  bcvo: c => {
    if (c.j == 0) return C('5c9c3a');
    if (c.j == c.h - 1) return C('1a4014');
    return mod(F((side(c) ? c.lz : c.lx) * 2), 5) == 0 ? C('4c8c30') : grain(c, '2a601e 326e24 3a7a28');
  },
  bcmat: c => mod(F((c.lx + c.lz) * 1.5), 5) == 0 ? C('62a23e') : grain(c, '306a22 3a7828 44862e'),
  bcruot: c => { const o = c.e.o || [0, 0]; return ruotBC(c, Math.abs((side(c) ? c.lz - o[1] : c.lx - o[0]) - 8), c.ly - .45, 4.35); },
  bcmieng: c => ruotBC(c, Math.abs((side(c) ? c.lz : c.lx) - 8), c.ly, side(c) ? 3.9 : 4.6),
  bcran: c => {
    const [cx, cz] = c.e.c, d = Math.max(Math.abs(c.lx - cx), Math.abs(c.lz - cz));
    if (c.face == 'up') {
      if (d > 3.1) return grain(c, 'a4580a b46a10 c47a18');
      if (N(c, 2, 61) > .87) return C('ffe494');
      if (d < .9) return grain(c, '8c4420 a05428 b86c36');
      if (d < 1.8) return grain(c, 'e4ac10 f4c01c ffd030');
      return grain(c, 'd08c22 e0a22e f0b844');
    }
    return c.j == 0 ? grain(c, 'e09c2c ecae3c f8c454') : c.j == c.h - 1 ? C('884408') : grain(c, 'b46812 c4781a d48c26');
  },
  kieu: c => c.face == 'up' ? grain(c, 'f0ecd8 faf8ec ffffff') : C(c.j == c.h - 1 ? 'b4b094' : 'dcd8c0'),
  bunla: c => {
    if (c.face == 'up') return mod(F(c.lz * 2.4 + Math.sin(c.lx * 2) * .8), 3) == 0 ? C('dcd8ca') : grain(c, 'f0ede2 faf8f0 ffffff');
    return c.j == c.h - 1 ? C('c4c0b0') : mod(c.i + c.j, 3) == 0 ? C('dedacc') : C('f2efe4');
  },
  dauran: c => {
    if (c.face == 'up') return E(c) ? C('b86c0c') : N(c, 2, 31) > .8 ? C('ffd868') : grain(c, 'e49c1c f0ac28 fabc3c');
    return c.j == 0 ? C('f4b434') : c.j == c.h - 1 ? C('90500a') : grain(c, 'bc7010 cc8018 dc9422');
  },
  dautrong: c => E(c) ? C('d89018') : grain(c, 'ece4c4 f8f2da fffbec'),
  chacom: c => c.face == 'up' ? (N(c, 2, 41) > .68 ? C('a4b434') : grain(c, 'b87c14 cc9420 dca82c')) : c.j == c.h - 1 ? C('7c500c') : N(c, 2, 41) > .7 ? C('8c9828') : C('ac7414'),
  thitluoc: c => {
    if (c.face != 'up') return C(c.j == 0 ? 'f4e4d4' : 'b88874');
    const t = (c.lz - c.e.f[2]) / (c.e.t[2] - c.e.f[2]);
    if (c.i == 0) return C('a87860');
    return t < .16 ? C('b8783c') : t < .42 ? grain(c, 'f4e8da faf2e8 fffaf2') : mod(F((c.lz + c.lx * .5) * 2), 4) == 0 ? C('f0d8c8') : grain(c, 'c89080 d6a090 e0b0a0');
  },
  mamtom: c => c.face == 'up' ? (N(c, 2, 77) > .72 ? C('dcbccc') : grain(c, '8a5670 9a6680 ac7890')) : C('7a4a64'),
  khoaivo: c => {
    if (c.e.yh == null) return c.j == 0 ? C('b04854') : c.j == c.h - 1 ? C('641422') : grain(c, '8c2434 9c3040 a83a4a');
    const t = (c.y - c.e.yb) / c.e.yh;
    if (N(c, 2, 88) > .91) return C('64141e');
    if (c.face == 'up' || t > .72) return grain(c, 'b44452 bc4c58 c45660');
    return t > .34 ? grain(c, '9c3242 a43848 ac3e4e') : grain(c, '782030 802434 88283a');
  },
  khoaingang: c => {
    const e = Math.min(c.i, c.j, c.w - 1 - c.i, c.h - 1 - c.j);
    return e == 0 ? C('8c2434') : e == 1 ? C('dc9420') : grain(c, 'fcc830 ffd850 ffea80');
  },
  khoairuot: c => {
    if (c.j == 0 || c.j == c.h - 1) return C(N(c, 2, 5) > .5 ? 'b8680c' : 'd0841a');
    const mid = (c.e.f[2] + c.e.t[2]) / 2;
    if (N(c, 1.6, 9) > .84) return C('fff09c');
    return Math.abs(c.lz - mid) < .45 ? grain(c, 'fcd448 ffdc58 ffe474') : grain(c, 'eca41c f8b828 fcc838');
  },
  sondo: c => c.face == 'up' ? grain(c, 'a8140e b41c12 c02618') : C(c.j == c.h - 1 ? '640804' : c.i == 1 ? 'd8402c' : '940e08'),
  sonvang: c => c.face == 'up' ? grain(c, 'd09c24 e4b434 f4cc50') : C(c.j == 0 ? 'f8d868' : c.j == c.h - 1 ? '8c600c' : 'c89420'),
  sonvien: c => c.face == 'up' ? C(mod(F((c.x + c.z) * 1.5), 3) == 0 ? 'fce07c' : 'dca828') : C(c.j == 0 ? 'f4c848' : c.j == c.h - 1 ? '6c0a06' : mod(F((c.x + c.z) * 2), 6) == 0 ? 'e8b830' : 'a4120c'),
  chuoi: c => c.face == 'up' ? (c.i == 0 ? C('b8dc50') : grain(c, '78ac24 86bc2c 98c838')) : C(c.j == c.h - 1 ? '3c6010' : c.j == 0 ? '84b42c' : '5c8c1c'),
  chuoinum: c => C(c.face == 'up' ? '6c5418' : '3c2c0c'),
  buoi: qua('e8d830 f0e040 f8ea54', 'd4c018 dcc820 e4d02c', 'a08c0c', 'fffcc0'),
  cam: qua('fc9414 ffa420 ffb436', 'ec7a08 f48410 fa9018', 'b45004', 'ffe0a0'),
  hong: qua('ec4814 f8581c ff6c2c', 'd0300c dc3a10 e84616', '901c04', 'ffc0a0'),
  xoai: qua('fccc18 ffd828 ffe444', 'eab008 f4bc10 fac818', 'b47c04', 'fff4b0'),
  quat: c => C(c.face == 'up' ? 'ffb428' : c.j == c.h - 1 ? 'b86004' : 'f08c0c'),
  na: c => { const k = mod(F((c.x + c.y) * 1.5) + F((c.z - c.y) * 1.5), 2); return c.face == 'up' ? C(k ? 'a4c45c' : '80a440') : C(k ? '7c9c3c' : '5c7c2c'); },
  cuong: c => C(c.face == 'up' ? 'a08040' : '64481c'),
  chai: c => {
    if (c.face == 'up') return E(c) ? C('e49c48') : grain(c, '9c4a0c ac5610 bc6416');
    if (c.i == 1) return C('f4b45c');
    if (c.i == 0 || c.i == c.w - 1) return C('582204');
    return grain(c, '8c3a06 983f08 a4480c');
  },
  chaico: c => C(c.face == 'up' ? 'c88840' : c.i == 1 ? 'f4b45c' : c.i == 0 || c.i == c.w - 1 ? '6c2c04' : 'a85010'),
  napdo: c => C(c.face == 'up' ? (E(c) ? 'f4584c' : 'd8281c') : c.j == 0 ? 'f04838' : mod(c.i, 2) ? 'b41408' : 'cc2012'),
  nhanmam: c => {
    if (c.face == 'up') return C(E(c) ? 'c42014' : 'f4e8c4');
    const art = ['RRRRRRRRRRRRRR', 'R............R', 'R....BBBB....R', 'R..BBBBBBB.B.R', 'R.BWBBBBBBBB.R', 'R..BBBBBBB.B.R', 'R....BBBB....R', 'R............R', 'R.rr.rrr.rr..R', 'RRRRRRRRRRRRRR'];
    const ch = (art[Math.min(9, F(c.j * 10 / c.h))] || '')[Math.min(13, F(c.i * 14 / c.w))];
    return C({ R: 'c42014', B: '1c5ca8', W: 'ffffff', r: 'b84a34' }[ch] || 'f8ecc8');
  },
});

Object.assign(D, {
  banh_chung(o) {
    const out = [...plate2('dianet', 'dianet', 8, 8, 7.9, 0, .9)];
    [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([sx, sz], g) => {
      const slid = g == 0 && !o.k, dx = slid ? -1.3 : 0, dz = slid ? 1.2 : 0;
      const x0 = 8 + dx + (sx < 0 ? -4.4 : .06), x1 = 8 + dx + (sx < 0 ? -.06 : 4.4);
      const z0 = 8 + dz + (sz < 0 ? -4.4 : .06), z1 = 8 + dz + (sz < 0 ? -.06 : 4.4);
      const fm = slid ? { up: 'bcmat', south: 'bcquay', west: 'bcquay' } : { up: 'bcmat', [sx < 0 ? 'east' : 'west']: 'bcruot', [sz < 0 ? 'south' : 'north']: 'bcruot' };
      const seg = [B('bcvo', [x0, .45, z0], [x1, 5.05, z1], { fm, o: [dx, dz] })];
      const lx = 8 + dx + sx * 2.1, lz = 8 + dz + sz * 2.1;
      seg.push(B('lat', [x0, 5.05, lz - .3], [x1, 5.3, lz + .3]), B('lat', [lx - .3, 5.05, z0], [lx + .3, 5.29, z1]), B('lat', [lx - .55, 5.06, lz - .55], [lx + .55, 5.55, lz + .55]));
      const ox = (sx < 0) != slid ? x0 - .16 : x1, oz = (sz < 0) != slid ? z0 - .16 : z1;
      seg.push(B('lat', [ox, .46, lz - .3], [ox + .16, 5.27, lz + .3]), B('lat', [lx - .3, .46, oz], [lx + .3, 5.27, oz + .16]));
      if (slid) seg.forEach(e => e.r = ry(-22.5, (x0 + x1) / 2, (z0 + z1) / 2));
      out.push(...G(g, seg));
    });
    return out;
  },
  banh_chung_ran() {
    const out = [...plate2('trangsu', 'viencobalt', 8, 8, 7.8, 0, .9)];
    const lat = (cx, cz, y, a, g0) => {
      const r = ry(a, cx, cz);
      [1, -1].forEach((s, n) => {
        const x0 = s > 0 ? cx : cx - 3.65;
        const seg = [B('bcran', [x0, y, cz - 3.65], [x0 + 3.65, y + 1.8, cz + 3.65], { r, c: [cx, cz] })];
        seg.push(B('hanhxanh', [x0 + .7, y + 1.8, cz - 1.6 + n], [x0 + 1.5, y + 2.05, cz - 1.0 + n], { r }), B('hanhxanh', [x0 + 1.8, y + 1.8, cz + 1.2 - n], [x0 + 2.4, y + 2.04, cz + 1.9 - n], { r }));
        out.push(...G(g0 + n, seg));
      });
    };
    lat(7.0, 7.0, .45, -22.5, 2);
    lat(7.8, 7.8, 2.25, 22.5, 0);
    [[12.8, 10.6, .45], [11.6, 12.2, .45], [13.2, 8.8, .45], [12.2, 11.4, 1.5]].forEach(([x, z, y], i) => out.push(box('kieu', x, y, z, 1.4, 1.1, 1.4, ANG[i])));
    [[10.6, 13.0, 22.5], [13.4, 11.9, -22.5], [12.6, 9.8, 45]].forEach(([x, z, a], i) => out.push(box('carot', x, .45 + i * .05, z, 1.9, .45, .8, a)));
    return out;
  },
  bun_dau() {
    const rnd = rng('bundau'), out = [...tray(8, 8, 7.9), ...disc('lachuoi', 8, 8, 7.0, .6, .8)];
    [[4.9, 4.4, 22.5, .8], [8.0, 3.0, 0, .8], [3.5, 7.2, 67.5 - 90, .8], [5.9, 4.2, -22.5, 1.9]].forEach(([x, z, a, y]) => out.push(...G(3, [box('bunla', x, y, z, 3.0, 1.1, 2.1, a)])));
    [[10.4, 4.2, 0, .8], [12.5, 6.1, 22.5, .8], [10.3, 6.5, -22.5, .81], [11.4, 5.0, 45, 2.7]].forEach(([x, z, a, y], i) => out.push(...G(0, [box('dauran', x, y, z, 2.1, 1.9, 2.1, a, i == 3 ? { fm: { up: 'dautrong' } } : {})])));
    [[12.5, 9.2, 22.5, .8], [11.0, 11.0, -22.5, .8], [11.9, 10.0, 0, 1.75]].forEach(([x, z, a, y]) => out.push(...G(1, [box('chacom', x, y, z, 2.8, .95, 1.8, a), box('chacom', x, y + .012, z, 1.8, .93, 2.8, a)])));
    for (let i = 0; i < 4; i++) out.push(...G(2, [box('thitluoc', 2.9 + i * .95, .8 + i * .2, 9.6 + i * .25, 1.7, .6, 3.4, -22.5)]));
    out.push(...leaves(rnd, ['la', 'tiato', 'xalach', 'la'], 7.6, 7.9, .8, 20, 1.7));
    out.push(...sauce('su', 'mamtom', 8.1, 11.9, 2.5, .8));
    out.push(box('otdai', 7.5, 2.1, 11.6, 1.1, .3, .45, 22.5), box('otdai', 8.7, 2.1, 12.4, 1.0, .3, .45, -45), box('otdai', 8.6, 2.1, 11.1, .45, .3, .45, 0));
    out.push(...disc('chanh', 5.4, 12.6, 1.15, .8, 1.5), ...disc('dualeo', 13.0, 7.9, 1.0, 1.75, 2.2));
    return out;
  },
  khoai_nuong() {
    const out = [...tray(8, 8, 7.9), box('giay', 8, .6, 8, 10.6, .15, 10.6, 22.5)];
    const cu = (cx, cz, y, len, th, cao, fm, cong) => {
      const h = len / 2, out = [];
      [[-h, -h + .7, .38], [-h + .7, -h + 2.0, .74], [-h + 2.0, h - 2.0, 1], [h - 2.0, h - .7, .72], [h - .7, h, .36]].forEach(([a0, a1, k], i) => {
        const z = cz + cong * Math.pow((a0 + a1) / len, 2), w = th * k, d = (i % 2) * .012;
        if (fm) out.push(B('khoaivo', [cx + a0, y, z - w / 2], [cx + a1, y + cao - d, z + w / 2], { fm }));
        else {
          const hg = cao * (.4 + .6 * k), base = y + (cao - hg) * .4;
          out.push(B('khoaivo', [cx + a0, base, z - w / 2], [cx + a1, base + hg - d, z + w / 2], { yb: y, yh: cao }));
        }
      });
      if (!fm) out.push(B('khoaivo', [cx - h * .48, y + cao - .05, cz - th * .28], [cx + h * .36, y + cao + .4, cz + th * .28], { yb: y, yh: cao }));
      return out;
    };
    const xoay = (list, a, cx, cz) => list.map(e => Object.assign(e, { r: ry(a, cx, cz) }));
    out.push(...G(3, xoay(cu(6.4, 4.8, .75, 8.6, 3.2, 2.9, null, .5), 22.5, 6.4, 4.8)));
    const be = [[-2.4, -.4, 1, 'khoaingang'], [-.4, 1.0, .82], [1.0, 2.0, .58], [2.0, 2.6, .32]].map(([a0, a1, k, m], i) => {
      const w = 3.3 * k, hg = 3.0 * (.4 + .6 * k), base = .75 + (3.0 - hg) * .4;
      return B('khoaivo', [11.4 + a0, base, 7.0 - w / 2], [11.4 + a1, base + hg - (i % 2) * .012, 7.0 + w / 2], { yb: .75, yh: 3.0, fm: m ? { west: m } : {} });
    });
    out.push(...G(2, xoay(be, 45, 11.4, 7.0)));
    out.push(...G(0, cu(7.3, 9.9, .75, 8.6, 2.8, 1.7, { up: 'khoairuot' }, .45)));
    out.push(...G(1, cu(8.6, 12.7, .75, 7.6, 2.5, 1.6, { up: 'khoairuot' }, -.4)));
    return out;
  },
  mam_ngu_qua() {
    const out = [...disc('sonvang', 8, 8, 3.6, 0, .6), ...disc('sondo', 8, 8, 2.6, .6, 1.7), ...disc('sondo', 8, 8, 7.0, 1.7, 2.3), ...ring('sonvien', 8, 8, 7.4, 1.7, 3.1, .6)];
    const Y = 2.3;
    const chuoi = (a, dir, n) => {
      const r = ry(a, 8, 8), q = (m, x0, y0, z0, x1, y1, z1) => dir == 0 ? B(m, [8 + x0, y0, 8 + z0], [8 + x1, y1, 8 + z1], { r }) : B(m, [dir > 0 ? 8 + z0 : 8 - z1, y0, 8 + x0], [dir > 0 ? 8 + z1 : 8 - z0, y1, 8 + x1], { r });
      const d = (n % 2) * .06;
      return [q('chuoi', -.7, Y + d, 2.6, .7, Y + 1.3 + d, 5.8), q('chuoi', -.6, Y + .6 + d, 5.4, .6, Y + 2.0 + d, 6.8), q('chuoi', -.45, Y + 1.5 + d, 6.3, .45, Y + 2.6 + d, 7.0), q('chuoinum', -.2, Y + 2.6 + d, 6.5, .2, Y + 2.95 + d, 6.85)];
    };
    [-45, -22.5, 0, 22.5, 45].forEach((a, i) => out.push(...chuoi(a, 0, i)));
    [[22.5, -1], [0, -1], [-22.5, 1], [0, 1]].forEach(([a, dir], i) => out.push(...chuoi(a, dir, i + 1)));
    [[1.8, 0, .7], [2.55, .7, 1.6], [2.9, 1.6, 3.9], [2.55, 3.9, 4.8], [1.8, 4.8, 5.5]].forEach(([r, a, b]) => out.push(...disc('buoi', 8, 6.8, r, Y + .6 + a, Y + .6 + b)));
    out.push(box('cuong', 8, Y + 6.1, 6.8, .8, .9, .8), box('la', 9.3, Y + 6.15, 6.5, 2.2, .3, 1.2, 22.5), box('la', 6.9, Y + 6.16, 7.5, 1.9, .3, 1.1, -45));
    out.push(...ball('cam', 4.7, Y, 9.0, 1.65), ...ball('cam', 11.3, Y, 9.1, 1.65), ...ball('na', 4.5, Y, 5.0, 1.8), ...ball('thanhlong', 11.6, Y + .3, 5.0, 1.75));
    out.push(box('vaytl', 11.6, Y + 3.8, 5.0, 1.0, .9, .4, 22.5), box('vaytl', 10.6, Y + 3.1, 5.9, .9, 1.0, .35, -45), box('vaytl', 12.6, Y + 3.0, 5.6, .9, 1.0, .35, 45), box('vaytl', 11.4, Y + 2.0, 6.75, 1.1, .9, .35, 0), box('vaytl', 13.35, Y + 1.8, 4.9, .35, 1.0, 1.0, 22.5));
    [[8.0, 10.6, 1.4], [6.4, 3.4, 1.3]].forEach(([x, z, r]) => out.push(...ball('hong', x, Y + .5, z, r), box('la', x, Y + .5 + 2 * r, z, 1.3, .22, 1.3, 22.5), box('cuong', x, Y + .72 + 2 * r, z, .4, .45, .4)));
    [[6.2, 11.2], [9.9, 11.3], [9.8, 3.3], [8.2, 2.6], [12.6, 7.2], [3.4, 7.2]].forEach(([x, z], i) => out.push(box('quat', x, Y + (i % 2) * .05, z, 1.2, 1.2, 1.2, ANG[i % 5])));
    return out;
  },
  nuoc_mam() {
    return [B('chai', [5.0, 0, 5.0], [11.0, .7, 11.0]), B('chai', [4.6, .7, 4.6], [11.4, 8.2, 11.4]), B('chai', [5.1, 8.2, 5.1], [10.9, 9.2, 10.9]), B('chai', [5.9, 9.2, 5.9], [10.1, 10.1, 10.1]),
      B('chaico', [6.7, 10.1, 6.7], [9.3, 12.2, 9.3]), B('napdo', [6.4, 12.2, 6.4], [9.6, 14.4, 9.6]), B('napdo', [6.2, 12.2, 6.2], [9.8, 12.7, 9.8]),
      B('nhanmam', [4.45, 1.9, 4.45], [11.55, 6.9, 11.55])];
  },
});
Object.assign(MIENG, {
  banh_chung() {
    const out = [];
    for (let i = 0; i < 3; i++) {
      const x0 = 4.4 + i * 2.4, x1 = x0 + 2.4;
      const seg = [B('bcvo', [x0, 0, 5.3], [x1, 4.6, 10.7], { fm: { up: 'bcmat', south: 'bcmieng', west: 'bcmieng', east: i == 2 ? 'bcvo' : 'bcmieng' } }), B('lat', [x0, 4.6, 7.7], [x1, 4.85, 8.3])];
      if (i == 2) seg.push(B('lat', [9.7, 4.6, 5.3], [10.3, 4.84, 10.7]), B('lat', [9.45, 4.61, 7.45], [10.55, 5.15, 8.55]), B('lat', [9.7, 0, 5.14], [10.3, 4.82, 5.3]));
      out.push(...G(i, seg));
    }
    return out;
  },
  bun_dau() {
    const out = [box('lachuoi', 8, 0, 8, 11, .25, 8, 22.5)];
    [[5.9, .25, 7.4, -22.5, 2], [10.2, .26, 8.4, 22.5, 1]].forEach(([x, y, z, a, g]) => out.push(...G(g, [box('dauran', x, y, z, 3.5, 2.9, 3.5, a)])));
    const q = (x0, y0, z0, x1, y1, z1, fm) => B('dauran', [x0, y0, z0], [x1, y1, z1], { r: ry(22.5, 7.8, 8.0), fm });
    out.push(...G(0, [q(6.05, 3.15, 6.25, 9.55, 4.65, 9.75, { up: 'dautrong' }), q(7.5, 4.65, 6.25, 9.55, 6.05, 9.75, { west: 'dautrong' }), q(6.05, 4.65, 6.25, 7.5, 6.04, 7.9, { south: 'dautrong' })]));
    out.push(box('tiato', 11.6, .25, 5.6, 2.4, .35, 1.5, -22.5), box('la', 4.6, .26, 10.6, 2.6, .35, 1.6, 45));
    return out;
  },
});
M.bcthot = c => { const o = c.e.o || [0, 0]; return ruotBC(c, Math.abs((side(c) ? c.lz - o[1] : c.lx - o[0]) - 8) * 1.17, c.ly * 1.35, 4.35); };
D.thot_chung = o => {
  const k = o.k || 0, gx = [0, .35, .35, .5, .85][k], gz = [0, 0, .35, .5, .85][k], out = [], H = 3.4, R = 3.75;
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const dx = sx * gx, dz = sz * gz, x0 = 8 + dx + (sx < 0 ? -R : 0), x1 = x0 + R, z0 = 8 + dz + (sz < 0 ? -R : 0), z1 = z0 + R, o2 = [dx, dz];
    const lx = 8 + dx + sx * 1.8, lz = 8 + dz + sz * 1.8;
    out.push(B('bcvo', [x0, 0, z0], [x1, H, z1], { o: o2, fm: { up: 'bcmat', [sx < 0 ? 'east' : 'west']: 'bcthot', [sz < 0 ? 'south' : 'north']: 'bcthot' } }));
    out.push(B('lat', [x0, H, lz - .28], [x1, H + .22, lz + .28]), B('lat', [lx - .28, H, z0], [lx + .28, H + .21, z1]));
    const ox = sx < 0 ? x0 - .14 : x1, oz = sz < 0 ? z0 - .14 : z1;
    out.push(B('lat', [ox, .02, lz - .28], [ox + .14, H + .2, lz + .28]), B('lat', [lx - .28, .02, oz], [lx + .28, H + .2, oz + .14]));
  }
  return out;
};
return { names: Object.keys(D), mieng: Object.keys(MIENG), dish };
})();
