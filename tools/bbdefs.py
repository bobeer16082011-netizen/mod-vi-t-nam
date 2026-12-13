#!/usr/bin/env python3
"""Tao dau vao cho Blockbench: ghi tools/bb/<ten>.defs.json + .pal.json va in doan JS (dung + tra tong kiem).
   python3 tools/bbdefs.py ten_mo_hinh"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbgen  # noqa: E402
import bbpaint  # noqa: E402
import furn_hand  # noqa: E402
import furn_pieces as P  # noqa: E402

TOOLPAT = {"grain": "grain", "trepole": "pole", "tretam": "plank", "rope": "rope", "weave": "weave", "gloss": "gloss"}


def f(v):
    v = round(float(v), 3)
    return int(v) if v == int(v) else v


def defs_of(name):
    if name in furn_hand.HAND:
        return furn_hand.HAND[name]
    if name in P.PIECES:
        return bbgen.boxes_to_defs(P.PIECES[name][1])
    for models in P.REDO.values():
        if name in models:
            return bbgen.boxes_to_defs(models[name])
    raise KeyError(name)


def pal2():
    p = os.path.join(HERE, "bbpal2.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def gen(name, fresh=False):
    """fresh=False: neu da co tools/bb/<ten>.defs.json thi dung lai (giu chinh sua tay), chi ap lai mau + chong Z-fighting."""
    import zfight
    dp = os.path.join(HERE, "bb", name + ".defs.json")
    if os.path.exists(dp) and not fresh:
        base = json.load(open(dp, encoding="utf-8"))
        fixed, left = zfight.fix(base)
        for lf in left:
            print("CANH BAO khong tu sua duoc z-fight:", lf)
        json.dump(fixed, open(dp, "w"), separators=(",", ":"))
        used = set()
        for d in fixed:
            used.update(d[3].split("|"))
        return _emit(name, fixed, used)
    out, used = [], set()
    for d in defs_of(name):
        r = d[4] if len(d) > 4 else None
        rr = 0
        if r and r[1]:
            ctr = [(float(d[1][i]) + float(d[2][i])) / 2 for i in range(3)]
            rr = ["xyz".index(r[0]) if isinstance(r[0], str) else r[0], f(r[1])] + [f(v) for v in ctr]
        used.update(d[3].split("|"))
        out.append([d[0], [f(v) for v in d[1]], [f(v) for v in d[2]], d[3], rr])
    out, _left = zfight.fix(out)
    return _emit(name, out, used)


def _emit(name, out, used):
    ov = pal2()
    pal = {}
    for k in sorted(used):
        if k in ov:
            pal[k] = ov[k]
        else:
            pal[k] = ["%02x%02x%02x" % bbpaint.PAL[k][i] for i in range(4)] + [TOOLPAT.get(bbpaint.PAT.get(k, "plain"), "plain")]
    json.dump(out, open(os.path.join(HERE, "bb", name + ".defs.json"), "w"), separators=(",", ":"))
    json.dump(pal, open(os.path.join(HERE, "bb", name + ".pal.json"), "w"), separators=(",", ":"))
    return ("(function(){var P=%s;var D=%s;BB4.clear();var r=BB4.build(%s,D,P,32);"
            "if(typeof r=='string')return r;return JSON.stringify(r)+' '+BB4.export4(%s);})()"
            % (json.dumps(pal, separators=(",", ":")), json.dumps(out, separators=(",", ":")), json.dumps(name), json.dumps(name)))


if __name__ == "__main__":
    print(gen(sys.argv[1], "--fresh" in sys.argv))
