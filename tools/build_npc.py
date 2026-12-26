#!/usr/bin/env python3
"""Doi mo hinh NPC/lan dung trong Blockbench (tools/bb/muc6/*.java, dang modded_entity) sang mo hinh vat pham
cho item_display, kem 4 khung cu dong. Chay: python3 tools/build_npc.py"""
import json
import math
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "bb", "muc6")
A = os.path.join(ROOT, "src/main/resources/assets/vn4")

PART = re.compile(r'PartDefinition (\w+) = (\w+)\.addOrReplaceChild\("(\w+)", (.*?), PartPose\.offset\(([^)]*)\)\);', re.S)
TOKEN = re.compile(r'\.texOffs\((\d+), (\d+)\)|\.mirror\((false)?\)|\.addBox\(([^)]*?), new CubeDeformation\(([^)]*)\)\)')


def floats(s):
    return [float(v.strip().rstrip("F")) for v in s.split(",")]


def parse(name):
    text = open(os.path.join(SRC, name + ".java"), encoding="utf-8").read()
    tw, th = map(int, re.search(r"LayerDefinition\.create\(meshdefinition, (\d+), (\d+)\)", text).groups())
    bones, order = {}, {"partdefinition": None}
    for var, parent, bone, body, offset in PART.findall(text):
        o = floats(offset)
        p = order[parent]
        pivot = o if p is None else [a + b for a, b in zip(bones[p]["pivot"], o)]
        cubes, uv, mirror = [], (0, 0), False
        for m in TOKEN.finditer(body):
            if m.group(1) is not None:
                uv = (int(m.group(1)), int(m.group(2)))
            elif m.group(4) is not None:
                x, y, z, w, h, d = floats(m.group(4))
                cubes.append({"at": [pivot[0] + x, pivot[1] + y, pivot[2] + z], "size": [w, h, d],
                              "grow": floats(m.group(5))[0], "uv": uv, "mirror": mirror})
            else:
                mirror = m.group(3) is None
        order[var] = bone
        bones[bone] = {"parent": p, "pivot": pivot, "cubes": cubes}
    return bones, tw, th


def block(p):
    """Toa do mo hinh thuc the (y huong xuong) -> toa do mo hinh khoi (chan o y = -16, mat quay ve bac)."""
    return [8.0 - p[0], 8.0 - p[1], 8.0 + p[2]]


def plane(axis):
    return {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[axis]


def rot(v, axis, deg, pivot):
    i, j = plane(axis)
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    out = list(v)
    a, b = v[i] - pivot[i], v[j] - pivot[j]
    out[i] = pivot[i] + a * c - b * s
    out[j] = pivot[j] + a * s + b * c
    return out


def chain(bones, bone, pose):
    """Phep bien doi cua xuong (tinh ca xuong cha): (truc, goc, tinh tien) voi p' = xoay(p quanh goc 0) + c."""
    links = []
    b = bone
    while b:
        links.append(b)
        b = bones[b]["parent"]
    axis, angle, shift = None, 0.0, [0.0, 0.0, 0.0]
    steps = []
    for b in links:  # tu con len cha
        if b in pose:
            ax, deg = pose[b][0], pose[b][1]
            if ax:
                assert axis in (None, ax), (bone, b)
                axis = ax
                deg = deg if ax == "z" else -deg
                angle += deg
                steps.append((deg, block(bones[b]["pivot"])))
            if len(pose[b]) > 2:  # tinh tien theo truc dung (don vi mo hinh thuc the, duong = xuong duoi)
                shift[1] -= pose[b][2]
    probe = [0.0, 0.0, 0.0]
    for deg, pivot in steps:
        probe = rot(probe, axis, deg, pivot)
    return axis, angle, probe, shift


def faces(cube, tw, th):
    u, v = cube["uv"]
    w, h, d = (math.floor(s) for s in cube["size"])
    r = {
        "up": [u + d + w, v + d, u + d, v],
        "down": [u + d + w + w, v, u + d + w, v + d],
        "east": [u, v + d, u + d, v + d + h],
        "north": [u + d, v + d, u + d + w, v + d + h],
        "west": [u + d + w, v + d, u + d + w + d, v + d + h],
        "south": [u + d + w + d, v + d, u + d + w + d + w, v + d + h],
    }
    if cube["mirror"]:
        r["east"], r["west"] = r["west"], r["east"]
        r = {k: [f[2], f[1], f[0], f[3]] for k, f in r.items()}
    return {k: {"uv": [round(f[0] * 16 / tw, 4), round(f[1] * 16 / th, 4), round(f[2] * 16 / tw, 4),
                       round(f[3] * 16 / th, 4)], "texture": "#0"} for k, f in r.items()}


def elements(name, pose):
    bones, tw, th = parse(name)
    out = []
    for bone, data in bones.items():
        axis, angle, c, shift = chain(bones, bone, pose)
        angle = max(-45.0, min(45.0, angle))
        for cube in data["cubes"]:
            g = cube["grow"]
            x, y, z = cube["at"]
            w, h, d = cube["size"]
            a, b = block([x - g, y - g, z - g]), block([x + w + g, y + h + g, z + d + g])
            lo = [min(a[k], b[k]) + shift[k] for k in range(3)]
            hi = [max(a[k], b[k]) + shift[k] for k in range(3)]
            e = {"from": lo, "to": hi, "faces": faces(cube, tw, th)}
            if abs(angle) > 0.05:
                i, j = plane(axis)
                cs, sn = math.cos(math.radians(angle)), math.sin(math.radians(angle))
                det = 2 - 2 * cs
                origin = [8.0, 8.0, 8.0]
                origin[i] = ((1 - cs) * c[i] - sn * c[j]) / det + shift[i]
                origin[j] = (sn * c[i] + (1 - cs) * c[j]) / det + shift[j]
                e["rotation"] = {"origin": origin, "axis": axis, "angle": angle}
            else:
                e["from"] = [lo[k] + c[k] for k in range(3)]
                e["to"] = [hi[k] + c[k] for k in range(3)]
            out.append(e)
    return out


def s(f):
    return (0, 1, 0, -1)[f % 4]


def pose_odo(f):
    return {"right_arm": ("x", -35 - 9 * s(f)), "left_arm": ("x", -14), "head": ("x", 10 + 3 * s(f))}


def pose_thuong(f):
    lag = -6 * s(f - 1)
    return {"pole": ("z", 3 * s(f)), "basket_right": ("z", lag), "basket_left": ("z", lag),
            "right_arm": ("x", -24), "left_arm": ("x", -12 - 8 * s(f)), "head": ("y", 10 * s(f))}


def pose_lan(f):
    bob = -abs(s(f))
    return {"head": ("x", -12 * s(f), bob), "jaw": ("x", (2, 26, 8, 30)[f]), "body": (None, 0, bob),
            "tail": ("y", 24 * s(f)), "leg_front_right": ("x", 22 * s(f)), "leg_front_left": ("x", -22 * s(f)),
            "leg_back_right": ("x", -16 * s(f)), "leg_back_left": ("x", 16 * s(f))}


def pose_nhac(f):
    hit = f % 2
    return {"right_arm": ("x", -8 if hit else -42), "left_arm": ("x", -42 if hit else -8), "head": ("x", 5 * s(f))}


def pose_dia(f):
    return {"right_arm": ("x", -28 - 16 * s(f)), "left_arm": ("x", -10 + 8 * s(f)), "head": ("y", 14 * s(f)),
            "right_leg": ("x", 10 * s(f)), "left_leg": ("x", -10 * s(f))}


# vat pham -> (tep Blockbench, ham tu the, chieu cao mong muon trong game tinh bang khoi hoac None = dung ti le nguoi)
FIGURES = {
    "npc_odo": ("ong_do", pose_odo),
    "npc_thuong": ("ong_ban_hang", pose_thuong),
    "lan_dance": ("mua_lan", pose_lan),
    "lan_nhac": ("tay_trong", pose_nhac),
    "lan_dia": ("ong_dia", pose_dia),
}
HUMAN_SCALE = 0.9375
LION_SCALE = 1.45


def dump(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, separators=(",", ":"))
        f.write("\n")


def main():
    os.makedirs(os.path.join(A, "textures/item/npc"), exist_ok=True)
    keep = json.load(open(os.path.join(A, "models/item/npc_odo.json"))).get("display")
    for item, (src, pose) in FIGURES.items():
        frames = [elements(src, pose(f)) for f in range(4)]
        pts = [(e["from"], e["to"]) for fr in frames for e in fr]
        lo = [min(p[0][k] for p in pts) for k in range(3)]
        hi = [max(p[1][k] for p in pts) for k in range(3)]
        # thu nho quanh truc dung cho vua khoang -16..32 cua mo hinh vat pham; tam dat o giua chieu cao
        top = hi[1] + 16.0
        mid = (lo[1] + 16.0 + top) / 2
        half = max(hi[0] - 8, 8 - lo[0], hi[2] - 8, 8 - lo[2], (top - (lo[1] + 16.0)) / 2, 1.0)
        k = min(1.0, 23.5 / half)

        def fit(p):
            return [round(8 + (p[0] - 8) * k, 4), round(8 + (p[1] + 16.0 - mid) * k, 4), round(8 + (p[2] - 8) * k, 4)]

        shutil.copy(os.path.join(SRC, src + ".png"), os.path.join(A, "textures/item/npc", src + ".png"))
        tex = "vn4:item/npc/" + src
        for f, els in enumerate(frames):
            for e in els:
                e["from"], e["to"] = fit(e["from"]), fit(e["to"])
                if "rotation" in e:
                    e["rotation"]["origin"] = fit(e["rotation"]["origin"])
                    e["rotation"]["angle"] = round(e["rotation"]["angle"], 3)
            name = item if f == 0 else "%s_%d" % (item, f)
            dump(os.path.join(A, "models/item", name + ".json"),
                 {"textures": {"0": tex, "particle": tex}, "elements": els, "display": keep})
            dump(os.path.join(A, "items", name + ".json"),
                 {"model": {"type": "minecraft:model", "model": "vn4:item/" + name}})
        base = LION_SCALE if item == "lan_dance" else HUMAN_SCALE
        print("%s: scale %.4f ty %.4f (cao %.2f khoi)" % (item, base / k, mid * base / 16, top * base / 16))


if __name__ == "__main__":
    main()
