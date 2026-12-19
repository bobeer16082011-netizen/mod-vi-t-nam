#!/usr/bin/env python3
"""Kiem tra nhap nhay mat (z-fight) tren MO HINH DA NHAP (models/block/NAME.json), chi xet cac mat co that.
Hai mat cung huong, cung mat phang (lech < 0.0199), chong len nhau (dien tich > 0.01) va cung xoay."""
import json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'vn4', 'models', 'block')
AX = {'north': (2, 0), 'south': (2, 1), 'west': (0, 0), 'east': (0, 1), 'down': (1, 0), 'up': (1, 1)}
def check(name):
    m = json.load(open(os.path.join(ROOT, name + '.json'), encoding='utf-8'))
    els = [e for e in m['elements'] if not e['name'].startswith('fire_')]
    out = []
    for i, a in enumerate(els):
        for b in els[i + 1:]:
            ra, rb = a.get('rotation'), b.get('rotation')
            if (ra is None) != (rb is None):
                continue
            if ra and (ra['axis'] != rb['axis'] or ra['angle'] != rb['angle'] or ra['origin'] != rb['origin']):
                continue
            for d, (ax, hi) in AX.items():
                if d not in a['faces'] or d not in b['faces']:
                    continue
                pa = a['to'][ax] if hi else a['from'][ax]
                pb = b['to'][ax] if hi else b['from'][ax]
                if abs(pa - pb) >= 0.0199:
                    continue
                o = [k for k in range(3) if k != ax]
                ar = 1.0
                for k in o:
                    lo = max(a['from'][k], b['from'][k]); hi_ = min(a['to'][k], b['to'][k])
                    ar *= max(0, hi_ - lo)
                if ar > 0.01:
                    out.append((a['name'], b['name'], d, round(ar, 2), round(abs(pa - pb), 4)))
    return out
if __name__ == '__main__':
    for n in sys.argv[1:]:
        r = check(n)
        print(n, 'z-fight:', len(r))
        for x in r[:20]:
            print('  ', x)
