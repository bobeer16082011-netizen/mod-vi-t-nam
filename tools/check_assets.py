#!/usr/bin/env python3
"""Kiem tra tai nguyen: blockstate -> mo hinh -> texture, item -> mo hinh, JSON hop le. Thoat 1 neu co loi."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "src/main/resources/assets/vn4")
errs = []


def load(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errs.append(f"JSON loi {p}: {e}")
        return None


def model_path(ref):
    ns, _, n = ref.partition(":")
    if ns == "minecraft":
        return None
    return os.path.join(A, "models", n + ".json")


def tex_path(ref):
    ns, _, n = ref.partition(":")
    if ns == "minecraft":
        return None
    return os.path.join(A, "textures", n + ".png")


def check_model(ref, seen=None):
    p = model_path(ref)
    if p is None:
        return {}
    if not os.path.exists(p):
        errs.append(f"thieu mo hinh {ref}")
        return {}
    m = load(p)
    if m is None:
        return {}
    texs = dict(m.get("textures", {}))
    if "parent" in m:
        texs = {**check_model(m["parent"]), **texs}
    for k, v in m.get("textures", {}).items():
        if not v.startswith("#"):
            tp = tex_path(v)
            if tp and not os.path.exists(tp):
                errs.append(f"thieu texture {v} (mo hinh {ref})")
    kinds = {v.split(":")[-1].split("/")[0] for v in texs.values() if not v.startswith("#")}
    if ref.split(":")[-1].startswith("item/") and {"block", "item"} <= kinds:
        errs.append(f"tron atlas block/ va item/ trong mo hinh {ref}")
    for e in m.get("elements", []):
        if not e.get("faces"):
            errs.append(f"khoi khong co mat nao (ca mo hinh se tim-den) {ref}")
        for fn, f in e.get("faces", {}).items():
            t = f.get("texture", "")
            if t.startswith("#") and t[1:] not in texs:
                errs.append(f"mat {fn} dung #{t[1:]} chua khai bao (mo hinh {ref})")
        for k in ("from", "to"):
            if any(v < -16 or v > 32 for v in e[k]):
                errs.append(f"toa do ngoai pham vi {ref}")
    return texs


for f in sorted(os.listdir(os.path.join(A, "blockstates"))):
    d = load(os.path.join(A, "blockstates", f))
    if not d:
        continue
    vs = d.get("variants", {})
    for k, v in vs.items():
        for e in (v if isinstance(v, list) else [v]):
            check_model(e["model"])
    for part in d.get("multipart", []):
        ap = part.get("apply", {})
        for e in (ap if isinstance(ap, list) else [ap]):
            check_model(e["model"])


def walk_models(node):
    if isinstance(node, dict):
        if node.get("type") == "minecraft:model" and "model" in node:
            check_model(node["model"])
        for v in node.values():
            walk_models(v)
    elif isinstance(node, list):
        for v in node:
            walk_models(v)


for f in sorted(os.listdir(os.path.join(A, "items"))):
    d = load(os.path.join(A, "items", f))
    if d:
        walk_models(d)

# moi tep mo hinh, ke ca tep chua duoc tham chieu
for root, _, files in os.walk(os.path.join(A, "models")):
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), os.path.join(A, "models"))[:-5]
        check_model("vn4:" + rel.replace(os.sep, "/"))
for e in sorted(set(errs))[:20]:
    print(e)
print("loi:", len(errs))
for e in errs[:60]:
    print(" ", e)
sys.exit(1 if errs else 0)
