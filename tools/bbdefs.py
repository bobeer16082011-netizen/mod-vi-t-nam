#!/usr/bin/env python3
"""In ra doan JS de dung mo hinh trong Blockbench bang BB4.build (xem tools/bb/bb4.js).
   python3 tools/bbdefs.py ten_mo_hinh [S]"""
import json
import sys

sys.path.insert(0, ".")
import bbpaint  # noqa: E402
import furn_hand  # noqa: E402

TOOLPAT = {"grain": "grain", "trepole": "pole", "tretam": "plank", "rope": "rope", "weave": "weave", "gloss": "gloss"}


def f(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def js(name, S=32):
    defs = furn_hand.HAND[name]
    out, used = [], set()
    for d in defs:
        r = d[4] if len(d) > 4 else None
        rr = 0
        if r and r[1]:
            ctr = [(float(d[1][i]) + float(d[2][i])) / 2 for i in range(3)]
            rr = ["xyz".index(r[0]) if isinstance(r[0], str) else r[0], f(r[1])] + [f(v) for v in ctr]
        for p in d[3].split("|"):
            used.add(p)
        out.append([d[0], [f(v) for v in d[1]], [f(v) for v in d[2]], d[3], rr])
    pal = {}
    for k in sorted(used):
        cols = ["%02x%02x%02x" % bbpaint.PAL[k][i] for i in range(4)]
        pal[k] = cols + [TOOLPAT.get(bbpaint.PAT.get(k, "plain"), "plain")]
    return "BB4.clear();BB4.build(%s,%s,%s,%d)" % (json.dumps(name), json.dumps(out, separators=(",", ":")), json.dumps(pal, separators=(",", ":")), S)


if __name__ == "__main__":
    print(js(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 32))
