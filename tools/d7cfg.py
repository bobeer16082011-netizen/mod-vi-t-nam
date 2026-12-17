#!/usr/bin/env python3
"""Dot 7: sua defs/pal DA CO (khong sinh lai tu mo hinh cu): noi_nau them cui, noi_dat_* cui + thanh do, cui* doi mau go.
   python3 tools/d7cfg.py          -> ghi tools/bb/<ten>.defs.json / .pal.json (lay goc tu git HEAD~, chay lai duoc)"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

VO = ["4a3418", "694a26", "86643a", "a58450", "bark"]
VOD = ["352410", "4c361a", "664a28", "80613a", "bark"]
RUOT = ["b08848", "cfa662", "e6c280", "f6dc9c", "ring"]
SAT = ["363640", "4c4c58", "646472", "828294", "min"]
TREE = {"vo": VO, "vod": VOD, "ruot": RUOT}
CHAY = {"vo": ["34201a", "4c3022", "66443a", "82604e", "bark"], "vod": ["26160e", "382016", "4e3022", "664432", "bark"],
        "ruot": ["a07440", "c09458", "dcb070", "f2cc8c", "ring"]}
TAN = {"vo": ["2c2420", "3e342e", "54463c", "6e5c4e", "bark"], "vod": ["241c18", "342a24", "463a30", "5c4c40", "bark"]}


def base(name):
    """defs/pal goc: file hien tai neu da co ban sao .orig, neu khong thi lay tu git HEAD."""
    for suf in ("defs", "pal"):
        p = os.path.join(HERE, "bb", "%s.%s.json" % (name, suf))
        o = p + ".orig"
        if not os.path.exists(o):
            out = subprocess.run(["git", "show", "HEAD:tools/bb/%s.%s.json" % (name, suf)], cwd=ROOT, capture_output=True, check=True).stdout
            open(o, "wb").write(out)
    return (json.load(open(os.path.join(HERE, "bb", name + ".defs.json.orig"), encoding="utf-8")),
            json.load(open(os.path.join(HERE, "bb", name + ".pal.json.orig"), encoding="utf-8")))


def logx(nm, x0, x1, y0, z0, h, w, skip="", rot=0):
    r = [nm, [x0, y0, z0], [x1, round(y0 + h, 4), round(z0 + w, 4)], "vo|vo|vod|vo|ruot", rot]
    if skip:
        r.append(skip)
    return r


def logz(nm, x0, y0, z0, z1, w, h, skip="", rot=0):
    r = [nm, [x0, y0, z0], [round(x0 + w, 4), round(y0 + h, 4), z1], "vo|vo|vod|ruot|vo", rot]
    if skip:
        r.append(skip)
    return r


def noi_nau():
    defs, pal = base("noi_nau")
    defs = [d for d in defs if not d[0].startswith("thanden")]
    logs = [logx("vo_a", 3.0, 13.0, 0.0, 3.4, 2.4, 2.4, "d"), logx("vo_b", 3.0, 13.0, 0.0, 6.8, 2.4, 2.4, "d"),
            logx("vo_c", 3.0, 13.0, 0.0, 10.2, 2.4, 2.4, "d"),
            logz("vo_d", 4.6, 2.38, 3.2, 12.8, 2.4, 2.4), logz("vo_e", 9.0, 2.38, 3.2, 12.8, 2.4, 2.4)]
    defs = defs[:5] + logs + defs[5:]
    pal = {k: v for k, v in pal.items() if k != "thanden"}
    pal.update(TREE)
    return defs, pal


def clay(name):
    defs, pal = base(name)
    keep_tray = [d for d in defs if d[0] == "cantay32"]
    body = [d for d in defs if not d[0].startswith("cui") and d[0] != "cantay32"]
    dy = 1.6
    out = []
    for d in body:
        e = [d[0], [d[1][0], round(d[1][1] + dy, 4), d[1][2]], [d[2][0], round(d[2][1] + dy, 4), d[2][2]], d[3], d[4]]
        if isinstance(e[4], list) and e[4]:
            e[4] = [e[4][0], e[4][1], e[4][2], round(e[4][3] + dy, 4), e[4][5 - 0 - 0] if len(e[4]) > 5 else e[4][4]]
        if len(d) > 5:
            e.append(d[5])
        out.append(e)
    # chinh lai goc quay: [truc, goc, ox, oy, oz]
    for e, d in zip(out, body):
        if isinstance(d[4], list) and d[4]:
            e[4] = [d[4][0], d[4][1], d[4][2], round(d[4][3] + dy, 4), d[4][4]]
    logs = [logx("vo_a", 1.6, 14.4, 0.0, 3.6, 2.0, 2.4, "d"), logx("vo_b", 1.6, 14.4, 0.0, 6.8, 2.0, 2.4, "d"),
            logx("vo_c", 1.6, 14.4, 0.0, 10.0, 2.0, 2.4, "d")]
    bars = [["chan_a", [4.0, 1.98, -2.4], [5.2, 3.18, 18.4], "chan", 0], ["chan_b", [10.8, 1.98, -2.4], [12.0, 3.18, 18.4], "chan", 0]]
    out = logs + bars + out + keep_tray
    pal = {k: v for k, v in pal.items() if k != "cui"}
    pal.update(TREE)
    pal["chan"] = ["2e2e36", "42424c", "585864", "747482", "min"]
    return out, pal


def tree(name, tone):
    defs, pal = base(name)
    pal = dict(pal)
    for k, v in tone.items():
        pal[k] = list(v) if k not in pal or True else pal[k]
    return defs, pal


def write(name, defs, pal):
    json.dump(defs, open(os.path.join(HERE, "bb", name + ".defs.json"), "w"), separators=(",", ":"))
    json.dump(pal, open(os.path.join(HERE, "bb", name + ".pal.json"), "w"), separators=(",", ":"))


def main():
    write("noi_nau", *noi_nau())
    for n in ("noi_dat_soi", "noi_dat_xong"):
        write(n, *clay(n))
    for n, tone in (("cui", TREE), ("cui_chay", CHAY), ("cui_chay2", CHAY), ("cui_tan", TAN)):
        defs, pal = base(n)
        pal = dict(pal)
        for k, v in tone.items():
            pal[k] = v
        if n == "cui_chay2":
            pal["vo"] = ["38241c", "523428", "6e4c3c", "8a6850", "bark"]
        write(n, defs, pal)
    print("xong")


if __name__ == "__main__":
    main()
