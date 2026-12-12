#!/usr/bin/env python3
"""Mo hinh dung tay lan 2 (9.3.0): do trang tri, cay, canh, noi that. Toa do 0..16 (co the vuot len toi 32 theo y), mat truoc huong BAC (z nho).
Cube: (ten, tu, den, vat_lieu, xoay, bo_mat). Vat lieu la ten bang mau trong bbpal.json."""
import math

from bbgen import octa


class B:
    def __init__(s):
        s.L = []

    def add(s, n, f, t, m, r=None, sk=None):
        s.L.append((n, list(f), list(t), m, r, sk))

    def box(s, n, x0, y0, z0, x1, y1, z1, m, r=None, sk=None):
        s.add(n, [x0, y0, z0], [x1, y1, z1], m, r, sk)

    def oc(s, n, cx, cz, y0, y1, L, m, sk=None):
        s.L.extend(octa(n, cx, cz, y0, y1, L, m, sk))

    def ball(s, n, cx, cy, cz, rx, ry, rz, m, e=0.45, sk=None):
        """Qua tron: 3 hop giao nhau, vat goc."""
        if min(rx, ry, rz) < 1.1:
            s.box(n, cx - rx, cy - ry, cz - rz, cx + rx, cy + ry, cz + rz, m, None, sk)
            return
        s.box(n + "a", cx - rx, cy - ry + e, cz - rz + e, cx + rx, cy + ry - e, cz + rz - e, m, None, sk)
        s.box(n + "b", cx - rx + e, cy - ry, cz - rz + e, cx + rx - e, cy + ry, cz + rz - e, m, None, sk)
        s.box(n + "c", cx - rx + e, cy - ry + e, cz - rz, cx + rx - e, cy + ry - e, cz + rz, m, None, sk)

    def ring(s, n, cx, cz, y0, y1, L, t, m, sk=None):
        """Vanh 8 canh rong (thanh/mieng), L = rong tu mat phang den mat phang, t = day thanh."""
        a = L / 2 - t / 2
        seg = L * 0.41421 + t * 0.9
        for k, (dx, dz) in enumerate(((0, -a), (0, a))):
            s.box("%s_n%d" % (n, k), cx - seg / 2, y0, cz + dz - t / 2, cx + seg / 2, y1, cz + dz + t / 2, m, None, sk)
        for k, (dx, dz) in enumerate(((-a, 0), (a, 0))):
            s.box("%s_e%d" % (n, k), cx + dx - t / 2, y0 + 0.003, cz - seg / 2, cx + dx + t / 2, y1 - 0.003, cz + seg / 2, m, None, sk)
        d = a / math.sqrt(2)
        for k, (sx, sz, ang) in enumerate(((1, -1, -45), (-1, -1, 45), (1, 1, 45), (-1, 1, -45))):
            ccx, ccz = cx + sx * d, cz + sz * d
            s.box("%s_d%d" % (n, k), ccx - seg / 2, y0 + 0.006, ccz - t / 2, ccx + seg / 2, y1 - 0.006, ccz + t / 2, m, ("y", ang), sk)


def ghe_dai():
    b = B()
    for sx, nm in ((0, "trai"), (1, "phai")):
        x0 = 0.9 + sx * 12.4
        for z0, zn in ((4.4, "truoc"), (9.6, "sau")):
            b.box("chan_%s_%s_de" % (nm, zn), x0 - 0.2, 0, z0 - 0.2, x0 + 2.0, 1, z0 + 2.0, "gomun", None, ["up"])
            b.box("chan_%s_%s" % (nm, zn), x0, 1, z0, x0 + 1.6, 5.2, z0 + 1.6, "go", None, ["up"])
            b.box("chan_%s_%s_dau" % (nm, zn), x0 - 0.2, 5.2, z0 - 0.2, x0 + 1.8, 6.2, z0 + 1.8, "gomun", None, ["up"])
        b.box("bang_dau_" + nm, x0 + 0.1, 1.5, 6.2, x0 + 1.5, 4.5, 9.8, "canh", None, ["up", "down"])
        b.box("tam_chan_" + nm, x0 - 0.1, 6.2, 4.6, x0 + 1.7, 11.6, 11.4, "son", None, ["up", "down"])
        b.box("khung_chan_" + nm, x0 - 0.35, 10.6, 4.4, x0 + 1.95, 11.9, 11.6, "go", None, ["down"])
        b.box("dinh_vang_" + nm, x0 + 0.2, 8, 7.4, x0 + 1.4, 9.2, 8.6, "vang", None, ["up", "down"])
    b.box("rai_truoc", 2.8, 2.2, 4.9, 13.2, 3.4, 5.9, "canh", None, ["up"])
    b.box("rai_sau", 2.8, 2.2, 10.1, 13.2, 3.4, 11.1, "canh", None, ["up"])
    b.box("chan_giua_t", 7, 0, 5, 9, 1, 7, "gomun", None, ["up"])
    b.box("chan_giua_t2", 7.2, 1, 5.2, 8.8, 5.2, 6.8, "go", None, ["up"])
    b.box("chan_giua_s", 7, 0, 9, 9, 1, 11, "gomun", None, ["up"])
    b.box("chan_giua_s2", 7.2, 1, 9.2, 8.8, 5.2, 10.8, "go", None, ["up"])
    b.box("xa_ngang", 2.8, 5.2, 4.8, 13.2, 6.2, 5.8, "canh", None, ["up", "down"])
    b.box("xa_ngang_sau", 2.8, 5.2, 10.2, 13.2, 6.2, 11.2, "canh", None, ["up", "down"])
    b.box("dai_ben_truoc", 2.8, 6.2, 4.4, 13.2, 7.4, 5.6, "gomun", None, ["up", "down"])
    b.box("dai_ben_sau", 2.8, 6.2, 10.4, 13.2, 7.4, 11.6, "gomun", None, ["up", "down"])
    b.box("tam_ghe", 2.6, 7.4, 4.2, 13.4, 8.6, 11.8, "go", None, ["up"])
    b.box("tam_ghe_mat", 2.9, 8.6, 4.5, 13.1, 9.0, 11.5, "go", None, ["down"])
    b.box("vien_truoc", 2.6, 8.6, 4.2, 13.4, 9.5, 5.0, "gomun", None, ["down"])
    b.box("vien_sau", 2.6, 8.6, 11.0, 13.4, 9.5, 11.8, "gomun", None, ["down"])
    for i, x in enumerate((4.6, 7.5, 10.4)):
        b.box("hoa_van_%d" % i, x, 3.6, 4.6, x + 1.0, 5.0, 4.9, "vang", ("z", 45) if False else None, ["up", "down"])
    return b.L


def mam_ngu_qua():
    b = B()
    b.oc("de", 8, 8, 0, 0.9, 8.6, "gomun")
    b.oc("de_vien", 8, 8, 0.9, 1.4, 7.4, "go")
    b.oc("chan", 8, 8, 1.4, 3.4, 3.4, "go")
    b.oc("khuc_vang", 8, 8, 2.0, 2.6, 5.0, "vang")
    b.oc("khay", 8, 8, 3.4, 4.5, 13.6, "son")
    b.ring("vanh", 8, 8, 4.5, 5.2, 13.6, 0.9, "vang")
    b.oc("khay_mat", 8, 8, 4.5, 4.8, 11.4, "sonvang")
    b.ball("buoi", 8, 7.2, 9.2, 2.7, 2.6, 2.7, "buoi")
    b.box("buoi_cuong", 7.5, 9.7, 8.7, 8.5, 10.5, 9.7, "la")
    b.box("buoi_la", 8.4, 9.9, 8.9, 10.2, 10.3, 9.9, "la", ("z", 22.5))
    for i, (x, rot, h) in enumerate(((3.2, ("z", 22.5), 4.8), (4.6, None, 5.3), (5.9, ("z", -22.5), 4.8))):
        b.box("chuoi_%d" % i, x, 4.8, 5.4 + i * 0.55, x + 1.2, 4.8 + h, 6.8 + i * 0.55, "chuoi", rot)
        b.box("chuoi_dau_%d" % i, x + 0.2, 4.8 + h - 0.1 if rot is None else 4.8 + h - 0.6, 5.6 + i * 0.55, x + 1.0, 4.8 + h + 0.5 if rot is None else 4.8 + h - 0.1, 6.6 + i * 0.55, "gomun", rot)
    b.box("chuoi_cuong", 3.4, 5.2, 4.6, 6.0, 6.2, 5.6, "buoi")
    b.ball("cam1", 11.3, 6.3, 6.1, 1.6, 1.5, 1.6, "cam")
    b.ball("cam2", 12.3, 6.2, 9.2, 1.5, 1.4, 1.5, "cam")
    b.ball("xoai", 10.2, 6.1, 11.4, 1.5, 1.4, 1.9, "xoai")
    b.box("xoai_la", 9.6, 7.4, 11.4, 11.2, 7.8, 12.4, "la", ("z", -22.5))
    b.ball("thanhlong", 5.4, 6.1, 11.4, 1.6, 1.4, 1.9, "hong")
    b.box("tl_vay1", 3.9, 6.0, 10.8, 4.4, 7.2, 11.4, "la", ("z", -22.5))
    b.box("tl_vay2", 6.4, 7.2, 11.0, 7.0, 8.0, 11.6, "la", ("z", 22.5))
    b.ball("tao", 8.3, 5.8, 12.6, 1.3, 1.1, 1.3, "do")
    return b.L


def trong_ech():
    b = B()
    b.oc("chan", 8, 8, 0, 2.2, 10.6, "dongco")
    b.oc("chan_vien", 8, 8, 2.2, 2.7, 9.2, "dong")
    b.oc("than", 8, 8, 2.7, 5.4, 8.4, "dongco")
    b.oc("gan_giua", 8, 8, 3.7, 4.2, 8.9, "dong")
    b.oc("vai", 8, 8, 5.4, 6.0, 9.6, "dong")
    b.oc("tang", 8, 8, 6.0, 8.8, 11.6, "dongco")
    b.oc("tang_gan", 8, 8, 7.0, 7.5, 12.1, "dong")
    b.oc("mat_de", 8, 8, 8.8, 9.6, 13.8, "dong")
    b.oc("mat", 8, 8, 9.6, 10.0, 13.2, "dongco")
    b.box("mat_hoa_van", 3.5, 10.0, 3.5, 12.5, 10.3, 12.5, "mattrong", None, ["down"])
    for i, (x, z) in enumerate(((4.4, 4.4), (10.4, 4.4), (4.4, 10.4), (10.4, 10.4))):
        b.box("ech_than_%d" % i, x, 10.0, z, x + 1.2, 11.0, z + 1.8, "dongco")
        b.box("ech_dau_%d" % i, x + 0.15, 10.9, z + 0.1, x + 1.05, 11.5, z + 0.9, "dong")
    for i, (x0, z0, x1, z1) in enumerate(((13.6, 7, 14.8, 9), (1.2, 7, 2.4, 9))):
        b.box("quai_%d" % i, x0, 6.2, z0, x1, 8.6, z1, "dong")
    for i, (x0, z0, x1, z1) in enumerate(((7, 1.2, 9, 2.4), (7, 13.6, 9, 14.8))):
        b.box("quai_b%d" % i, x0, 6.2, z0, x1, 8.6, z1, "dong")
    return b.L


def tho_ngoc():
    b = B()
    b.oc("de", 8, 8, 0, 1.0, 11.6, "gomun")
    b.oc("de2", 8, 8, 1.0, 1.7, 10.0, "go")
    b.ball("than", 8, 4.6, 8.6, 2.7, 2.5, 2.9, "ngoc", 0.6)
    b.ball("dui_t", 5.6, 3.6, 9.0, 1.4, 1.7, 2.3, "ngoc")
    b.ball("dui_p", 10.4, 3.6, 9.0, 1.4, 1.7, 2.3, "ngoc")
    b.ball("dau", 8, 8.0, 6.4, 2.1, 1.9, 1.9, "ngoc", 0.5)
    b.box("tai_t", 6.5, 9.7, 6.3, 7.5, 14.6, 7.5, "ngoc", ("x", -22.5))
    b.box("tai_p", 8.5, 9.7, 6.3, 9.5, 14.6, 7.5, "ngoc", ("x", -22.5))
    b.box("tai_trong_t", 6.75, 10.2, 6.1, 7.25, 14.0, 6.35, "hong", ("x", -22.5))
    b.box("tai_trong_p", 8.75, 10.2, 6.1, 9.25, 14.0, 6.35, "hong", ("x", -22.5))
    b.box("chan_t", 6.4, 1.7, 5.4, 7.6, 4.2, 6.6, "ngoc")
    b.box("chan_p", 8.4, 1.7, 5.4, 9.6, 4.2, 6.6, "ngoc")
    b.ball("duoi", 8, 3.9, 11.6, 1.1, 1.1, 1.1, "trang")
    b.box("mat_t", 6.75, 8.2, 4.4, 7.35, 8.9, 4.5, "den")
    b.box("mat_p", 8.65, 8.2, 4.4, 9.25, 8.9, 4.5, "den")
    b.box("mui", 7.65, 7.4, 4.3, 8.35, 7.9, 4.5, "hong")
    b.box("rau_t", 5.6, 7.1, 4.3, 7.0, 7.3, 4.45, "trang")
    b.box("rau_p", 9.0, 7.1, 4.3, 10.4, 7.3, 4.45, "trang")
    return b.L


def ro_tre():
    b = B()
    b.oc("de", 8, 8, 0, 1.0, 7.0, "tre")
    b.oc("than1", 8, 8, 1.0, 4.2, 9.2, "tresan")
    b.oc("dai1", 8, 8, 4.2, 4.8, 10.0, "tre")
    b.oc("than2", 8, 8, 4.8, 7.4, 11.0, "tresan")
    b.ring("mieng", 8, 8, 7.4, 8.8, 12.0, 1.0, "tre")
    b.ring("mieng_ngoai", 8, 8, 7.4, 8.0, 12.6, 0.4, "trekho")
    b.box("quai_t1", 2.4, 8.8, 7.2, 3.4, 13.8, 8.8, "tre")
    b.box("quai_p1", 12.6, 8.8, 7.2, 13.6, 13.8, 8.8, "tre")
    b.box("quai_ngang", 2.4, 13.8, 7.2, 13.6, 14.9, 8.8, "tre")
    b.box("buoc_t", 2.2, 9.6, 7.0, 3.6, 10.4, 9.0, "la")
    b.box("buoc_p", 12.4, 9.6, 7.0, 13.8, 10.4, 9.0, "la")
    b.box("nut_t", 2.3, 12.4, 7.0, 3.5, 13.2, 9.0, "dat")
    b.box("nut_p", 12.5, 12.4, 7.0, 13.7, 13.2, 9.0, "dat")
    b.box("dat_trong", 4, 7.2, 4, 12, 7.5, 12, "dattoi", None, ["down"])
    b.ball("rau1", 6.0, 9.4, 6.5, 1.8, 1.9, 1.5, "la")
    b.ball("rau2", 9.6, 9.0, 9.2, 1.7, 1.6, 1.5, "buoi")
    b.box("ca_rot", 9.6, 7.5, 5.4, 10.8, 10.6, 6.6, "cam", ("z", 22.5))
    b.box("ca_rot_la", 10.2, 10.5, 5.6, 11.2, 11.8, 6.4, "la", ("z", 22.5))
    b.box("ot", 6.2, 7.5, 10.2, 7.0, 9.4, 11.0, "son", ("x", 22.5))
    return b.L


def den_dau(lit):
    b = B()
    b.oc("de", 8, 8, 0, 1.2, 8.6, "dong")
    b.oc("de2", 8, 8, 1.2, 1.9, 7.0, "vang")
    b.box("chan", 7.1, 1.9, 7.1, 8.9, 3.6, 8.9, "dong")
    b.oc("be_dau", 8, 8, 3.6, 4.4, 7.2, "dong")
    b.ball("binh_dau", 8, 6.2, 8, 3.4, 2.1, 3.4, "kinh", 0.8)
    b.box("dau_trong", 5.3, 5.2, 5.3, 10.7, 6.0, 10.7, "xoai", None, ["down"]) if False else None
    b.oc("co_dau", 8, 8, 8.2, 9.2, 5.0, "dong")
    b.box("bac", 7.4, 9.2, 7.4, 8.6, 9.8, 8.6, "den")
    b.box("nut_vang", 9.2, 8.6, 7.2, 10.6, 9.4, 8.8, "vang")
    for i, (x, z) in enumerate(((5.4, 5.4), (9.8, 5.4), (5.4, 9.8), (9.8, 9.8))):
        b.box("khung_%d" % i, x, 9.2, z, x + 0.8, 14.4, z + 0.8, "dong")
    b.oc("nap", 8, 8, 14.4, 15.2, 6.8, "dong")
    b.oc("nap2", 8, 8, 15.2, 15.8, 4.2, "vang")
    b.box("quai", 7.2, 15.8, 7.4, 8.8, 16.0, 8.6, "dong")
    if lit:
        b.box("lua1", 7.3, 9.8, 7.3, 8.7, 12.6, 8.7, "lua")
        b.box("lua2", 7.6, 12.6, 7.6, 8.4, 13.6, 8.4, "lua")
    return b.L


def am_chen():
    b = B()
    b.box("khay", 0.8, 0, 2.6, 15.2, 1.0, 13.4, "son", None, ["up"])
    b.box("khay_vang", 1.2, 1.0, 3.0, 14.8, 1.5, 13.0, "sonvang", None, ["down"])
    b.ball("am_than", 5.4, 3.6, 8.2, 3.0, 2.2, 3.0, "gom", 0.6)
    b.box("am_chan", 3.9, 1.5, 6.7, 6.9, 2.0, 9.7, "xanh")
    b.box("am_nap", 4.3, 5.7, 7.1, 6.5, 6.4, 9.3, "gom")
    b.box("am_nut", 4.9, 6.4, 7.7, 5.9, 7.4, 8.7, "xanh")
    b.box("voi_goc", 8.2, 2.4, 7.6, 9.2, 4.2, 8.8, "gom")
    b.box("voi_ngon", 9.0, 3.6, 7.8, 10.2, 5.4, 8.6, "gom", ("z", 22.5))
    b.box("tay_tren", 1.6, 4.6, 7.6, 3.4, 5.4, 8.8, "gom")
    b.box("tay_giua", 1.2, 2.6, 7.6, 2.2, 5.4, 8.8, "gom")
    b.box("tay_duoi", 1.6, 2.2, 7.6, 3.4, 3.0, 8.8, "gom")
    b.box("dai_xanh", 2.6, 3.7, 5.4, 8.2, 4.2, 11.0, "xanh", None, ["up", "down"])
    for i, (x, z) in enumerate(((10.6, 4.4), (12.2, 8.2), (10.6, 11.4))):
        b.oc("chen_%d" % i, x + 1.2, z, 1.5, 3.3, 2.6, "gom")
        b.oc("chen_vien_%d" % i, x + 1.2, z, 3.3, 3.7, 2.8, "xanh")
        b.oc("chen_tra_%d" % i, x + 1.2, z, 3.5, 3.6, 2.0, "vang")
    return b.L



def ban_go():
    b = B()
    for i, (x, z) in enumerate(((0.8, 0.8), (12.2, 0.8), (0.8, 12.2), (12.2, 12.2))):
        b.box("chan_de_%d" % i, x - 0.2, 0, z - 0.2, x + 3.2, 0.9, z + 3.2, "gomun", None, ["up"])
        b.box("chan_%d" % i, x + 0.2, 0.9, z + 0.2, x + 2.8, 5.0, z + 2.8, "go", None, ["up"])
        b.box("chan_eo_%d" % i, x + 0.5, 5.0, z + 0.5, x + 2.5, 8.8, z + 2.5, "go", None, ["up"])
        b.box("chan_vong_%d" % i, x, 8.8, z, x + 3, 9.7, z + 3, "vang", None, ["up", "down"])
        b.box("chan_tren_%d" % i, x, 9.7, z, x + 3, 12.2, z + 3, "gomun", None, ["up"])
    b.box("giang_truoc", 3.6, 3.4, 1.6, 12.4, 4.6, 2.6, "canh", None, ["up"])
    b.box("giang_sau", 3.6, 3.4, 13.4, 12.4, 4.6, 14.4, "canh", None, ["up"])
    b.box("giang_trai", 1.6, 3.4, 3.6, 2.6, 4.6, 12.4, "canh", None, ["up"])
    b.box("giang_phai", 13.4, 3.4, 3.6, 14.4, 4.6, 12.4, "canh", None, ["up"])
    b.box("dai_truoc", 3.0, 9.4, 1.0, 13.0, 12.0, 2.2, "canh", None, ["up"])
    b.box("dai_sau", 3.0, 9.4, 13.8, 13.0, 12.0, 15.0, "canh", None, ["up"])
    b.box("dai_trai", 1.0, 9.4, 3.0, 2.2, 12.0, 13.0, "canh", None, ["up"])
    b.box("dai_phai", 13.8, 9.4, 3.0, 15.0, 12.0, 13.0, "canh", None, ["up"])
    b.box("nut_ngan", 7.2, 10.2, 0.6, 8.8, 11.4, 1.0, "vang")
    b.box("mat_duoi", 0.2, 12.0, 0.2, 15.8, 12.8, 15.8, "gomun", None, ["up"])
    b.box("mat_day", 0.6, 12.8, 0.6, 15.4, 13.6, 15.4, "go", None, ["up"])
    b.box("mat_vien", 0.0, 13.6, 0.0, 16.0, 14.2, 16.0, "go", None, ["down"])
    b.box("khan_ban", 1.6, 14.2, 1.6, 14.4, 14.5, 14.4, "sonvang", None, ["down"])
    for i, (x, z) in enumerate(((0.2, 0.2), (14.4, 0.2), (0.2, 14.4), (14.4, 14.4))):
        b.box("goc_vang_%d" % i, x, 13.3, z, x + 1.4, 14.5, z + 1.4, "vang", None, ["down"])
    return b.L


def ban_tre():
    b = B()
    for i, (x, z) in enumerate(((1.0, 1.0), (12.4, 1.0), (1.0, 12.4), (12.4, 12.4))):
        b.box("chan_%d" % i, x, 0, z, x + 2.6, 12.6, z + 2.6, "tre", None, ["up"])
        b.box("mat_1_%d" % i, x - 0.25, 3.4, z - 0.25, x + 2.85, 4.4, z + 2.85, "trekho", None, ["up"])
        b.box("mat_2_%d" % i, x - 0.25, 8.4, z - 0.25, x + 2.85, 9.4, z + 2.85, "trekho", None, ["up"])
    b.box("giang_truoc", 3.6, 4.6, 1.6, 12.4, 6.0, 2.8, "tre", None, ["up"])
    b.box("giang_sau", 3.6, 4.6, 13.2, 12.4, 6.0, 14.4, "tre", None, ["up"])
    b.box("giang_trai", 1.6, 4.6, 3.6, 2.8, 6.0, 12.4, "tre", None, ["up"])
    b.box("giang_phai", 13.2, 4.6, 3.6, 14.4, 6.0, 12.4, "tre", None, ["up"])
    b.box("dai_truoc", 0.4, 12.2, 0.4, 15.6, 13.4, 1.6, "tre", None, ["up"])
    b.box("dai_sau", 0.4, 12.2, 14.4, 15.6, 13.4, 15.6, "tre", None, ["up"])
    b.box("dai_trai", 0.4, 12.2, 1.6, 1.6, 13.4, 14.4, "tre", None, ["up"])
    b.box("dai_phai", 14.4, 12.2, 1.6, 15.6, 13.4, 14.4, "tre", None, ["up"])
    for i in range(5):
        x = 1.6 + i * 2.55
        b.box("nan_%d" % i, x, 12.6, 1.6, x + 2.35, 14.0, 14.4, "trekho", None, ["down"])
    b.box("day_buoc_1", 1.2, 14.0, 4.2, 14.8, 14.3, 5.0, "la", None, ["down"])
    b.box("day_buoc_2", 1.2, 14.0, 11.0, 14.8, 14.3, 11.8, "la", None, ["down"])
    return b.L


def phan_go():
    b = B()
    for i, (x, z) in enumerate(((0.6, 0.6), (13.2, 0.6), (0.6, 13.2), (13.2, 13.2))):
        b.box("chan_%d" % i, x, 0, z, x + 2.2, 3.0, z + 2.2, "gomun", None, ["up"])
        b.box("chan_tren_%d" % i, x - 0.2, 3.0, z - 0.2, x + 2.4, 3.8, z + 2.4, "go", None, ["up"])
    b.box("thanh_truoc", 0.2, 3.8, 0.2, 15.8, 6.4, 1.6, "canh", None, ["up"])
    b.box("thanh_sau", 0.2, 3.8, 14.4, 15.8, 6.4, 15.8, "canh", None, ["up"])
    b.box("thanh_trai", 0.2, 3.8, 1.6, 1.6, 6.4, 14.4, "canh", None, ["up"])
    b.box("thanh_phai", 14.4, 3.8, 1.6, 15.8, 6.4, 14.4, "canh", None, ["up"])
    b.box("vien_truoc", 0.0, 6.4, 0.0, 16.0, 7.2, 1.8, "go", None, ["down"])
    b.box("vien_sau", 0.0, 6.4, 14.2, 16.0, 7.2, 16.0, "go", None, ["down"])
    b.box("vien_trai", 0.0, 6.4, 1.8, 1.8, 7.2, 14.2, "go", None, ["down"])
    b.box("vien_phai", 14.2, 6.4, 1.8, 16.0, 7.2, 14.2, "go", None, ["down"])
    b.box("van_ke", 1.8, 5.8, 1.8, 14.2, 6.6, 14.2, "gomun", None, ["down"])
    b.box("chieu", 2.2, 6.6, 2.2, 13.8, 7.0, 13.8, "chieu", None, ["down"])
    b.box("chieu_vien_t", 2.0, 6.6, 2.0, 14.0, 7.2, 2.5, "kem", None, ["down"])
    b.box("chieu_vien_s", 2.0, 6.6, 13.5, 14.0, 7.2, 14.0, "kem", None, ["down"])
    b.ball("goi", 4.4, 8.3, 11.4, 2.4, 1.2, 1.6, "vai", 0.4)
    b.box("goi_dau", 1.8, 7.7, 10.9, 2.3, 8.9, 11.9, "vang")
    b.box("goi_dau_2", 6.5, 7.7, 10.9, 7.0, 8.9, 11.9, "vang")
    return b.L


def choung_tre():
    b = B()
    for i, (x, z) in enumerate(((0.6, 0.6), (13.4, 0.6), (0.6, 13.4), (13.4, 13.4))):
        b.box("chan_%d" % i, x, 0, z, x + 2.0, 6.4, z + 2.0, "tre", None, ["up"])
        b.box("mat_%d" % i, x - 0.2, 2.6, z - 0.2, x + 2.2, 3.4, z + 2.2, "trekho", None, ["up"])
    b.box("giang_truoc", 2.6, 2.8, 1.0, 13.4, 3.8, 2.0, "tre", None, ["up"])
    b.box("giang_sau", 2.6, 2.8, 14.0, 13.4, 3.8, 15.0, "tre", None, ["up"])
    b.box("giang_trai", 1.0, 2.8, 2.6, 2.0, 3.8, 13.4, "tre", None, ["up"])
    b.box("giang_phai", 14.0, 2.8, 2.6, 15.0, 3.8, 13.4, "tre", None, ["up"])
    b.box("dai_truoc", 0.2, 6.2, 0.2, 15.8, 7.6, 1.6, "tre", None, ["up"])
    b.box("dai_sau", 0.2, 6.2, 14.4, 15.8, 7.6, 15.8, "tre", None, ["up"])
    b.box("dai_trai", 0.2, 6.2, 1.6, 1.6, 7.6, 14.4, "tre", None, ["up"])
    b.box("dai_phai", 14.4, 6.2, 1.6, 15.8, 7.6, 14.4, "tre", None, ["up"])
    for i in range(7):
        z = 1.6 + i * 1.8
        b.box("nan_%d" % i, 1.6, 7.0, z, 14.4, 8.2, z + 1.4, "trekho", None, ["down"])
    b.box("buoc_t", 1.4, 8.2, 3.4, 14.6, 8.5, 4.0, "la", None, ["down"])
    b.box("buoc_s", 1.4, 8.2, 11.8, 14.6, 8.5, 12.4, "la", None, ["down"])
    b.box("dau_chong", 0.2, 7.6, 0.2, 15.8, 9.8, 1.0, "tre", None, ["up"])
    return b.L


def tu_go():
    b = B()
    for i, (x, z) in enumerate(((1.2, 2.4), (12.0, 2.4), (1.2, 11.6), (12.0, 11.6))):
        b.box("chan_%d" % i, x, 0, z, x + 2.8, 1.8, z + 2.0, "gomun", None, ["up"])
    b.box("de_tu", 0.4, 1.8, 1.8, 15.6, 3.0, 14.2, "gomun", None, ["up"])
    b.box("than_tu", 1.0, 3.0, 2.4, 15.0, 13.4, 13.6, "go", None, ["up", "down", "north"])
    b.box("khung_tren", 1.0, 11.8, 2.0, 15.0, 13.4, 2.4, "gomun")
    b.box("khung_duoi", 1.0, 3.0, 2.0, 15.0, 4.2, 2.4, "gomun")
    b.box("khung_trai", 1.0, 3.0, 2.0, 2.2, 13.4, 2.4, "gomun")
    b.box("khung_phai", 13.8, 3.0, 2.0, 15.0, 13.4, 2.4, "gomun")
    b.box("khung_giua", 7.6, 3.0, 1.9, 8.4, 13.4, 2.4, "gomun")
    b.box("canh_trai", 2.2, 4.2, 2.1, 7.6, 11.8, 2.5, "canh")
    b.box("canh_phai", 8.4, 4.2, 2.1, 13.8, 11.8, 2.5, "canh")
    b.box("ban_trai", 3.2, 5.2, 1.8, 6.6, 10.8, 2.2, "go")
    b.box("ban_phai", 9.4, 5.2, 1.8, 12.8, 10.8, 2.2, "go")
    b.box("hoa_trai", 4.2, 7.0, 1.6, 5.6, 9.0, 2.0, "sonvang")
    b.box("hoa_phai", 10.4, 7.0, 1.6, 11.8, 9.0, 2.0, "sonvang")
    b.box("tay_trai", 6.4, 7.0, 1.4, 7.2, 8.8, 2.0, "vang")
    b.box("tay_phai", 8.8, 7.0, 1.4, 9.6, 8.8, 2.0, "vang")
    b.box("ban_le_t1", 1.2, 5.0, 1.8, 2.0, 5.8, 2.1, "vang")
    b.box("ban_le_t2", 1.2, 10.0, 1.8, 2.0, 10.8, 2.1, "vang")
    b.box("ban_le_p1", 14.0, 5.0, 1.8, 14.8, 5.8, 2.1, "vang")
    b.box("ban_le_p2", 14.0, 10.0, 1.8, 14.8, 10.8, 2.1, "vang")
    b.box("gờ_tren_1".replace("ờ", "o"), 0.4, 13.4, 1.6, 15.6, 14.4, 14.4, "go", None, ["down"])
    b.box("gờ_tren_2".replace("ờ", "o"), 0.0, 14.4, 1.2, 16.0, 15.4, 14.8, "gomun", None, ["down"])
    b.box("dinh_tu", 1.6, 15.4, 2.2, 14.4, 16.0, 13.8, "go", None, ["down"])
    return b.L


def tu_thap():
    b = B()
    for i, (x, z) in enumerate(((1.0, 2.0), (12.6, 2.0), (1.0, 11.0), (12.6, 11.0))):
        b.box("chan_%d" % i, x, 0, z, x + 2.4, 2.0, z + 3.0, "gomun", None, ["up"])
        b.box("chan_dau_%d" % i, x - 0.2, 2.0, z - 0.2, x + 2.6, 2.8, z + 3.2, "go", None, ["up"])
    b.box("be", 0.6, 2.8, 1.4, 15.4, 3.6, 14.6, "canh", None, ["up"])
    b.box("than", 1.0, 3.6, 2.0, 15.0, 9.4, 14.0, "go", None, ["up", "down", "north"])
    b.box("khung_ngan_1", 1.0, 3.6, 1.9, 15.0, 4.2, 2.3, "gomun")
    b.box("khung_ngan_2", 1.0, 6.2, 1.9, 15.0, 6.8, 2.3, "gomun")
    b.box("khung_ngan_3", 1.0, 8.8, 1.9, 15.0, 9.4, 2.3, "gomun")
    b.box("khung_t", 1.0, 3.6, 1.9, 1.8, 9.4, 2.3, "gomun")
    b.box("khung_p", 14.2, 3.6, 1.9, 15.0, 9.4, 2.3, "gomun")
    b.box("khung_g", 7.6, 3.6, 1.9, 8.4, 9.4, 2.3, "gomun")
    b.box("hoc_1", 1.8, 4.2, 2.0, 7.6, 6.2, 2.4, "canh")
    b.box("hoc_2", 8.4, 4.2, 2.0, 14.2, 6.2, 2.4, "canh")
    b.box("hoc_3", 1.8, 6.8, 2.0, 7.6, 8.8, 2.4, "canh")
    b.box("hoc_4", 8.4, 6.8, 2.0, 14.2, 8.8, 2.4, "canh")
    b.box("hoa_1", 3.4, 4.8, 1.7, 6.0, 5.6, 2.0, "sonvang")
    b.box("hoa_2", 10.0, 4.8, 1.7, 12.6, 5.6, 2.0, "sonvang")
    b.box("hoa_3", 3.4, 7.4, 1.7, 6.0, 8.2, 2.0, "sonvang")
    b.box("hoa_4", 10.0, 7.4, 1.7, 12.6, 8.2, 2.0, "sonvang")
    b.box("khoa_1", 4.2, 5.0, 1.4, 5.2, 5.4, 1.8, "vang")
    b.box("khoa_2", 10.8, 5.0, 1.4, 11.8, 5.4, 1.8, "vang")
    b.box("khoa_3", 4.2, 7.6, 1.4, 5.2, 8.0, 1.8, "vang")
    b.box("khoa_4", 10.8, 7.6, 1.4, 11.8, 8.0, 1.8, "vang")
    b.box("mat_duoi", 0.2, 9.4, 1.2, 15.8, 10.2, 14.8, "gomun", None, ["up"])
    b.box("mat_tren", 0.0, 10.2, 1.0, 16.0, 11.0, 15.0, "go", None, ["down"])
    b.box("lot_tren", 2.0, 11.0, 3.0, 14.0, 11.2, 13.0, "sonvang", None, ["down"])
    return b.L


def bo_ban_ghe():
    b = B()
    for i, (x, z) in enumerate(((2.8, 1.4), (11.4, 1.4), (2.8, 5.6), (11.4, 5.6))):
        b.box("ban_chan_%d" % i, x, 0, z, x + 1.8, 7.0, z + 1.8, "go", None, ["up"])
    b.box("ban_giang_t", 2.2, 3.2, 3.0, 4.2, 4.2, 5.8, "canh", None, ["up"])
    b.box("ban_giang_s", 11.8, 3.2, 3.0, 13.8, 4.2, 5.8, "canh", None, ["up"])
    b.box("ban_dai_t", 4.4, 6.0, 1.6, 11.6, 7.2, 3.0, "gomun", None, ["up", "down"])
    b.box("ban_dai_s", 4.4, 6.0, 6.0, 11.6, 7.2, 7.4, "gomun", None, ["up", "down"])
    b.box("ban_mat_duoi", 1.4, 7.0, 0.6, 14.6, 8.0, 8.4, "go", None, ["up"])
    b.box("ban_mat", 1.0, 8.0, 0.2, 15.0, 8.8, 8.8, "chieu", None, ["down"])
    b.box("ban_vien", 0.6, 8.0, 0.0, 15.4, 8.4, 9.0, "go", None, ["up", "down"])
    b.box("ban_bat", 6.2, 8.8, 3.0, 9.8, 9.2, 6.0, "gom", None, ["down"])
    b.box("ban_bat_t", 6.6, 9.2, 3.4, 9.4, 10.0, 5.6, "gom", None, ["down"])
    for k, x in enumerate((1.6, 9.0)):
        for i, (dx, dz) in enumerate(((0, 0), (4.6, 0), (0, 4.4), (4.6, 4.4))):
            b.box("g%d_chan_%d" % (k, i), x + dx, 0, 9.4 + dz, x + dx + 1.2, 5.0, 9.4 + dz + 1.2, "tre", None, ["up"])
        b.box("g%d_giang" % k, x, 2.4, 9.8, x + 5.8, 3.0, 10.4, "trekho", None, ["up"])
        b.box("g%d_ngoi_d" % k, x - 0.3, 5.0, 9.1, x + 6.1, 5.8, 14.6, "go", None, ["up"])
        b.box("g%d_ngoi" % k, x - 0.5, 5.8, 8.9, x + 6.3, 6.4, 14.8, "tresan", None, ["down"])
        b.box("g%d_lung_t" % k, x, 6.4, 13.6, x + 1.2, 11.0, 14.6, "tre", None, ["down"])
        b.box("g%d_lung_p" % k, x + 4.6, 6.4, 13.6, x + 5.8, 11.0, 14.6, "tre", None, ["down"])
        b.box("g%d_thanh_tren" % k, x - 0.2, 11.0, 13.4, x + 6.0, 12.2, 14.8, "tre", None, ["down"])
        b.box("g%d_thanh_giua" % k, x + 1.2, 8.0, 13.8, x + 4.6, 8.8, 14.4, "trekho")
        b.box("g%d_thanh_giua2" % k, x + 1.2, 9.6, 13.8, x + 4.6, 10.4, 14.4, "trekho")
    return b.L


def ghe_dau_tre():
    b = B()
    for i, (x, z) in enumerate(((3.6, 3.6), (10.2, 3.6), (3.6, 10.2), (10.2, 10.2))):
        b.box("chan_%d" % i, x, 0, z, x + 2.2, 8.6, z + 2.2, "tre", None, ["up"])
        b.box("mat_%d" % i, x - 0.25, 3.0, z - 0.25, x + 2.45, 3.9, z + 2.45, "trekho", None, ["up"])
    b.box("giang_t", 5.8, 4.6, 4.2, 10.2, 5.6, 5.2, "tre", None, ["up"])
    b.box("giang_s", 5.8, 4.6, 10.8, 10.2, 5.6, 11.8, "tre", None, ["up"])
    b.box("giang_tr", 4.2, 4.6, 5.8, 5.2, 5.6, 10.2, "tre", None, ["up"])
    b.box("giang_ph", 10.8, 4.6, 5.8, 11.8, 5.6, 10.2, "tre", None, ["up"])
    b.oc("ngoi_duoi", 8, 8, 8.4, 9.2, 10.6, "tre")
    b.oc("ngoi", 8, 8, 9.2, 10.6, 11.6, "tresan")
    b.ring("ngoi_vanh", 8, 8, 10.6, 11.2, 12.0, 0.7, "tre")
    return b.L


def stem(b, n, bx, by, bz, L, th, axis, ang, m):
    """Canh/than cay: hop thang dung xoay `ang` do quanh truc, chan nam o (bx,by,bz). Tra ve toa do dau ngon."""
    a = math.radians(ang)
    c, s_ = math.cos(a), math.sin(a)
    if axis == "z":
        d = (-s_, c, 0.0)
    else:
        d = (0.0, c, s_)
    cx, cy, cz = bx + d[0] * L / 2, by + d[1] * L / 2, bz + d[2] * L / 2
    h = th / 2
    b.box(n, cx - h, cy - L / 2, cz - h, cx + h, cy + L / 2, cz + h, m, (axis, ang) if ang else None)
    return (bx + d[0] * L, by + d[1] * L, bz + d[2] * L)


def blossoms(b, cl, dot, bud, leaf=None, seed=5):
    """cl: [(x,y,z,r,mat)] moi cum = qua tron + 2 cum nho; dot: mau nhuy; bud: mau nu; leaf: mau la"""
    k = seed
    for i, (x, y, z, r, m) in enumerate(cl):
        b.ball("hoa%d" % i, x, y, z, r, r * 0.85, r * 0.92, m, 0.45)
        k = (k * 37 + 11) % 101
        sg = 1 if k % 2 else -1
        b.box("phu%da" % i, x + sg * r * 0.85, y - r * 0.55, z - r * 0.25, x + sg * r * 0.85 + 1.5, y - r * 0.55 + 1.3, z - r * 0.25 + 1.4, m)
        b.box("phu%db" % i, x - sg * r * 0.7 - 1.3, y + r * 0.15, z + r * 0.2, x - sg * r * 0.7, y + r * 0.15 + 1.2, z + r * 0.2 + 1.2, m)
        for j in range(3):
            k = (k * 37 + 11) % 101
            ox = (k % 7 - 3) / 3.0 * r * 0.55
            k = (k * 37 + 11) % 101
            oy = (k % 7 - 3) / 3.0 * r * 0.5
            b.box("nhuy%d_%d" % (i, j), x + ox - 0.3, y + oy - 0.3, z - r * 0.92 - 0.12, x + ox + 0.3, y + oy + 0.3, z - r * 0.92 + 0.05, dot, None, ["south", "down", "up", "east", "west"])
        b.box("nu%d" % i, x - 0.4, y + r * 0.85 - 0.1, z - 0.4, x + 0.4, y + r * 0.85 + 0.7, z + 0.4, bud)
        if leaf:
            b.box("la%d" % i, x + r * 0.7, y - r * 0.9, z - 0.8, x + r * 0.7 + 1.9, y - r * 0.9 + 0.4, z + 0.7, leaf, ("z", -22.5))


def pot_cay(b, body, band, rim, dec=None):
    b.oc("chan", 8, 8, 0, 1.0, 7.0, "gomun")
    b.oc("than", 8, 8, 1.0, 5.0, 10.2, body)
    b.oc("dai", 8, 8, 2.4, 3.0, 10.7, band)
    b.oc("vai_chau", 8, 8, 4.6, 5.0, 11.2, rim)
    b.ring("vanh", 8, 8, 5.0, 6.3, 12.0, 1.0, body)
    b.ring("vanh_vien", 8, 8, 6.3, 6.7, 12.0, 1.3, rim)
    b.oc("dat", 8, 8, 5.0, 5.9, 10.6, "dattoi")
    b.box("reu1", 4.2, 5.9, 4.4, 6.0, 6.2, 5.6, "la")
    b.box("reu2", 9.6, 5.9, 10.2, 11.6, 6.2, 11.4, "la")


def cay_dao():
    b = B()
    pot_cay(b, "son", "vang", "vang")
    stem(b, "than1", 8, 5.8, 8, 3.8, 2.0, "z", 0, "canh")
    stem(b, "than_trai", 8, 9.2, 8, 4.8, 1.5, "z", 22.5, "canh")
    stem(b, "than_phai", 8, 8.6, 8, 5.4, 1.4, "z", -22.5, "gomun")
    stem(b, "t_trai_a", 6.2, 13.1, 8, 3.8, 1.0, "z", -22.5, "canh")
    stem(b, "t_trai_b", 6.2, 13.1, 8, 3.2, 0.9, "z", 45, "gomun")
    stem(b, "t_phai_a", 10.2, 13.2, 8, 3.2, 0.9, "z", -45, "canh")
    stem(b, "t_phai_b", 10.2, 13.2, 8, 3.4, 0.9, "x", 22.5, "gomun")
    stem(b, "t_truoc", 8, 10.2, 8, 3.8, 1.0, "x", -22.5, "canh")
    stem(b, "t_sau", 8.2, 11.0, 8, 3.4, 0.9, "x", 22.5, "gomun")
    cl = [(7.8, 17.6, 8.0, 1.9, "hoa"), (3.8, 16.0, 8.0, 1.7, "hoa2"), (12.4, 16.2, 8.0, 1.8, "hoa"), (10.2, 17.8, 10.0, 1.6, "hoa3"),
          (8.0, 14.8, 5.6, 1.7, "hoa2"), (7.6, 13.6, 10.8, 1.5, "hoa3"), (4.6, 12.4, 8.0, 1.3, "hoa"), (11.4, 12.0, 8.0, 1.3, "hoa2")]
    blossoms(b, cl, "nhuy", "hoa3", None, 3)
    b.box("la_a", 6.2, 11.2, 6.4, 8.2, 11.6, 7.4, "la", ("z", 22.5))
    b.box("la_b", 9.4, 10.6, 6.4, 11.4, 11.0, 7.4, "la", ("z", -22.5))
    for i, (x, z) in enumerate(((5.6, 9.4), (10.4, 6.2), (7.2, 11.2))):
        b.box("canh_roi_%d" % i, x, 6.0, z, x + 0.9, 6.15, z + 0.9, "hoa2", None, ["down"])
    return b.L


def cay_mai():
    b = B()
    pot_cay(b, "gom", "xanh", "vang")
    stem(b, "than1", 8, 5.8, 8, 4.0, 1.8, "z", 0, "gomun")
    stem(b, "than_phai", 8, 9.4, 8, 5.0, 1.4, "z", -22.5, "canh")
    stem(b, "than_trai", 8, 8.8, 8, 5.6, 1.4, "z", 22.5, "gomun")
    stem(b, "t_phai_a", 10.0, 13.4, 8, 3.8, 1.0, "z", 22.5, "canh")
    stem(b, "t_phai_b", 10.0, 13.4, 8, 3.2, 0.9, "z", -45, "gomun")
    stem(b, "t_trai_a", 5.8, 13.9, 8, 3.4, 0.9, "z", 45, "canh")
    stem(b, "t_trai_b", 5.8, 13.9, 8, 3.4, 0.9, "x", -22.5, "gomun")
    stem(b, "t_truoc", 8, 10.6, 8, 3.8, 1.0, "x", -22.5, "canh")
    stem(b, "t_sau", 8, 11.2, 8, 3.6, 0.9, "x", 22.5, "gomun")
    cl = [(11.4, 17.4, 8.0, 1.8, "mai"), (3.0, 16.4, 8.0, 1.8, "mai2"), (8.0, 17.0, 6.0, 1.6, "mai3"), (6.2, 18.2, 9.4, 1.6, "mai"),
          (13.0, 15.0, 8.0, 1.5, "mai2"), (8.0, 14.8, 5.4, 1.6, "mai2"), (7.8, 14.4, 11.0, 1.5, "mai3"), (4.4, 12.4, 8.0, 1.2, "mai")]
    blossoms(b, cl, "do", "la", "la", 8)
    b.box("la_a", 6.0, 12.4, 6.4, 8.2, 12.8, 7.4, "la", ("z", 22.5))
    b.box("la_b", 9.6, 12.0, 6.4, 11.8, 12.4, 7.4, "la", ("z", -22.5))
    for i, (x, z) in enumerate(((5.6, 9.4), (10.4, 6.2), (7.2, 11.2))):
        b.box("canh_roi_%d" % i, x, 6.0, z, x + 0.9, 6.15, z + 0.9, "mai2", None, ["down"])
    return b.L


def binh_cao(body, band, mid):
    b = B()
    b.oc("de", 8, 8, 0, 0.8, 6.0, "gomun")
    b.oc("chan", 8, 8, 0.8, 1.5, 5.2, mid)
    b.oc("than_duoi", 8, 8, 1.5, 4.4, 7.6, body)
    b.oc("bung", 8, 8, 4.4, 7.6, 9.4, body)
    b.oc("dai_bung", 8, 8, 5.2, 6.0, 9.7, band)
    b.oc("vai", 8, 8, 7.6, 9.4, 7.2, body)
    b.oc("co", 8, 8, 9.4, 12.0, 3.8, body)
    b.oc("co_dai", 8, 8, 10.4, 10.9, 4.2, band)
    b.oc("mieng", 8, 8, 12.0, 12.8, 5.2, mid)
    b.box("hoa_van_t", 6.2, 5.2, 3.4, 9.8, 6.0, 3.9, "vang", None, ["up", "down", "south", "east", "west"])
    return b


def canh_dao():
    b = binh_cao("gom", "xanh", "xanh")
    stem(b, "canh1", 8, 12.4, 8, 6.4, 1.3, "z", 22.5, "canh")
    stem(b, "canh1a", 5.6, 18.2, 8, 3.6, 0.9, "z", -22.5, "gomun")
    stem(b, "canh1b", 5.6, 17.6, 8, 2.8, 0.8, "z", 45, "canh")
    stem(b, "canh2", 8, 12.4, 8, 7.0, 1.3, "z", -22.5, "gomun")
    stem(b, "canh2a", 10.8, 18.8, 8, 3.4, 0.9, "z", 22.5, "canh")
    stem(b, "canh2b", 10.8, 18.4, 8, 2.8, 0.8, "z", -45, "gomun")
    stem(b, "canh3", 8, 12.4, 8, 8.6, 1.2, "z", 0, "canh")
    stem(b, "canh4", 8, 13.4, 8, 5.4, 0.9, "x", -22.5, "gomun")
    stem(b, "canh5", 8, 14.0, 8, 5.6, 0.9, "x", 22.5, "canh")
    cl = [(4.0, 20.6, 8.0, 1.8, "hoa2"), (3.2, 18.6, 8.0, 1.3, "hoa"), (12.8, 21.0, 8.0, 1.8, "hoa"), (8.0, 22.0, 8.0, 2.0, "hoa"),
          (8.0, 18.8, 6.0, 1.6, "hoa3"), (8.0, 19.4, 10.2, 1.5, "hoa2"), (5.6, 16.0, 8.0, 1.3, "hoa3"), (11.6, 15.6, 8.0, 1.3, "hoa2"),
          (10.0, 24.0, 8.8, 1.4, "hoa3")]
    blossoms(b, cl, "nhuy", "hoa3", None, 21)
    return b.L


def canh_mai():
    b = binh_cao("gom", "xanh", "vang")
    stem(b, "canh1", 8, 12.4, 8, 6.4, 1.3, "z", -22.5, "canh")
    stem(b, "canh1a", 10.4, 18.2, 8, 3.6, 0.9, "z", 22.5, "gomun")
    stem(b, "canh1b", 10.4, 17.6, 8, 2.8, 0.8, "z", -45, "canh")
    stem(b, "canh2", 8, 12.4, 8, 7.0, 1.3, "z", 22.5, "gomun")
    stem(b, "canh2a", 5.3, 18.8, 8, 3.4, 0.9, "z", -22.5, "canh")
    stem(b, "canh2b", 5.3, 18.4, 8, 2.8, 0.8, "z", 45, "gomun")
    stem(b, "canh3", 8, 12.4, 8, 8.6, 1.2, "z", 0, "canh")
    stem(b, "canh4", 8, 13.4, 8, 5.4, 0.9, "x", -22.5, "gomun")
    stem(b, "canh5", 8, 14.0, 8, 5.6, 0.9, "x", 22.5, "canh")
    cl = [(12.0, 20.6, 8.0, 1.8, "mai"), (12.8, 18.6, 8.0, 1.3, "mai2"), (3.0, 21.0, 8.0, 1.8, "mai2"), (8.0, 22.2, 8.0, 2.0, "mai3"),
          (8.0, 18.8, 6.0, 1.6, "mai"), (8.0, 19.4, 10.2, 1.5, "mai2"), (10.4, 16.0, 8.0, 1.3, "mai3"), (4.4, 15.6, 8.0, 1.3, "mai"),
          (6.0, 24.0, 8.8, 1.4, "mai2")]
    blossoms(b, cl, "do", "la", "la", 33)
    b.box("la_a", 6.0, 16.6, 6.6, 8.2, 17.0, 7.6, "la", ("z", 22.5))
    b.box("la_b", 9.2, 17.0, 6.6, 11.4, 17.4, 7.6, "la", ("z", -22.5))
    return b.L


HAND2 = {"ghe_dai": ghe_dai(), "mam_ngu_qua": mam_ngu_qua(), "trong_ech": trong_ech(), "tho_ngoc": tho_ngoc(), "ro_tre": ro_tre(),
         "den_dau": den_dau(True), "den_dau_tat": den_dau(False), "am_chen": am_chen(), "ban_go": ban_go(), "ban_tre": ban_tre(),
         "phan_go": phan_go(), "choung_tre": choung_tre(), "tu_go": tu_go(), "tu_thap": tu_thap(), "bo_ban_ghe": bo_ban_ghe(),
         "ghe_dau_tre": ghe_dau_tre(), "cay_dao": cay_dao(), "cay_mai": cay_mai(), "canh_dao": canh_dao(), "canh_mai": canh_mai()}
