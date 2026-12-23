#!/usr/bin/env python3
"""Bo cac mat trung nhau (nhap nhay) tren vong: vai vong nam lot trong hai nep, doan so le co vao 0.02,
blockstate uvlock=false. Idempotent. In ra so cap mat con trung nhau."""
import glob
import json
import math
import os

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src/main/resources/assets/vn4')
NAMES = ['vong', 'vong_xanh', 'vong_hoa', 'vong_la', 'vong_luoi']
E = 0.02


def r4(v):
    return round(v + 0.0, 4)


def dump(p, o):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        f.write('\n')


def span(e, k):
    return e['to'][k] - e['from'][k]


def fix(m):
    els = m['elements']
    if not clashes(m):
        return
    seg = [e for e in els if span(e, 0) > 3 and span(e, 1) < 1.7]
    strips = [e for e in seg if span(e, 2) <= 1.0]
    panels = [e for e in seg if span(e, 2) > 8]
    if strips and panels:
        lo = min(e['from'][2] for e in strips)
        hi = max(e['to'][2] for e in strips)
        w = min(span(e, 2) for e in strips)
        for e in panels:
            e['from'][2] = r4(lo + w - E)
            e['to'][2] = r4(hi - w + E)
    centers = []
    for c in sorted(e['from'][0] + e['to'][0] for e in seg):
        if not centers or c - centers[-1] > 3:
            centers.append(c)
    for e in seg:
        c = e['from'][0] + e['to'][0]
        n = min(range(len(centers)), key=lambda i: abs(centers[i] - c))
        if n % 2:
            for k in (1, 2):
                e['from'][k] = r4(e['from'][k] + E)
                e['to'][k] = r4(e['to'][k] - E)
    for e in els:
        if span(e, 0) <= 3 and span(e, 2) > 8:
            e['from'][2] = r4(e['from'][2] + E / 2)
            e['to'][2] = r4(e['to'][2] - E / 2)


def poly(e):
    x0, y0, x1, y1 = e['from'][0], e['from'][1], e['to'][0], e['to'][1]
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    r = e.get('rotation')
    if r and r.get('axis') == 'z' and r.get('angle'):
        a = math.radians(r['angle'])
        ox, oy = r['origin'][0], r['origin'][1]
        pts = [(ox + (x - ox) * math.cos(a) - (y - oy) * math.sin(a), oy + (x - ox) * math.sin(a) + (y - oy) * math.cos(a))
               for x, y in pts]
    return pts


def overlap(p, q):
    for poly_ in (p, q):
        for i in range(4):
            ax, ay = poly_[(i + 1) % 4][0] - poly_[i][0], poly_[(i + 1) % 4][1] - poly_[i][1]
            n = math.hypot(ax, ay) or 1.0
            nx, ny = -ay / n, ax / n
            a = [x * nx + y * ny for x, y in p]
            b = [x * nx + y * ny for x, y in q]
            if min(max(a), max(b)) - max(min(a), min(b)) < 0.05:
                return False
    return True


def clashes(m):
    els = m['elements']
    n = 0
    for i, a in enumerate(els):
        for b in els[i + 1:]:
            for k, face in (('from', 'north'), ('to', 'south')):
                if abs(a[k][2] - b[k][2]) < 0.005 and face in a['faces'] and face in b['faces'] and overlap(poly(a), poly(b)):
                    n += 1
    return n


def main():
    total = 0
    for n in NAMES:
        for p in [os.path.join(A, 'models', d, n + s + '.json') for d in ('block', 'item') for s in ('', '_pl', '_pr')]:
            if not os.path.exists(p):
                continue
            m = json.load(open(p, encoding='utf-8'))
            before = clashes(m)
            fix(m)
            after = clashes(m)
            total += after
            dump(p, m)
            if before or after:
                print(os.path.basename(os.path.dirname(p)) + '/' + os.path.basename(p), before, '->', after)
        bp = os.path.join(A, 'blockstates', n + '.json')
        bs = json.load(open(bp, encoding='utf-8'))
        for part in bs.get('multipart', []):
            part['apply']['uvlock'] = False
        for v in bs.get('variants', {}).values():
            v['uvlock'] = False
        dump(bp, bs)
    print('mat con trung:', total)


if __name__ == '__main__':
    main()
