#!/usr/bin/env python3
"""Dot 7: in JS dung lai mo hinh tu defs/pal DA CO (khong sinh lai tu mo hinh cu).
   python3 tools/d7js.py ten  -> lenh build cho Blockbench (dung BB4.SH neu vo noi soi khop)"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def build(name):
    defs = json.load(open(os.path.join(HERE, "bb", name + ".defs.json"), encoding="utf-8"))
    pal = json.load(open(os.path.join(HERE, "bb", name + ".pal.json"), encoding="utf-8"))
    return ("(function(){var P=%s;var D=%s;BB4.opt.k=3;BB4.clear();var r=BB4.build(%s,D,P,32);"
            "if(typeof r=='string')return r;return JSON.stringify(r);})()"
            % (json.dumps(pal, separators=(",", ":")), json.dumps(defs, separators=(",", ":")), json.dumps(name)))


if __name__ == "__main__":
    print(build(sys.argv[1]))
