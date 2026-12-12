#!/usr/bin/env python3
"""Xuat mo hinh dung tay thanh doan JS cho Blockbench (VN2.q): hop + UV thuc te + ten vat lieu; Blockbench tu to mau bang bo to mau
(bbpal.json) de kiem tra hinh dang/ti le. Khong chua anh PNG nen khong sai khi chep."""
import json
import sys

sys.path.insert(0, ".")
import bbgen  # noqa: E402
import furn  # noqa: E402
import furn_hand  # noqa: E402
import bbpaint  # noqa: E402

D = ["north", "east", "south", "west", "up", "down"]


def f(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def export(name):
    defs = furn_hand.HAND[name]
    seed = sum(ord(c) * (i + 1) for i, c in enumerate(name))
    els, img, S, sc = bbgen.build(defs, seed, furn.TILES)
    mat = {d[0]: d[3] for d in defs}
    out, used = [], set()
    for e in els:
        r = e.get("rotation")
        rr = 0 if not r else ["xyz".index(r["axis"]), f(r["angle"])] + [f(v) for v in r["origin"]]
        uvs = [[f(v) for v in e["faces"][d]["uv"]] if d in e["faces"] else 0 for d in D]
        m = mat[e["name"]]
        for p in m.split("|"):
            used.add(p)
        out.append([[f(v) for v in e["from"]], [f(v) for v in e["to"]], rr, uvs, m])
    pal = {k: ["%02x%02x%02x" % bbpaint.PAL[k][i] for i in range(4)] for k in sorted(used)}
    return "VN2.q(%s,%d,%s,%s)" % (json.dumps(name), S, json.dumps(out, separators=(",", ":")), json.dumps(pal, separators=(",", ":")))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        print(export(n))
