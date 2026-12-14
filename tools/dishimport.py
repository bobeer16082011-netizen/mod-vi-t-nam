#!/usr/bin/env python3
"""Nhap mon an *_dat da dung trong Blockbench: mo hinh khoi + texture (qua bbimport, doi chieu tong kiem),
   roi suy ra mo hinh vat pham cam tay (dao phep scale cua gen_decor) va icon 2D tu mo hinh moi.
   python3 tools/dishimport.py banh_chung --chk "S=64 N=12 ECK=.. PCK=.." """
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bbimport  # noqa: E402
import furn  # noqa: E402


def run(name, chk):
    bbimport.run(name + "_dat", chk, icon=False)
    R = os.path.join(furn.RES, "assets/%s/models" % furn.NS)
    blk = json.load(open(os.path.join(R, "block/%s_dat.json" % name), encoding="utf-8"))
    xf = json.load(open(os.path.join(HERE, "bb", name + "_dat.xf.json")))
    sc, ty, tz = xf["sc"], xf["ty"], xf["tz"]

    def inv(v):
        return [round(8 + (v[0] - 8) / sc, 4), round(8 + (v[1] - 8 - ty * 16) / sc, 4), round(8 + (v[2] - 8 - tz * 16) / sc, 4)]
    els = []
    for e in blk["elements"]:
        e = json.loads(json.dumps(e))
        e["from"], e["to"] = inv(e["from"]), inv(e["to"])
        if "rotation" in e:
            e["rotation"]["origin"] = inv(e["rotation"]["origin"])
        els.append(e)
    ip = os.path.join(R, "item/%s.json" % name)
    old = json.load(open(ip, encoding="utf-8"))
    item = {"parent": old.get("parent", "minecraft:block/block"), "textures": blk["textures"], "elements": els}
    for k, v in old.items():
        if k not in item:
            item[k] = v
    furn.jw(ip, item)
    furn.icon_of(blk).save(os.path.join(furn.RES, "assets/%s/textures/item/icon/%s.png" % (furn.NS, name)))
    print(name, "mo hinh khoi + vat pham + icon xong")


if __name__ == "__main__":
    n = sys.argv[1]
    run(n, sys.argv[sys.argv.index("--chk") + 1] if "--chk" in sys.argv else None)
