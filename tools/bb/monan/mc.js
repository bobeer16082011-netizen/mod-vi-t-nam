// Chay trong Blockbench: ve texture pixel-art 64x64 (4 px / don vi, 18 mau phang) va dung model 8 mon dot 1
window.DOT1 = (() => {
const CR = ['#FCE4A6', '#E5A93C', '#9E5B17'], WH = ['#FFFFFF', '#EAE6DF', '#B8B0A4'], ME = ['#F2A68D', '#C95B42', '#7A291D'],
  LF = ['#8CD656', '#4A9E28', '#225914'], BR = ['#D9822B', '#7D3C12', '#381708'], CE = ['#F0F4F8', '#9FB3C8', '#334E68'];
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => { const p = hex(a), q = hex(b); return '#' + p.map((v, i) => Math.round(v + (q[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
const rgba = (h, a) => `rgba(${hex(h).join(',')},${a})`;
const rng = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; }; };

function kit(g, W, H, r, face) {
  const k = {
    W, H, r, face,
    px(x, y, c, w = 1, h = 1) { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); },
    fill(c) { k.px(0, 0, c, W, H); },
    clear() { g.clearRect(0, 0, W, H); },
    bits(c, p, w = 2, h = 2) { for (let y = 0; y < H; y += h) for (let x = 0; x < W; x += w) if (r() < p) k.px(x, y, c, w, h); },
    disc(cx, cy, rx, ry, c) { for (let y = Math.floor(cy - ry); y <= cy + ry; y++) for (let x = Math.floor(cx - rx); x <= cx + rx; x++) if (((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1) k.px(x, y, c); },
    line(x0, y0, x1, y1, c, t = 1) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) k.px(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, c, t, t); },
    edge(hi, lo, t = 2) { const q = Math.min(t, Math.max(1, H >> 2)); if (hi) k.px(0, 0, hi, W, q); if (lo) { k.px(0, H - q, lo, W, q); k.px(W - 1, 0, lo, 1, H); } },
    rings(n, t, ds, cols) {
      const inside = (x, y) => { if (x < 0 || y < 0 || x > W || y > H) return false; const a = Math.min(x, W - x), b = Math.min(y, H - y); return n == 1 ? a >= t || b >= t : a >= 2 * t || b >= 2 * t || (a >= t && b >= t); };
      const at = (x, y) => { if (!inside(x, y)) return 0; let i = 0; for (; i < ds.length; i++) { const d = ds[i]; if ([[d, 0], [-d, 0], [0, d], [0, -d], [d, d], [-d, -d], [d, -d], [-d, d]].some(([p, q]) => !inside(x + p, y + q))) return i; } return i; };
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const c = cols[at(x + .5, y + .5)]; if (c) k.px(x, y, c); }
    },
    sprite(x, y, rows, pal) { rows.forEach((row, j) => [...row].forEach((ch, i) => { if (pal[ch]) k.px(x + i, y + j, pal[ch]); })); },
  };
  return k;
}
const [C0, C1, C2] = CR, [W0, W1, W2] = WH, [M0, M1, M2] = ME, [L0, L1, L2] = LF, [B0, B1, B2] = BR, [P0, P1, P2] = CE;
function leafBands(k, vertical) { for (let i = 2; i < (vertical ? k.W : k.H); i += 6) { if (vertical) { k.px(i, 0, L0, 1, k.H); k.px(i + 2, 0, L2, 1, k.H); } else { k.px(0, i, L0, k.W, 1); k.px(0, i + 2, L2, k.W, 1); } } }
function strings(k, vertical) { for (const f of [.2, .72]) { const p = Math.round((vertical ? k.W : k.H) * f); if (vertical) { k.px(p, 0, C2, 4, k.H); k.px(p, 0, C0, 3, k.H); } else { k.px(0, p, C2, k.W, 4); k.px(0, p, C0, k.W, 3); } } }
function wrap(k, veinVertical, stringVertical) { k.fill(L1); leafBands(k, veinVertical); k.edge(L0, L2); strings(k, stringVertical); }
function pinkFill(k) { k.fill(M0); k.bits(W1, .09); k.bits(M1, .04, 1, 1); }
const SHRIMP = [' aaaa ', 'abaaba', 'aa  aa', 'ab    ', 'aab  c', ' abaa '];

const M = {
  leaf(k) { const { W, H } = k; k.fill(L1); const v = H > W, S = v ? W : H, L = v ? H : W, set = (a, b, c) => v ? k.px(b, a, c, 2, 2) : k.px(a, b, c, 2, 2);
    for (let a = -S; a < L; a += 10) for (let i = 0; i < S / 2; i += 2) for (const s of [-1, 1]) { set(a + i, S / 2 + s * i, L0); set(a + i + 4, S / 2 + s * i, L2); }
    for (let a = 0; a < L; a += 2) set(a, S / 2 - 1, L0); k.edge(L0, L2); },
  wrapx(k) { wrap(k, false, true); },
  wrapz(k) { if (k.face == 'up') wrap(k, true, false); else wrap(k, false, true); },
  leafwrap(k) { k.fill(L1); leafBands(k, k.H > k.W); k.edge(L0, L2); },
  lat(k) { k.fill(C0); k.bits(C1, .25, 2, 1); k.edge(null, C2, 1); },
  rice(k) { k.fill(W0); k.bits(W1, .1); if (k.face == 'up') k.edge(null, W1, 1); else { k.px(0, k.H - 2, W1, k.W, 2); k.px(0, k.H - 1, W2, k.W, 1); } },
  pink(k) { pinkFill(k); k.edge(W1, M1, 1); },
  giocut(k) { const { W, H } = k, x = W / 2, y = H / 2; k.fill(L2); k.disc(x, y, W * .46, H * .46, L1); k.disc(x, y, W * .4, H * .4, L0); k.disc(x, y, W * .34, H * .34, M1); k.disc(x, y, W * .34 - 1, H * .34 - 1, M0);
    for (let i = 0; i < 6; i++) k.px(x + (k.r() - .5) * W * .4, y + (k.r() - .5) * H * .4, W1, 2, 2); },
  gioslice(k) { pinkFill(k); k.rings(1, 3, [1, 3], [null, M1, W1]); },
  chaque(k) { if (k.face == 'up') { k.fill(C2); k.bits(B1, .22); k.bits(C1, .2); k.edge(C1, B1, 1); } else { k.fill(M0); k.bits(M1, .15, 1, 1); k.px(0, 0, C2, k.W, 2); k.px(0, k.H - 1, B0, k.W, 1); } },
  paper(k) { const { W, H, r } = k; k.fill(W1); for (let x = 1; x < W; x += 7) k.px(x + (r() * 2 | 0), H * .55 + r() * H * .3, r() < .5 ? L0 : L1, 4, 3);
    for (let x = 3; x < W - 5; x += 11) k.sprite(x, Math.max(1, H / 2 - 3), SHRIMP, { a: M0, b: M1, c: M2 });
    k.bits(W0, .1, 2, 1); k.px(1, 1, W0, W - 2, 1); k.edge(W0, W2, 1); },
  rollend(k) { const { W, H } = k, x = W / 2, y = H / 2; k.fill(W1); k.disc(x, y, W * .4, H * .4, L1); k.bits(W1, 0); k.disc(x - W * .13, y - H * .1, W * .16, H * .15, M0); k.disc(x + W * .14, y + H * .12, W * .13, H * .1, B0);
    for (const [a, b] of [[.62, .3], [.3, .66], [.5, .52]]) k.px(a * W, b * H, L0, 2, 2); },
  nem(k) { const { H } = k; k.fill(C1); k.bits(C0, .12); k.bits(C2, .13); k.px(0, 0, C0, k.W, Math.min(2, H)); if (H > 5) { k.px(0, H - 2, C2, k.W, 2); k.px(0, H - 1, B0, k.W, 1); } },
  nemend(k) { const { W, H, r } = k, x = W / 2, y = H / 2; k.fill(C2); k.disc(x, y, W * .43, H * .43, C1); k.disc(x, y, W * .31, H * .31, M0);
    for (let i = 0; i < 9; i++) k.px(x - W * .27 + r() * W * .48, y - H * .27 + r() * H * .48, [M1, B2, L1, W1, B0][i % 5], 2, 2); },
  lettuce(k) { const { W, H } = k; k.clear(); for (const [a, b, s] of [[.27, .3, .28], [.72, .28, .28], [.5, .55, .34], [.26, .74, .26], [.74, .72, .28], [.5, .2, .2]]) { const d = s * Math.min(W, H); k.disc(a * W, b * H, d, d, L2); k.disc(a * W, b * H, d - 1.5, d - 1.5, L0); k.line(a * W - d / 2, b * H, a * W + d / 2, b * H, L1); k.line(a * W, b * H - d / 2, a * W, b * H + d / 2, L1); } },
  chive(k) { k.fill(L1); k.px(0, 0, L0, k.W, 1); },
  cucumber(k) { const { W, H } = k; k.fill(L2); k.px(1, 1, L0, W - 2, H - 2); if (H > 4) for (let x = 3; x < W - 3; x += 3) k.px(x, H / 2 - 1, W1, 1, 2); },
  carrot(k) { k.fill(B0); k.bits(C1, .2, 2, 1); k.edge(C1, B1, 1); },
  daikon(k) { k.fill(W0); k.bits(W1, .25, 3, 1); k.edge(null, W2, 1); },
  tomato(k) { const { W, H } = k; k.fill(M1); if (k.face == 'up') { k.px(1, 1, M0, W - 2, H - 2); k.px(W / 2 - 1, 1, M1, 1, H - 2); k.px(1, H / 2 - 1, M1, W - 2, 1); for (const [a, b] of [[.28, .28], [.68, .28], [.28, .68], [.68, .68]]) k.px(a * W, b * H, C0); } else k.edge(M0, M2, 1); },
  pate(k) { k.fill(B1); k.bits(M2, .2); k.bits(M1, .15); k.bits(B0, .08); },
  meat(k) { const { W, H } = k; k.fill(M1); for (let x = -H; x < W; x += 7) k.line(x, H - 1, x + H, 0, M0); k.bits(M2, .08); },
  crust(k) { const { H } = k; k.fill(C1); k.bits(C0, .08); k.bits(C2, .07); if (k.face == 'up') k.edge(C0, C2, 1); else { k.px(0, 0, C0, k.W, Math.min(2, H)); if (H > 4) { k.px(0, H - 3, C2, k.W, 3); k.px(0, H - 1, B1, k.W, 1); } } },
  score(k) { M.crust(k); const { W, H } = k; for (let i = 0; i < 3; i++) { const x = W * (i + .5) / 3 - 2; k.line(x - 4, H - 3, x + 5, 2, C2, 4); k.line(x - 4, H - 4, x + 4, 2, C0, 3); } },
  moonside(k) { const { W, H } = k; k.fill(C2); for (let x = 0; x < W; x += 6) { k.px(x + 1, 0, C1, 4, H); k.px(x + 2, 0, C0, 1, H); } k.px(0, 0, C0, W, 1); k.px(0, 1, C1, W, 1); k.px(0, H - 2, B0, W, 2); },
  moonbase(k) { k.fill(C1); k.rings(2, 4, [1, 3], [null, C2, C0]); k.bits(C2, .03); },
  moontop(k) { const { W, H } = k, x = W / 2, y = H / 2; k.fill(C1); k.rings(1, 4, [1, 3], [null, B0, C0]);
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, px = x + Math.cos(a) * W * .22, py = y + Math.sin(a) * H * .22; k.disc(px, py, W * .11, H * .11, C2); k.disc(px, py, W * .11 - 1.2, H * .11 - 1.2, C0); }
    k.disc(x, y, W * .13, H * .13, B0); k.disc(x, y, W * .13 - 1.2, H * .13 - 1.2, C0); },
  moonwedge(k) { const { W, H } = k; k.fill(C1); for (const [a, b] of [[.75, .2], [.55, .55], [.2, .75]]) { k.disc(a * W, b * H, 2.6, 2.6, C2); k.disc(a * W, b * H, 1.4, 1.4, C0); } k.edge(C0, B0, 1); },
  yolk(k) { const { W, H } = k, x = W / 2, y = H / 2; k.fill(C2); k.px(2, 2, C0, W - 4, H - 4); const d = Math.min(W, H) * .3; k.disc(x, y, d + 1, d + 1, C1); k.disc(x, y, d, d, B0); k.px(x - d / 2, y - d / 2, C1, 2, 2); },
  jelly(k) { const { W, H, r } = k; k.fill(B0); k.px(0, 0, C1, W, Math.max(1, H >> 2));
    for (let y = 2; y < H - 3; y += 6) for (let x = 2; x < W - 3; x += 6) { const v = r(), a = x + (r() * 2 | 0), b = y + (r() * 2 | 0);
      if (v < .35) { k.px(a, b, M1, 4, 3); k.px(a, b, M0, 2, 2); } else if (v < .5) { k.px(a, b, B2, 4, 2); k.px(a + 1, b + 2, B2, 2, 1); } else if (v < .62) { k.px(a + 1, b, C1, 2, 4); k.px(a, b + 1, C1, 4, 2); } }
    k.edge(C0, B1, 1); if (W > 8 && H > 8) { k.line(2, H / 2, 2, 3, W0); k.line(3, 2, Math.min(8, W - 3), 2, W0); } },
  fat(k) { k.fill(W1); k.bits(W0, .3); k.bits(C0, .05); k.edge(W0, W2, 1); },
  porc(k) { k.fill(P0); k.edge(W0, P1, 1); },
  plate(k) { k.fill(P0); k.rings(2, 4, [1, 3, 5, 6], [null, P2, P0, P2, null]); for (let y = 12; y < k.H - 12; y += 8) for (let x = 12; x < k.W - 12; x += 8) k.px(x, y, P1, 2, 2); },
  bowl(k) { const { W, H } = k; k.fill(P0); k.px(0, H * .25, P2, W, 1); k.px(0, H * .75, P2, W, 1); for (let x = 2; x < W - 1; x += 5) k.px(x, H / 2 - 1, P2, 2, 2); k.edge(W0, P1, 1); },
  dip(k) { const { W, H, r } = k; k.fill(B0); for (let i = 0; i < 4; i++) { const x = 1 + r() * (W - 4) | 0, y = 1 + r() * (H - 4) | 0; k.px(x, y, M1, 3, 3); k.px(x + 1, y + 1, B0); } k.bits(C0, .06, 1, 1); k.edge(B1, null, 1); k.px(2, 2, C0, 4, 1); },
  peanut(k) { k.fill(B1); k.bits(B0, .2); k.bits(C1, .16); k.bits(C0, .08); k.bits(M1, .03, 1, 1); k.edge(B2, null, 1); },
  molasses(k) { k.fill(B1); k.edge(B2, null, 1); k.px(0, 0, B2, 1, k.H); k.px(2, 2, C0, 4, 1); k.px(2, 3, C0, 1, 3); k.bits(B2, .08); },
  tea(k) { k.fill(B0); k.edge(B1, null, 1); k.px(2, 2, C0, 4, 1); k.px(k.W - 4, k.H - 3, C1, 2, 1); },
  amber(k) { const { W, H } = k; k.fill(B0); k.disc(W / 2, H / 2, W * .3, H * .3, C1); k.bits(C0, .03, 1, 1); k.edge(C1, B1, 2); if (W > 6 && H > 6) { k.line(2, H / 2, 2, 2, W0); k.line(3, 2, Math.min(7, W - 2), 2, W0); } },
  cilantro(k) { const { W, H, r } = k; k.clear(); for (let i = 0; i < 5; i++) { const x = W * (.1 + .6 * r()) | 0, y = H * (.1 + .5 * r()) | 0; k.line(W / 2, H - 1, x + 1, y + 1, L2); k.px(x, y, L1, 3, 3); k.px(x, y, L0, 2, 2); } },
  scallion(k) { const { W, H } = k; k.clear(); for (const [a, b] of [[.3, .35], [.72, .48], [.42, .74]]) { const x = a * W - 2 | 0, y = b * H - 2 | 0; k.px(x, y, L1, 4, 4); k.px(x + 1, y + 1, L0, 2, 2); } },
  flower(k) { const { W, H } = k, x = W / 2, y = H / 2; k.clear(); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; k.disc(x + Math.cos(a) * W * .26, y + Math.sin(a) * H * .26, W * .2, H * .2, B0); } k.disc(x, y, W * .17, H * .17, C1); k.px(x - 1, y - 1, C0, 2, 2); },
};

// ===== hinh khoi =====
const FACES = ['north', 'south', 'east', 'west', 'up', 'down'];
function box(a, b, mat, o = {}) { return { from: a.slice(), to: b.slice(), rot: o.rot, mat, o, ref: o.ref || [a.slice(), b.slice()] }; }
function facesOf(e) {
  const o = e.o, [X0, Y0, Z0] = e.ref[0], [X1, Y1, Z1] = e.ref[1], [x0, y0, z0] = e.from, [x1, y1, z1] = e.to, w = X1 - X0, h = Y1 - Y0, d = Z1 - Z0;
  const uv = { up: [[x0 - X0, z0 - Z0, x1 - X0, z1 - Z0], w, d], down: [[x0 - X0, Z1 - z1, x1 - X0, Z1 - z0], w, d],
    north: [[X1 - x1, Y1 - y1, X1 - x0, Y1 - y0], w, h], south: [[x0 - X0, Y1 - y1, x1 - X0, Y1 - y0], w, h],
    west: [[z0 - Z0, Y1 - y1, z1 - Z0, Y1 - y0], d, h], east: [[Z1 - z1, Y1 - y1, Z1 - z0, Y1 - y0], d, h] };
  const faces = {};
  for (const f of o.only || FACES) {
    const [rect, tw, th] = uv[f];
    if (tw <= 0 || th <= 0 || rect[2] - rect[0] <= 0 || rect[3] - rect[1] <= 0) continue;
    faces[f] = { m: o[f] || (f != 'up' && f != 'down' && o.side) || e.mat, uv: rect, w: tw, h: th, face: f == 'up' || f == 'down' ? 'up' : 'side' };
  }
  return faces;
}
// bat giac n bac: tra ve cac khoi lien mach dung chung UV
function disc(x, y, z, w, d, h, n, t, mat, o = {}) {
  const ref = [[x, y, z], [x + w, y + h, z + d]], out = [];
  const cuts = n == 1 ? [[0, t, t], [t, d - t, 0], [d - t, d, t]] : [[0, t, 2 * t], [t, 2 * t, t], [2 * t, d - 2 * t, 0], [d - 2 * t, d - t, t], [d - t, d, 2 * t]];
  for (const [a, b, i] of cuts) out.push(box([x + i, y, z + a], [x + w - i, y + h, z + b], mat, { ...o, ref }));
  return out;
}
// tru nam ngang doc truc x, tiet dien bat giac
function rollX(x0, x1, y, z, s, mat, o = {}) {
  const t = .6, ref = [[x0, y, z], [x1, y + s, z + s]];
  return [box([x0, y, z + t], [x1, y + s, z + s - t], mat, { ...o, ref }), box([x0, y + t, z], [x1, y + s - t, z + t], mat, { ...o, ref }), box([x0, y + t, z + s - t], [x1, y + s - t, z + s], mat, { ...o, ref })];
}
function bowlRaw(x, y, z, s, fill, h = 1.5) {
  const e = x + s, f = z + s, b = y + .75, t = b + h, q = .75, o = { up: 'porc', down: 'porc' };
  return [box([x, y, z], [e, b, f], 'porc'), box([x, b, z], [e, t, z + q], 'bowl', o), box([x, b, f - q], [e, t, f], 'bowl', o),
    box([x, b, z + q], [x + q, t, f - q], 'bowl', o), box([e - q, b, z + q], [e, t, f - q], 'bowl', o), box([x + q, b, z + q], [e - q, t - .5, f - q], fill, { only: ['up'] })];
}
const plate = () => disc(1, 0, 1, 14, 14, .75, 2, 1, 'porc', { up: 'plate' }).map(e => (e.b = 1, e));
function bowl(...a) { const l = bowlRaw(...a); l.forEach((e, i) => i == l.length - 1 ? e.liq = 1 : e.b = 1); return l; }
const decal = (a, w, d, mat, rot) => box(a, [a[0] + w, a[1], a[2] + d], mat, { only: ['up'], rot });
const rot = (axis, angle, x, y, z) => ({ axis, angle, origin: [x, y, z] });

const D = {
  banh_day: () => [box([1, 0, 1], [15, .75, 15], 'leaf'),
    ...disc(2, .75, 2, 6.5, 6.5, 1.35, 2, 1, 'rice'), box([3.25, 2.1, 3.25], [7.25, 2.75, 7.25], 'rice'),
    ...disc(7.75, .75, 7.75, 6.5, 6.5, 1.2, 2, 1, 'rice'), ...disc(7.75, 1.95, 7.75, 6.5, 6.5, .85, 1, 1, 'pink', { up: 'gioslice' }),
    ...disc(7.75, 2.8, 7.75, 6.5, 6.5, 1.15, 1, 1, 'rice'), box([9, 3.95, 9], [13, 4.6, 13], 'rice')],
  banh_mi: () => [box([2, 0, 5.5], [14, 2.25, 10.5], 'crust'), box([1, .25, 6.25], [2, 2, 9.75], 'crust'), box([14, .25, 6.25], [15, 2, 9.75], 'crust'),
    box([2, 2.25, 9.25], [14, 4, 10.5], 'crust'), box([1.75, 2.25, 6], [14.25, 3.25, 9.25], 'pate'), box([2, 3.25, 7], [14, 4, 9.25], 'meat'),
    box([2.4, 3.25, 4.9], [5, 3.7, 7], 'cucumber', { rot: rot('y', 15, 3.7, 3.25, 6) }), box([10.6, 3.25, 4.9], [13.2, 3.7, 7], 'cucumber', { rot: rot('y', -20, 11.9, 3.25, 6) }),
    box([4.6, 3.3, 5.2], [9, 3.8, 5.9], 'carrot', { rot: rot('y', -8, 6.8, 3.3, 5.5) }), box([7.4, 3.5, 5.7], [11.6, 4, 6.4], 'daikon', { rot: rot('y', 10, 9.5, 3.5, 6) }),
    box([8.4, 3.8, 5.1], [9.6, 4.15, 6.2], 'tomato'), box([4.2, 3.6, 5.6], [6.8, 5.2, 5.6], 'cilantro', { only: ['north', 'south'] }),
    box([2, 4, 5.75], [14, 6, 10.75], 'crust'), box([2.5, 6, 6.5], [13.5, 6.75, 10], 'crust', { up: 'score' }),
    box([1, 4.25, 6.5], [2, 5.75, 10], 'crust'), box([14, 4.25, 6.5], [15, 5.75, 10], 'crust')],
  banh_tro: () => [box([1, 0, 1], [15, .75, 15], 'leaf'),
    ...rollX(3, 13, .75, 7.6, 3.2, 'wrapx', { east: 'leafwrap', west: 'leafwrap' }), ...rollX(3, 13, .75, 11.2, 3.2, 'wrapx', { east: 'leafwrap', west: 'leafwrap' }),
    ...[[5.2, 9.2], [10.4, 9.2], [5.2, 12.8], [10.4, 12.8]].map(([x, z]) => box([x, 3.95, z - .5], [x + .8, 4.45, z + .5], 'lat', { rot: rot('y', 45, x + .4, 4, z) })),
    box([3, .75, 2.25], [9, 2.75, 6], 'amber'), box([3.6, 2.75, 2.85], [8.4, 3.75, 5.4], 'amber'),
    box([1.75, .75, 2], [2.75, 2.6, 6.25], 'leafwrap', { rot: rot('z', 20, 2.75, .75, 4) }), decal([2.5, .8, 1.5], 7.5, 5.5, 'lettuce', rot('y', 8, 6, .8, 4)),
    ...bowl(10.25, .75, 2, 4.5, 'molasses')],
  banh_trung_thu: () => [...plate(),
    ...disc(2, .75, 4.25, 9, 9, 3.75, 2, 1, 'moonside', { up: 'moonbase' }), ...disc(3, 4.5, 5.25, 7, 7, .9, 1, 1, 'moonside', { up: 'moontop' }),
    box([10.75, .75, 2.25], [13.75, 4.5, 5.75], 'moonside', { up: 'moonwedge', north: 'yolk', west: 'yolk', rot: rot('y', 12, 12.25, .75, 4) }),
    ...bowl(11, .75, 8.75, 3.5, 'tea')],
  gio_cha: () => { const ref = [[8, .75, 6], [13.5, 6.25, 13.75]], o = { ref, north: 'giocut', side: 'wrapz', up: 'wrapz', down: 'leafwrap', south: 'leafwrap' };
    const slice = (x, y, z, a) => disc(x, y, z, 5, 5, .9, 1, .7, 'pink', { up: 'gioslice', rot: rot('y', a, x + 2.5, y, z + 2.5) });
    return [...plate(), box([9, .75, 6], [12.5, 6.25, 13.75], 'wrapz', o), box([8, 1.75, 6], [9, 5.25, 13.75], 'wrapz', o), box([12.5, 1.75, 6], [13.5, 5.25, 13.75], 'wrapz', o),
      box([10.1, 6.25, 7.7], [11.4, 6.7, 8.5], 'lat', { rot: rot('y', 45, 10.75, 6.25, 8.1) }), box([10.1, 6.25, 11.7], [11.4, 6.7, 12.5], 'lat', { rot: rot('y', -45, 10.75, 6.25, 12.1) }),
      ...slice(2.25, .75, 2.5, 12), ...slice(3, 1.65, 5.5, -18), ...slice(2.25, .75, 9, 24),
      box([8.25, .75, 2], [10.75, 2.1, 4.75], 'chaque', { rot: rot('y', -22.5, 9.5, .75, 3.4) }), box([11, .75, 2.5], [13.5, 1.85, 5.25], 'chaque', { rot: rot('y', 22.5, 12.25, .75, 3.9) })]; },
  goi_cuon: () => { const e = { east: 'rollend', west: 'rollend' }, a = [...plate()];
    for (const z of [7.4, 10.9]) a.push(...rollX(2.75, 12.25, .75, z, 3.1, 'paper', e), box([12.25, 2.4, z + 1.3], [14.9, 2.75, z + 1.75], 'chive', { rot: rot('y', 9, 12.25, 2.4, z + 1.5) }),
      box([1.9, 1.2, z + .7], [2.75, 3.9, z + 2.4], 'cucumber', { rot: rot('z', 15, 2.75, 1.2, z + 1.5) }));
    return [...a, ...bowl(2.25, .75, 1.75, 5, 'peanut'), box([8.5, .75, 2.75], [13.5, 3.35, 5.35], 'paper', { ...e, rot: rot('y', -22.5, 11, .75, 4) })]; },
  nem_ran: () => { const a = [...plate(), decal([1.5, .85, 5.5], 13, 9.5, 'lettuce')];
    const roll = (x, y, z, ang) => rollX(x, x + 10, y, z, 2.7, 'nem', { east: 'nemend', west: 'nemend', rot: rot('y', ang, x + 5, y, z + 1.35) });
    return [...a, ...roll(3, .9, 7.4, 3), ...roll(3, .9, 10.6, -4), ...roll(3.2, 3.3, 9, 11),
      box([9.25, .75, 2.5], [13.75, 3.25, 4.9], 'nem', { west: 'nemend', east: 'nemend', rot: rot('y', 30, 11.5, .75, 3.7) }),
      ...bowl(2, .75, 1.75, 4.5, 'dip'), box([6.75, .75, 1.75], [8.75, 1.4, 3.75], 'tomato', { rot: rot('y', 20, 7.75, .75, 2.75) }), box([6.9, .75, 3.9], [8.9, 1.25, 5.6], 'cucumber', { rot: rot('y', -25, 7.9, .75, 4.75) })]; },
  thit_dong: () => { const cube = (a, b, r) => [box(a, b, 'jelly', { rot: r }), box([a[0], b[1], a[2]], [b[0], b[1] + .6, b[2]], 'fat', { rot: r })];
    return [...plate(), ...cube([2.5, .75, 5.25], [10.25, 4.75, 13]), ...cube([11, .75, 4.25], [13.75, 4.25, 10], rot('y', -22.5, 12.4, .75, 7)), ...cube([4.75, .75, 1.75], [8, 2.75, 4.5], rot('y', 18, 6.4, .75, 3.1)),
      decal([4.75, 5.4, 7.5], 3.5, 3.5, 'flower'), decal([2.9, 5.39, 5.6], 2.5, 2.5, 'scallion'), decal([7.4, 5.39, 10.2], 2.5, 2.5, 'scallion'), decal([5.1, 3.4, 1.9], 2.5, 2.5, 'cilantro', rot('y', 30, 6.3, 3.4, 3.1))]; },
};

Object.assign(M, {
  leaf(k) { const { W, H } = k, v = H > W, S = v ? W : H, L = v ? H : W, set = (a, b, c) => v ? k.px(b, a, c, 2, 2) : k.px(a, b, c, 2, 2); k.fill(L1);
    for (let a = -S; a < L; a += 16) for (let i = 0; i < S / 2 - 2; i += 2) for (const s of [-1, 1]) set(a + i, S / 2 + s * i - 1, L0); for (let a = 0; a < L; a += 2) set(a, S / 2 - 1, L0); k.edge(L0, L2, 1); },
  porc(k) { k.fill(P0); k.edge(null, P1, 1); },
  bowl(k) { const { W, H } = k; k.fill(P0); k.px(0, H * .2, P2, W, 2); for (let x = 2; x < W - 2; x += 6) k.px(x, H * .55, P1, 2, 2); k.px(0, H - 2, P1, W, 2); },
  crust(k) { const { H } = k; k.fill(C1); k.bits(C0, .06); k.bits(C2, .05); if (k.face == 'up') k.edge(C0, C2, 1); else { k.px(0, 0, C0, k.W, 1); if (H > 4) k.px(0, H - 2, C2, k.W, 2); } },
  score(k) { M.crust(k); const { W, H } = k; for (let i = 0; i < 3; i++) { const x = W * (i + .5) / 3; k.line(x - 3, H - 4, x + 2, 2, C2, 3); k.line(x - 3, H - 5, x + 1, 2, C0, 2); } },
  noodle(k) { k.fill(W1); for (let y = 0; y < k.H; y += 3) for (let x = (y % 2) * 2; x < k.W; x += 5) k.px(x, y, W0, 3, 1); k.bits(W2, .05, 2, 1); k.edge(null, W2, 1); },
  noodley(k) { k.fill(C1); for (let y = 0; y < k.H; y += 3) for (let x = (y % 2) * 2; x < k.W; x += 5) k.px(x, y, C0, 3, 1); k.bits(C2, .07, 2, 1); k.edge(null, C2, 1); },
  broth(k) { k.fill(B0); k.bits(M1, .12, 3, 2); k.bits(C1, .08, 2, 1); k.edge(B1, null, 1); },
  beef(k) { k.fill(M1); k.bits(M2, .16); k.line(1, k.H - 2, k.W - 2, 1, M0); k.edge(M0, M2, 1); },
  pork(k) { k.fill(M0); k.px(0, 0, C2, k.W, 2); k.bits(W1, .12, 3, 1); k.edge(null, M1, 1); },
  rib(k) { k.fill(B0); for (let x = -k.H; x < k.W; x += 6) k.line(x, k.H - 1, x + k.H, 0, B1, 2); k.bits(C1, .08); k.edge(C1, B2, 1); },
  egg(k) { const { W, H } = k; k.fill(W0); k.edge(null, C1, 1); if (k.face == 'up') { const d = Math.min(W, H) * .25; k.disc(W / 2, H / 2, d + 1, d + 1, C2); k.disc(W / 2, H / 2, d, d, C1); k.px(W / 2 - d / 2, H / 2 - d / 2, C0, 2, 2); } },
  crepe(k) { k.fill(C1); k.bits(C0, .14); k.bits(C2, .11); k.bits(B0, .04, 1, 1); k.edge(C0, C2, 1); },
  sprout(k) { k.clear(); for (let i = 0; i < k.W * k.H / 16; i++) { const x = k.r() * (k.W - 4), y = k.r() * (k.H - 2); k.px(x, y, W0, 3, 1); k.px(x + 3, y + 1, C0); } },
  shrimp(k) { k.clear(); for (let x = 1; x + 6 <= k.W; x += 8) k.sprite(x, Math.max(0, (k.H - 6) >> 1), SHRIMP, { a: B0, b: M0, c: M2 }); },
  tofu(k) { const { W, H } = k; k.fill(C1); k.bits(C0, .12); k.bits(C2, .09); if (k.face == 'up') k.edge(C0, C2, 1); else { k.px(0, 0, C0, W, 1); k.px(0, H - 2, C2, W, 2); } },
  chacom(k) { k.fill(C1); k.bits(L1, .28); k.bits(C2, .12); k.bits(L0, .1, 1, 1); k.edge(C0, C2, 1); },
  mam(k) { k.fill(M2); k.bits(B1, .2); k.px(2, 2, M0, 3, 1); },
  xoi(k) { k.fill(C0); k.bits(C1, .28, 2, 1); k.bits(W0, .1, 1, 2); if (k.face != 'up') k.px(0, k.H - 2, C1, k.W, 2); },
  comx(k) { k.fill(L0); k.bits(L1, .3, 2, 1); k.bits(C0, .08, 1, 1); if (k.face != 'up') k.px(0, k.H - 2, L1, k.W, 2); },
  glass(k) { const { W, H } = k; k.clear(); k.px(0, 0, P0, W, 1); k.px(0, H - 1, P1, W, 1); k.px(0, 0, P0, 1, H); k.px(W - 1, 0, P1, 1, H); if (W > 8 && H > 14) { k.line(2, 8, 6, 4, W0); k.line(2, 13, 4, 11, W0); } },
  bean(k) { k.fill(M2); k.bits(M1, .35); k.bits(M0, .07, 1, 1); },
  mung(k) { k.fill(C1); k.bits(C0, .3); k.bits(C2, .1, 1, 1); },
  pandan(k) { k.fill(L1); k.bits(L0, .25, 3, 2); k.bits(L2, .14, 2, 3); },
  coco(k) { k.fill(W0); k.bits(W1, .2, 3, 1); },
  suong(k) { k.fill(C1); k.bits(C0, .12, 3, 1); for (let y = 1; y < k.H - 2; y += 6) for (let x = 1 + (y % 12 > 5 ? 3 : 0); x < k.W - 3; x += 7) { k.px(x, y, B2, 4, 4); k.px(x, y, B1, 4, 1); k.px(x + 1, y + 1, C2); } },
  jelblk(k) { k.fill(B2); k.bits(B1, .2); k.px(1, 1, C1, 2, 1); k.edge(B1, null, 1); },
  cane(k) { k.fill(C0); k.bits(L0, .25, 3, 2); k.bits(W0, .08); },
  stalk(k) { k.fill(L0); for (let y = 6; y < k.H; y += 10) { k.px(0, y, C2, k.W, 2); k.px(0, y - 1, C0, k.W, 1); } k.px(0, 0, L1, 1, k.H); k.px(k.W - 1, 0, L2, 1, k.H); },
  coffee(k) { k.fill(B1); k.bits(B2, .2); k.bits(B0, .1); },
  milk(k) { k.fill(W1); k.bits(C0, .2, 3, 1); },
  foam(k) { k.fill(C0); k.bits(W0, .3); k.bits(C1, .15); },
  lime(k) { const { W, H } = k, x = W / 2, y = H / 2; k.clear(); k.disc(x, y, x, y, L2); k.disc(x, y, x - 1.5, y - 1.5, C0); k.disc(x, y, x - 3, y - 3, L0); k.line(x, 2, x, H - 3, C0); k.line(2, y, W - 3, y, C0); k.line(3, 3, W - 4, H - 4, C0); k.line(W - 4, 3, 3, H - 4, C0); },
  ice(k) { k.fill(W0); k.edge(P0, P1, 1); k.px(1, 1, P0, 2, 2); k.line(2, k.H - 3, k.W - 3, 2, P1); },
  straw(k) { for (let y = 0; y < k.H; y += 4) { k.px(0, y, M1, k.W, 2); k.px(0, y + 2, W0, k.W, 2); } },
  metal(k) { k.fill(P1); k.px(0, 0, W0, k.W, 1); k.px(0, k.H - 1, P2, k.W, 1); k.px(1, 0, P0, 1, k.H); k.bits(P0, .06, 1, 1); },
  nep(k) { k.fill(W1); k.bits(W0, .3, 2, 1); k.bits(C0, .2, 2, 1); k.bits(M2, .05, 1, 1); },
  cloth(k) { k.fill(M1); k.bits(M0, .08); k.edge(M0, M2, 1); k.px(0, k.H >> 1, C1, k.W, 1); },
  jar(k) { const { W, H } = k; k.fill(B0); k.bits(B1, .12); k.edge(C1, B1, 1); if (k.face != 'up' && W > 12 && H > 12) { for (let i = -6; i <= 6; i++) { const h = 6 - Math.abs(i); k.px(W / 2 + i, H / 2 - h, M1, 1, h * 2 + 1); } k.px(W / 2 - 2, H / 2 - 2, C1, 4, 4); k.px(W / 2 - 1, H / 2 - 1, C0, 2, 2); } },
  cuon(k) { k.fill(W0); k.bits(W1, .3, 3, 2); k.bits(B1, .06); k.bits(L1, .05, 1, 1); k.edge(null, W2, 1); },
  shallot(k) { k.fill(C2); k.bits(C1, .4, 1, 1); k.bits(B0, .2, 1, 1); },
});

const Bs = a => a.map(e => (e.b = 1, e)), Lq = a => a.map(e => (e.liq = 1, e));
const tray = (a = 1, z = 15) => Bs([box([a, 0, a], [z, .75, z], 'leaf')]);
const big = fill => bowl(2, 0, 2, 12, fill, 3.25);
const yr = (a, x, y, z) => ({ rot: rot('y', a, x, y, z) });
const sticks = y => [3.2, 4.4].map(z => Object.assign(box([1, y, z], [15, y + .5, z + .6], 'lat'), { stick: 1, b: 1 }));
const glass = (x, z, s, h, y = 0) => { const e = x + s, f = z + s, b = y + .75, t = b + h, ns = { only: ['north', 'south'] }, ew = { only: ['east', 'west'] };
  return Bs([box([x, y, z], [e, b, f], 'porc'), box([x, b, z], [e, t, z], 'glass', ns), box([x, b, f], [e, t, f], 'glass', ns), box([x, b, z], [x, t, f], 'glass', ew), box([e, b, z], [e, t, f], 'glass', ew)]); };
const fillg = (x, z, s, layers) => Lq(layers.map(([a, b, m]) => box([x + .25, a, z + .25], [x + s - .25, b, z + s - .25], m)));
const straw = (x, z, a, b) => Bs([box([x, a, z], [x + .75, b, z + .75], 'straw', { rot: rot('z', -12, x, a, z) })]);
const cut = (els, x0, x1) => els.map(e => { e.from[0] = Math.max(e.from[0], x0); e.to[0] = Math.min(e.to[0], x1); return e; }).filter(e => e.to[0] > e.from[0]);
const cubeJ = (a, b, o = {}) => [box(a, b, 'jelly', o), box([a[0], b[1], a[2]], [b[0], b[1] + .6, b[2]], 'fat', o)];
const ends = { east: 'rollend', west: 'rollend' };

Object.assign(D, {
  bun_bo_hue: () => [...big('broth'), box([4, 3, 4], [12, 4.4, 12], 'noodle'), box([4.5, 4.4, 4.5], [8.5, 4.9, 8], 'beef', yr(20, 6.5, 4.4, 6)), box([8.75, 4.4, 5], [11.75, 4.85, 8.5], 'beef', yr(-15, 10, 4.4, 7)),
    ...disc(4.5, 4.4, 8.25, 3.5, 3.5, .6, 1, .75, 'pink', { up: 'gioslice' }), box([9.25, 4.4, 9], [10.75, 5.4, 10.5], 'tomato'), decal([6.5, 5.1, 7], 4, 4, 'scallion'), decal([8.5, 4.6, 8.5], 3.5, 3.5, 'cilantro'), ...sticks(4.1)],
  cao_lau: () => [...big('broth'), box([4, 3, 4], [12, 4.4, 12], 'noodley'), box([5, 4.4, 4.5], [11, 5, 6.5], 'pork', yr(8, 8, 4.4, 5.5)), box([5, 4.4, 6.75], [11, 5, 8.75], 'pork', yr(-6, 8, 4.4, 7.75)),
    ...[[4.5, 9.5], [6.5, 10], [10, 9.25]].map(([x, z]) => box([x, 4.4, z], [x + 1.25, 5.4, z + 1.25], 'tofu', yr(20, x + .6, 4.4, z + .6))), decal([7.5, 4.6, 8.5], 4, 4, 'cilantro'), decal([8, 5.1, 5], 3.5, 3.5, 'scallion'), ...sticks(4.1)],
  bun_cha: () => [...plate(), box([2, .75, 8], [8.5, 2.25, 14], 'noodle'), box([3, 2.25, 9], [7.5, 3, 13], 'noodle'), decal([8.5, .9, 7.75], 6, 6.25, 'lettuce'), ...bowl(6, .75, 1.5, 6.5, 'dip', 1.75),
    box([7.5, 2.4, 3], [9.5, 3.25, 5], 'rib', yr(20, 8.5, 2.4, 4)), box([9.75, 2.4, 4.5], [11.5, 3.25, 6.5], 'rib'), box([8, 2.4, 5.5], [9.25, 3, 6.75], 'carrot'), box([1.75, .75, 2], [4.5, 1.6, 4.5], 'rib'), box([2.25, .75, 4.75], [5, 1.6, 7], 'rib', yr(-18, 3.6, .75, 5.8))],
  banh_xeo: () => [...plate(), box([2.75, .75, 6], [13.25, 1.75, 12], 'crepe'), box([3.75, .75, 5], [12.25, 1.75, 6], 'crepe'), box([3.75, .75, 12], [12.25, 1.75, 13.25], 'crepe'),
    decal([3.5, 1.9, 5.25], 9, 3.5, 'sprout'), decal([4, 2.1, 5.5], 8.5, 3, 'shrimp'), box([3.25, 2.3, 7.75], [12.75, 3.2, 11.75], 'crepe', { rot: rot('x', -8, 8, 2.3, 12) }), box([4.25, 2.3, 11.75], [11.75, 3.1, 12.75], 'crepe'),
    decal([1.5, 1, 1.5], 5, 4.5, 'lettuce'), ...bowl(10.25, .75, 1.25, 4, 'dip')],
  com_tam: () => [...plate(), box([2.5, .75, 8], [9.75, 2.5, 14], 'rice'), box([3.5, 2.5, 9], [8.75, 3.5, 13], 'rice'), box([8, .75, 2.5], [14, 2, 7.5], 'rib', yr(-18, 11, .75, 5)), box([2, .75, 2], [7, 1.4, 6.75], 'egg'),
    box([10.75, .75, 8.75], [13.75, 1.3, 11], 'cucumber'), box([10.5, .75, 11.5], [13.5, 1.3, 13.75], 'cucumber', yr(15, 12, .75, 12.6)), box([10.5, 1.3, 10], [12.75, 1.9, 12.25], 'tomato'), decal([4.5, 3.6, 9.5], 3, 3, 'scallion')],
  com_xanh: () => [...tray(), ...disc(3, .75, 3, 10, 10, 1.5, 2, 1.25, 'comx'), ...disc(4.25, 2.25, 4.25, 7.5, 7.5, 1.25, 2, 1, 'comx'), box([5.75, 3.5, 5.75], [10.25, 4.5, 10.25], 'comx'),
    ...Bs([box([2, .75, 13.25], [11, 1.5, 14], 'lat'), box([5.5, .75, 13], [6.75, 1.75, 14.25], 'cloth')])],
  xoi: () => [...tray(), ...disc(3, .75, 3, 10, 10, 1.75, 2, 1.25, 'xoi'), ...disc(4.25, 2.5, 4.25, 7.5, 7.5, 1.25, 2, 1, 'xoi'), box([5.75, 3.75, 5.75], [10.25, 4.5, 10.25], 'mung'),
    box([6.5, 4.5, 7], [8, 5, 8.5], 'shallot'), box([8.5, 4.5, 8.25], [9.75, 4.9, 9.5], 'shallot'), decal([7.5, 5.05, 6], 3, 3, 'scallion')],
  bun_dau: () => [...tray(), box([2, .75, 8.5], [6, 2, 13.5], 'noodle'), box([6.5, .75, 9.75], [10, 1.75, 14], 'noodle'), box([2.25, .75, 2.25], [5.25, 2.75, 5.25], 'tofu', yr(15, 3.75, .75, 3.75)),
    box([6, .75, 2.75], [8.75, 2.5, 5.5], 'tofu'), box([3.75, .75, 5.75], [6.5, 2.25, 8.25], 'tofu', yr(-12, 5, .75, 7)), box([10.75, .75, 8.75], [14, 1.5, 11], 'pork'), box([10.75, .75, 11.5], [14, 1.5, 13.75], 'pork', yr(10, 12, .75, 12.5)),
    box([7, .75, 6.25], [10, 1.75, 9], 'chacom', yr(-8, 8.5, .75, 7.5)), decal([9.25, 1.9, 5.5], 3, 3, 'cilantro'), ...bowl(10, .75, 2, 4.5, 'mam')],
  banh_cuon: () => [...plate(), ...[6.75, 9.25, 11.75].flatMap(z => rollX(3, 13, .75, z, 2.3, 'cuon', ends)),
    ...[[4.5, 7.4], [8, 9.9], [10.5, 7.4], [6, 12.4]].map(([x, z]) => box([x, 3.05, z], [x + 1.25, 3.45, z + 1], 'shallot', yr(30, x + .6, 3, z + .5))),
    box([2.25, .75, 2], [5.25, 1.9, 5], 'chaque', yr(20, 3.75, .75, 3.5)), ...disc(5.75, .75, 2.5, 3.5, 3.5, .75, 1, .75, 'pink', { up: 'gioslice' }), ...bowl(10, .75, 1.5, 4.5, 'dip')],
  che_ba_mau: () => [...glass(4.5, 4.5, 7, 10.5), ...fillg(4.5, 4.5, 7, [[.75, 3.5, 'bean'], [3.5, 6, 'mung'], [6, 8.5, 'pandan'], [8.5, 9.75, 'coco']]),
    ...Lq([box([5.25, 9.75, 5.25], [7.75, 11.25, 7.75], 'ice', yr(20, 6.5, 9.75, 6.5)), box([8, 9.75, 7.5], [10.25, 11, 9.75], 'ice', yr(-15, 9, 9.75, 8.5))]), ...straw(8.5, 5.5, 8, 15)],
  suong_sao: () => [...glass(4.5, 4.5, 7, 10.5), ...fillg(4.5, 4.5, 7, [[.75, 8.75, 'suong']]),
    ...Lq([box([5.25, 8.75, 5.5], [7.25, 10.25, 7.5], 'jelblk', yr(25, 6, 9, 6.5)), box([7.75, 8.75, 7.75], [9.75, 10, 9.75], 'jelblk'), box([5.5, 8.75, 8], [7.5, 10.5, 10], 'ice', yr(-20, 6.5, 9, 9))]), ...straw(8.75, 5.25, 7, 15)],
  nuoc_mia: () => [...glass(5, 5, 6, 10), ...fillg(5, 5, 6, [[.75, 8.25, 'cane'], [8.25, 9.25, 'foam']]),
    ...Lq([box([5.75, 9.25, 6], [7.75, 10.75, 8], 'ice', yr(20, 6.75, 9.25, 7))]), ...straw(8.5, 6, 7.5, 14.5),
    ...Bs([box([9.25, 9, 4.75], [12.75, 12.5, 4.75], 'lime', { only: ['north', 'south'] }), box([1.5, 0, 2], [3, 10, 3.5], 'stalk', { rot: rot('z', -8, 2, 0, 2.7) }), box([2.5, 0, 11.5], [4, 8, 13], 'stalk', yr(20, 3.25, 0, 12.25))])],
  ca_phe: (o = {}) => [...Bs([box([3, 0, 3], [13, .5, 13], 'porc')]), ...glass(5, 5, 6, 7, .5), ...fillg(5, 5, 6, [[1.25, 3, 'milk'], [3, 6.75, 'coffee'], [6.75, 7.5, 'foam']]),
    ...(o.straw === false ? [] : o.drip ? [] : straw(8.5, 6, 5, 13)),
    ...(o.drip ? Bs([box([4, 8.25, 4], [12, 9, 12], 'metal'), box([5, 9, 5], [11, 12.5, 11], 'metal'), box([4.75, 12.5, 4.75], [11.25, 13.25, 11.25], 'metal'), box([7.25, 13.25, 7.25], [8.75, 14.25, 8.75], 'metal')]) : [])],
  ruou_nep: () => [...Bs([...disc(1.5, 0, 7.5, 7, 7, 6, 1, 1, 'jar'), box([3, 6, 9], [7, 7, 13], 'jar'), box([2.5, 7, 8.5], [7.5, 8.25, 13.5], 'cloth')]), ...bowl(8, 0, 1.5, 6.5, 'nep', 2.25),
    box([9.25, 2, 2.75], [13.25, 3.5, 6.75], 'nep'), box([10.25, 3.5, 3.75], [12.25, 4.25, 5.75], 'nep')],
  bat_com: () => [...bowl(3, 0, 3, 10, 'rice', 3.75), ...Lq([box([4, 3.5, 4], [12, 5.25, 12], 'rice'), box([5.25, 5.25, 5.25], [10.75, 6.25, 10.75], 'rice')]), ...sticks(4.6)],
  banh_day_mieng: () => [...tray(3, 13), ...disc(4.5, .75, 4.5, 7, 7, 1.5, 2, 1, 'rice'), ...disc(4.5, 2.25, 4.5, 7, 7, 1, 1, 1, 'pink', { up: 'gioslice' }), ...disc(4.5, 3.25, 4.5, 7, 7, 1.5, 1, 1, 'rice')],
  banh_mi_mieng: () => cut(D.banh_mi(), 4, 12),
  banh_tro_mieng: () => [...tray(3, 13), box([4, .75, 5], [12, 3.75, 11], 'amber'), box([4.75, 3.75, 5.75], [11.25, 4.5, 10.25], 'amber')],
  banh_trung_thu_mieng: () => [box([4.5, 0, 4.5], [11.5, 4.5, 11.5], 'moonside', { up: 'moonwedge', north: 'yolk', east: 'yolk' }), box([4.25, 4.5, 4.25], [11.75, 5.25, 11.75], 'moonside', { up: 'moonwedge' })],
  gio_cha_mieng: () => [...disc(3, 0, 3, 8.5, 8.5, 1.4, 1, 1.25, 'pink', { up: 'gioslice' }), ...disc(5, 1.4, 5, 8.5, 8.5, 1.4, 1, 1.25, 'pink', { up: 'gioslice', rot: rot('y', 18, 9.25, 1.4, 9.25) })],
  thit_dong_mieng: () => [...cubeJ([4.5, 0, 4.5], [11.5, 4, 11.5]), decal([6, 4.7, 6], 4, 4, 'scallion')],
  bun_dau_mieng: () => [box([4.5, 0, 4.5], [11.5, 5, 11.5], 'tofu'), decal([6, 5.1, 6], 4, 4, 'cilantro')],
});

function eaten(els, k, max) {
  if (!k) return els;
  const f = k / (max + 1), clip = (list, ax) => { if (!list.length) return []; const a = Math.min(...list.map(e => e.from[ax])), b = Math.max(...list.map(e => e.to[ax])), lim = b - (b - a) * f;
    return list.filter(e => e.from[ax] < lim - .05).map(e => { e.to[ax] = Math.min(e.to[ax], lim); return e; }); };
  const isBase = e => e.b || e.mat == 'leaf' || e.mat == 'lettuce';
  return [...els.filter(isBase), ...clip(els.filter(e => !isBase(e) && !e.liq), 0), ...clip(els.filter(e => e.liq), 1)];
}

async function build(name, opt = {}) {
  let els = eaten(D[name](opt), opt.k || 0, opt.max || 3);
  if (opt.noStick) els = els.filter(e => !e.stick);
  newProject(Formats.java_block); Project.name = name; unselectAll(); Project.texture_width = 64; Project.texture_height = 64;
  const T = {}, json = [];
  const tex = f => {
    const W = Math.round(f.w * 4), H = Math.round(f.h * 4), key = `${f.m}_${W}x${H}${f.face == 'up' ? '' : '_s'}`;
    if (!T[key]) {
      const cv = document.createElement('canvas'); cv.width = cv.height = 64; const g = cv.getContext('2d', { willReadFrequently: true });
      g.save(); g.beginPath(); g.rect(0, 0, W, H); g.clip(); M[f.m](kit(g, W, H, rng(key), f.face)); g.restore();
      if (W < 64) g.drawImage(cv, W - 1, 0, 1, H, W, 0, Math.min(2, 64 - W), H);
      if (H < 64) g.drawImage(cv, 0, H - 1, W + 2, 1, 0, H, W + 2, Math.min(2, 64 - H));
      const url = cv.toDataURL();
      const t = new Texture({ name: key + '.png', folder: 'item/food', namespace: 'vn4' }).fromDataURL(url).add(false);
      T[key] = { url, t };
    }
    return key;
  };
  const made = [];
  els.forEach((e, i) => {
    const R = v => Math.round(v * 1000) / 1000;
    const c = new Cube({ name: 'c' + i, from: e.from.map(R), to: e.to.map(R), autouv: 0, box_uv: false, origin: e.rot ? e.rot.origin : [8, 8, 8], rotation: e.rot ? ['x', 'y', 'z'].map(a => a == e.rot.axis ? e.rot.angle : 0) : [0, 0, 0] }).init();
    const jf = {}, fs = facesOf(e);
    for (const f of FACES) {
      const s = fs[f];
      if (!s) { c.faces[f].texture = null; continue; }
      const key = tex(s);
      c.faces[f].texture = T[key].t.uuid; c.faces[f].uv = s.uv.map(v => v * 4);
      jf[f] = { uv: s.uv.map(R), texture: '#' + key };
    }
    const je = { from: e.from.map(R), to: e.to.map(R), faces: jf }; if (e.rot) je.rotation = e.rot;
    json.push(je); made.push(c);
  });
  await new Promise(r => setTimeout(r, opt.quick ? 30 : 300));
  Canvas.updateAll(); unselectAll();
  try { three_grid.visible = false; } catch (e) {}
  const P = Preview.selected, b3 = new THREE.Box3(); made.forEach(c => b3.expandByObject(c.mesh)); const mid = b3.getCenter(new THREE.Vector3());
  P.camPers.fov = 24; P.camPers.updateProjectionMatrix(); P.controls.target.copy(mid);
  P.camPers.position.copy(mid).addScaledVector(new THREE.Vector3(1, .85, -1).normalize(), 58); P.controls.update(); P.render();
  const shot = P.canvas.toDataURL();
  const textures = Object.fromEntries(Object.keys(T).map(k => [k, `vn4:item/food/${k}`])); textures.particle = Object.values(textures)[0];
  return { shot, cubes: made.length, model: { parent: 'minecraft:block/block', textures, elements: json }, png: Object.fromEntries(Object.entries(T).map(([k, v]) => [k, v.url])), bbmodel: opt.bbm ? Codecs.project.compile() : null };
}
return { names: Object.keys(D), build };
})();
