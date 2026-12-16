#!/usr/bin/env python3
"""Dot 4 nhom B: nhap mo hinh khoi (bbimport, doi chieu tong kiem) + suy ra mo hinh vat pham bang phep bien doi cu (xf4).
   python3 tools/d4import.py cui --chk "S=64 N=17 ECK=.. PCK=.." """
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbimport  # noqa: E402
import furn  # noqa: E402


def run(name, chk):
    R = os.path.join(furn.RES, "assets/%s/models" % furn.NS)
    bbimport.run(name, chk, icon=os.path.exists(os.path.join(R, "item/%s_2d.json" % name)))
    blk = json.load(open(os.path.join(R, "block/%s.json" % name), encoding="utf-8"))
    xf = json.load(open(os.path.join(HERE, "bb", name + ".xf4.json")))
    s, t = xf["s"], xf["t"]

    def fw(v):
        return [round(8 + (v[i] - 8) * s + t[i], 4) for i in range(3)]
    els = []
    for e in blk["elements"]:
        e = json.loads(json.dumps(e))
        e["from"], e["to"] = fw(e["from"]), fw(e["to"])
        if "rotation" in e:
            e["rotation"]["origin"] = fw(e["rotation"]["origin"])
        els.append(e)
    ip = os.path.join(R, "item/%s.json" % name)
    old = json.load(open(ip, encoding="utf-8"))
    item = {"parent": old.get("parent", "minecraft:block/block"), "textures": blk["textures"], "elements": els}
    for k, v in old.items():
        if k not in item:
            item[k] = v
    furn.jw(ip, item)
    print(name, "mo hinh khoi + vat pham + icon xong (s=%s)" % s)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[sys.argv.index("--chk") + 1] if "--chk" in sys.argv else None)
