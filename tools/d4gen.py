#!/usr/bin/env python3
"""Dot 4 nhom A: python3 tools/d4gen.py ten  -> in doan JS dung trong Blockbench (defs sinh moi + bang mau rieng)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbdefs  # noqa: E402
import d4cfg  # noqa: E402
import d5cfg  # noqa: E402


def gen(name):
    dp = os.path.join(HERE, "bb", name + ".defs.json")
    pp = os.path.join(HERE, "bb", name + ".pal.json")
    if name.startswith("noi_"):
        d5cfg.register(name)
    if name in d4cfg.MAP:
        import d4defs
        defs, man = d4defs.build(name)
        defs = d5cfg.edit(name, defs)
        json.dump(defs, open(dp, "w"), separators=(",", ":"))
        json.dump(man, open(os.path.join(HERE, "bb", name + ".decals.json"), "w"))
        an = d4cfg.ANIM.get(name)
        if an:
            json.dump(an, open(os.path.join(HERE, "bb", name + ".anim.json"), "w"), separators=(",", ":"))
    else:
        bbdefs.gen(name, fresh=True)
    defs = json.load(open(dp, encoding="utf-8"))
    for d in defs:
        for pre, mat in d4cfg.REMAP.get(name, []):
            if (d[0] == pre) or (pre.endswith('*') and d[0].startswith(pre[:-1])):
                d[3] = mat
        fx = d4cfg.FIX.get(name, {}).get(d[0])
        if fx:
            d[1], d[2] = list(fx[0]), list(fx[1])
        sk = d4cfg.SKIP.get(name, {}).get(d[0])
        if sk:
            d[:] = d[:5] + [sk]
    pal = {}
    cfg = d4cfg.PAL[name]
    for d in defs:
        for k in d[3].split("|"):
            assert k in cfg, (name, k)
            pal[k] = cfg[k]
    json.dump(defs, open(dp, "w"), separators=(",", ":"))
    json.dump(pal, open(pp, "w"), separators=(",", ":"))
    return ("(function(){var P=%s;var D=%s;BB4.opt.k=3;BB4.clear();var r=BB4.build(%s,D,P,32);"
            "if(typeof r=='string')return r;return JSON.stringify(r);})()"
            % (json.dumps(pal, separators=(",", ":")), json.dumps(defs, separators=(",", ":")), json.dumps(name)))


if __name__ == "__main__":
    print(gen(sys.argv[1]))
