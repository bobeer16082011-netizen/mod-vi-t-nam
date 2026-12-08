#!/usr/bin/env python3
"""Chuyen phan tuong tac khoi trang tri tu datapack sang Java (chay mot lan, chay lai an toan).

- Lay bang mon an (so thu tu, ten, so giay nau) tu datapack -> tools/dishes.json (Java doc ra Dishes.java).
- Xoa cac ham datapack da duoc Java thay the (cau noi jb, nau an bang thuc the, ngoi, ngu vong, den, tra, ban tho, lau).
- Sua tick/second de khong goi nhung ham da xoa.
- Sua start_<mon> de goi lenh Java /vn4 pot ... thay cho thuc the vn_pot.
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FN = os.path.join(ROOT, "src/main/resources/data/vn4/function")


def rd(rel):
    with open(os.path.join(FN, rel + ".mcfunction"), encoding="utf-8") as f:
        return f.read()


def wr(rel, text):
    path = os.path.join(FN, rel + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def exists(rel):
    return os.path.exists(os.path.join(FN, rel + ".mcfunction"))


def rm(rel):
    p = os.path.join(FN, rel + ".mcfunction")
    if os.path.exists(p):
        os.remove(p)


def dishes():
    """Doc bang mon an. Chi doc duoc khi cac ham pot/* cu con ton tai, nen ghi ra json de lan chay sau dung lai."""
    out = os.path.join(ROOT, "tools/dishes.json")
    if not exists("pot/collect"):
        assert os.path.exists(out), "thieu tools/dishes.json va pot/collect da bi xoa"
        return json.load(open(out, encoding="utf-8"))
    idx = {}
    for line in rd("pot/collect").splitlines():
        m = re.search(r"tag=vn_dish_([a-z_0-9]+)\] run scoreboard players set #pd vn4 (\d+)", line)
        if m:
            idx[m.group(1)] = int(m.group(2))
    res = []
    for did, n in sorted(idx.items(), key=lambda kv: kv[1]):
        secs = int(re.search(r"vn4pot (\d+)", rd(f"pot/begin_{did}")).group(1))
        name = re.search(r'"text":" phần ([^"]+?)\. Chúc ngon miệng!"', rd(f"pot/give_{did}")).group(1)
        res.append({"idx": n, "id": did, "name": name, "secs": secs})
    assert [d["idx"] for d in res] == list(range(1, len(res) + 1)), res
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return res


def drop_lines(rel, needles):
    t = rd(rel)
    keep, dropped = [], 0
    for line in t.split("\n"):
        if any(n in line for n in needles):
            dropped += 1
        else:
            keep.append(line)
    wr(rel, "\n".join(keep))
    return dropped


def patch_start(did, kind_pot_tag):
    """start_<mon>: bo phan tim thuc the noi, goi lenh Java."""
    rel = f"pot/start_{did}"
    if not exists(rel):
        return False
    t = rd(rel)
    if "vn4 pot check" in t:
        return True
    lines = t.split("\n")
    out = []
    for line in lines:
        if "tag=vn_pot" in line or "tag=vn_potd" in line:
            if "pot/begin_" in line:
                out.append(f'data modify storage vn4:tmp dish set value "{did}"')
                out.append("function vn4:pot/java_begin with storage vn4:tmp")
            continue                      # dong tim noi / hoi trang thai noi: Java lam
        if "#pst" in line:
            continue
        out.append(line)
    head = [f"execute store success score #ok vn4 run vn4 pot check {did}",
            "execute unless score #ok vn4 matches 1 run return 0"]
    wr(rel, "\n".join(head + out))
    return True


def main():
    ds = dishes()
    print("mon an:", len(ds))

    # 1) xoa ham cu da duoc Java thay the
    gone = []
    for d in ds:
        gone += [f"pot/begin_{d['id']}", f"pot/loop_{d['id']}", f"pot/give_{d['id']}"]
    for d in os.listdir(os.path.join(FN, "pot")):
        if d.startswith("model_"):
            gone.append("pot/" + d[:-len(".mcfunction")])
    gone += ["pot/give_dispatch", "pot/click", "pot/click_d", "pot/collect", "pot/done", "pot/second", "pot/state",
             "pot/busy", "pot/busy_ready", "pot/wait", "pot/to_dat_d", "pot/to_lau", "pot/to_lau_d", "pot/no_pick",
             "pot/start_ca_kho1",
             # ngoi, ngu vong, tra/com/tho/den/ban tho, lau
             "decor/click", "decor/click_do", "decor/sit", "decor/sit_stool", "decor/vong", "decor/occupied",
             "decor/seat_check", "decor/kill_stool_seats", "decor/orphan",
             "decor/try_top", "decor/place_top", "decor/top_ok", "decor/top_orphan", "decor/held_id", "decor/held_real",
             "decor/alt_adj",
             "lau/click", "lau/eat_p", "lau/finish",
             "altar/light", "altar/out", "altar/second", "altar/smoke"]
    for f in sorted(os.listdir(os.path.join(FN, "decor"))):
        n = f[:-len(".mcfunction")]
        if re.match(r"(ngu|use_(tea|meal|fan|study|rabbit|altar|drum|lamp)|do_|lamp_)", n):
            gone.append("decor/" + n)
    gone = sorted(set(gone))
    n = 0
    for rel in gone:
        if exists(rel):
            rm(rel)
            n += 1
    shutil.rmtree(os.path.join(FN, "jb"), ignore_errors=True)
    for d in ("lau", "altar"):
        p = os.path.join(FN, d)
        if os.path.isdir(p) and not os.listdir(p):
            os.rmdir(p)
    print("xoa", n, "ham cu + thu muc jb")

    # 2) tick / second
    t = drop_lines("tick", ["vn_incense", "tag=vn_act]", "tag=vn_ngu", "decor/ngu_quick"])
    s = drop_lines("second", ["vn_incense", "tag=vn_solid", "tag=vn_seat", "decor/ngu_tick", "tag=vn_top]",
                              "tag=vn_cooking", "# jb-orphan", "tag=vn_jb"])
    print("tick: bo", t, "dong; second: bo", s, "dong")
    # lich van dung decor/pick: bo dong goi ham pot da xoa
    drop_lines("decor/pick", ["pot/no_pick"])

    # 3) start_<mon> -> lenh Java
    wr("pot/java_begin", "$vn4 pot begin $(dish) $(n)\n")
    okc = 0
    for d in ds:
        okc += bool(patch_start(d["id"], None))
    print("start_*:", okc)

    # 4) lenh admin vong
    wr("admin/vong_skip_on", re.sub(r"^scoreboard players set #vskip vn4 \d+", "vn4 vongskip on", rd("admin/vong_skip_on"), flags=re.M))
    wr("admin/vong_skip_off", re.sub(r"^scoreboard players set #vskip vn4 \d+", "vn4 vongskip off", rd("admin/vong_skip_off"), flags=re.M))

    # 5) kiem tra tham chieu ham con thieu
    have = set()
    for root, _, files in os.walk(FN):
        for f in files:
            if f.endswith(".mcfunction"):
                have.add(os.path.relpath(os.path.join(root, f), FN)[:-len(".mcfunction")].replace(os.sep, "/"))
    missing = {}
    for rel in sorted(have):
        for line in rd(rel).split("\n"):
            for m in re.finditer(r"function vn4:([a-z0-9_/]+)", line):
                tgt = m.group(1)
                if tgt not in have:
                    missing.setdefault(tgt, []).append(rel)
    for k, v in missing.items():
        print("  THIEU ham", k, "<-", v[:3])
    print("xong; ham con lai:", len(have))


if __name__ == "__main__":
    main()
