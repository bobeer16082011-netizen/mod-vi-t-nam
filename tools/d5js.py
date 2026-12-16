#!/usr/bin/env python3
"""In doan JS dung noi trong Blockbench, dang gon: vo noi dung chung (window.SH) chi dan MOT lan.
   python3 tools/d5js.py --sh            -> dinh nghia window.SH (24 khoi vo)
   python3 tools/d5js.py ten             -> build (SH.concat neu vo trung khop)"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d4gen  # noqa: E402

REF = "noi_nau_soi_banh_chung"


def sh():
    d = json.load(open(os.path.join(HERE, "bb", REF + ".defs.json"), encoding="utf-8"))[:24]
    return "(function(){BB4.SH=%s;return BB4.SH.length;})()" % json.dumps(d, separators=(",", ":"))


def build(name):
    d4gen.gen(name)
    defs = json.load(open(os.path.join(HERE, "bb", name + ".defs.json"), encoding="utf-8"))
    pal = json.load(open(os.path.join(HERE, "bb", name + ".pal.json"), encoding="utf-8"))
    ref = json.load(open(os.path.join(HERE, "bb", REF + ".defs.json"), encoding="utf-8"))[:24]
    if name.startswith("noi_nau_soi_") and defs[:24] == ref:
        D = "BB4.SH.concat(%s)" % json.dumps(defs[24:], separators=(",", ":"))
    else:
        D = json.dumps(defs, separators=(",", ":"))
    return ("(function(){var P=%s;var D=%s;BB4.opt.k=3;BB4.clear();var r=BB4.build(%s,D,P,32);"
            "if(typeof r=='string')return r;return JSON.stringify(r);})()" % (json.dumps(pal, separators=(",", ":")), D, json.dumps(name)))


if __name__ == "__main__":
    print(sh() if sys.argv[1] == "--sh" else build(sys.argv[1]))
