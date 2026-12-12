#!/usr/bin/env python3
"""Mo hinh dung tay (kieu Blockbench) cho do noi that/trang tri. Toa do 0..16, mat truoc huong BAC (z nho).
Hop: (ten, tu, den, vat_lieu, xoay, bo_mat). Xem bbgen.py. Ghe tua, ban tra, binh hoa dao duoc dung trong Blockbench
(5.2.4) truoc, roi dua sang day de dua vao mod.
"""
from bbgen import octa


def _chair():
    L = []

    def add(n, f, t, m, r=None, s=None):
        L.append((n, f, t, m, r, s))

    def leg(nm, x, z):
        add(nm + "_chan", [x - 0.5, 0, z - 0.5], [x + 3.5, 1, z + 3.5], "gomun")
        add(nm + "_chan_tren", [x, 1, z], [x + 3, 7, z + 3], "go", None, ["up"])

    leg("chan_truoc_trai", 1.5, 1.5)
    leg("chan_truoc_phai", 11.5, 1.5)
    leg("chan_sau_trai", 1.5, 11.5)
    leg("chan_sau_phai", 11.5, 11.5)
    add("thanh_ngang_truoc", [4.5, 5, 2.4], [11.5, 7, 3.6], "canh", None, ["up"])
    add("thanh_ngang_sau", [4.5, 5, 12.4], [11.5, 7, 13.6], "canh", None, ["up", "south"])
    add("thanh_ngang_trai", [2.4, 5, 4.5], [3.6, 7, 11.5], "canh", None, ["up"])
    add("thanh_ngang_phai", [12.4, 5, 4.5], [13.6, 7, 11.5], "canh", None, ["up"])
    add("gia_do_truoc", [4.5, 2.2, 2.6], [11.5, 3.2, 3.4], "gomun", None, ["up", "down"])
    add("gia_do_trai", [2.6, 2.2, 4.5], [3.4, 3.2, 11.5], "gomun", None, ["up", "down"])
    add("gia_do_phai", [12.6, 2.2, 4.5], [13.4, 3.2, 11.5], "gomun", None, ["up", "down"])
    add("mat_ghe_day", [1.5, 7, 1.5], [14.5, 8.5, 14.5], "go", None, ["up"])
    add("mat_ghe_may", [3, 8.5, 3], [13, 9, 13], "may", None, ["down"])
    add("vien_truoc", [1.5, 8.5, 1.5], [14.5, 9.4, 3], "go", None, ["down"])
    add("vien_sau", [1.5, 8.5, 13], [14.5, 9.4, 14.5], "go", None, ["down"])
    add("vien_trai", [1.5, 8.5, 3], [3, 9.4, 13], "go", None, ["down"])
    add("vien_phai", [13, 8.5, 3], [14.5, 9.4, 13], "go", None, ["down"])
    add("cot_lung_trai", [2, 9.4, 12], [4, 14.8, 14], "go", None, ["down"])
    add("cot_lung_phai", [12, 9.4, 12], [14, 14.8, 14], "go", None, ["down"])
    add("dinh_cot_trai", [1.75, 14.8, 11.75], [4.25, 15.8, 14.25], "gomun", None, ["down"])
    add("dinh_cot_phai", [11.75, 14.8, 11.75], [14.25, 15.8, 14.25], "gomun", None, ["down"])
    add("thanh_lung_duoi", [4, 10, 12.5], [12, 11, 13.5], "canh", None, ["up", "down"])
    add("thanh_lung_tren", [4, 13.3, 12.25], [12, 14.8, 13.75], "go", None, ["down"])
    add("thanh_lung_cong", [6, 14.8, 12.25], [10, 15.4, 13.75], "go", None, ["down"])
    add("goc_vat_trai", [4, 13, 12.5], [5.4, 14.4, 13.5], "gomun", ("z", 45))
    add("goc_vat_phai", [10.6, 13, 12.5], [12, 14.4, 13.5], "gomun", ("z", 45))
    add("nan_lung_trai", [5.3, 11, 12.75], [6.1, 13.3, 13.25], "canh", None, ["up", "down"])
    add("nan_lung_phai", [9.9, 11, 12.75], [10.7, 13.3, 13.25], "canh", None, ["up", "down"])
    add("hoa_tiet_thoi", [6.7, 10.9, 12.3], [9.3, 13.2, 13.7], "sonvang", ("z", 45))
    add("hoa_tiet_vang", [7.6, 11.5, 12.2], [8.4, 12.3, 13.8], "vang", ("z", 45))
    return L


def _table():
    L = []

    def add(n, f, t, m, r=None, s=None):
        L.append((n, f, t, m, r, s))

    def chan(nm, x, z):
        add(nm + "_dau", [x, 5, z], [x + 2.5, 8, z + 2.5], "go", None, ["up"])
        add(nm + "_than", [x + 0.5, 2, z + 0.5], [x + 2, 5, z + 2], "gomun", None, ["up", "down"])
        add(nm + "_ban", [x, 0, z], [x + 2.5, 2, z + 2.5], "go", None, ["up"])

    chan("chan_truoc_trai", 1.5, 1.5)
    chan("chan_truoc_phai", 12, 1.5)
    chan("chan_sau_trai", 1.5, 12)
    chan("chan_sau_phai", 12, 12)
    add("dai_truoc", [4, 6, 2.4], [12, 8, 3.4], "canh", None, ["up"])
    add("dai_sau", [4, 6, 12.6], [12, 8, 13.6], "canh", None, ["up"])
    add("dai_trai", [2.4, 6, 4], [3.4, 8, 12], "canh", None, ["up"])
    add("dai_phai", [12.6, 6, 4], [13.6, 8, 12], "canh", None, ["up"])
    add("de_mat", [1, 8, 1], [15, 9.5, 15], "go", None, ["up"])
    add("vien_truoc", [0.5, 9.5, 0.5], [15.5, 10.5, 2], "go", None, ["down"])
    add("vien_sau", [0.5, 9.5, 14], [15.5, 10.5, 15.5], "go", None, ["down"])
    add("vien_trai", [0.5, 9.5, 2], [2, 10.5, 14], "go", None, ["down"])
    add("vien_phai", [14, 9.5, 2], [15.5, 10.5, 14], "go", None, ["down"])
    add("mat_son", [2, 9.5, 2], [14, 10.2, 14], "sonvang", None, ["down"])
    add("bit_goc_1", [0.25, 9.2, 0.25], [2.25, 10.7, 2.25], "vang", None, ["down"])
    add("bit_goc_2", [13.75, 9.2, 0.25], [15.75, 10.7, 2.25], "vang", None, ["down"])
    add("bit_goc_3", [0.25, 9.2, 13.75], [2.25, 10.7, 15.75], "vang", None, ["down"])
    add("bit_goc_4", [13.75, 9.2, 13.75], [15.75, 10.7, 15.75], "vang", None, ["down"])
    add("gia_duoi", [3, 2.8, 3], [13, 3.6, 13], "gomun", None, ["down"])
    return L


def _vase():
    L = []

    def add(n, f, t, m, r=None, s=None):
        L.append((n, f, t, m, r, s))

    add("de_go", [3, 0, 3], [13, 1.2, 13], "gomun", None, ["down"])
    add("de_go_vien", [3.8, 1.2, 3.8], [12.2, 1.7, 12.2], "go", None, ["down"])
    add("chan_binh", [5.5, 1.7, 5.5], [10.5, 2.7, 10.5], "gom", None, ["down"])
    add("than_duoi", [4.5, 2.7, 4.5], [11.5, 5.2, 11.5], "gom", None, ["down"])
    add("than_giua", [4, 5.2, 4], [12, 7.4, 12], "gom", None, ["down"])
    add("vai_binh", [5, 7.4, 5], [11, 8.8, 11], "gom", None, ["down"])
    add("co_binh", [6.2, 8.8, 6.2], [9.8, 10.8, 9.8], "gom", None, ["down"])
    add("vanh_vang", [5.8, 10.8, 5.8], [10.2, 11.5, 10.2], "vang", None, ["down"])
    add("canh_chinh", [7.5, 10.6, 7.5], [8.5, 15, 8.5], "canh", ("z", 22.5), ["down"])
    add("canh_phu_1", [7.5, 11.5, 7.5], [8.4, 14.6, 8.4], "canh", ("x", -22.5), ["down"])
    add("canh_phu_2", [7.5, 11.5, 7.5], [8.4, 14.2, 8.4], "canh", ("z", -45), ["down"])
    add("hoa_1", [9.4, 14.3, 7.2], [11.2, 16, 8.8], "hoa", ("z", 22.5))
    add("hoa_2", [4.8, 13.4, 7.2], [6.6, 15.1, 8.8], "hoa", ("z", -22.5))
    add("hoa_3", [6.7, 13.9, 4.6], [8.3, 15.6, 6.4], "hoa", ("x", -22.5))
    add("hoa_4", [7.2, 12.2, 10.2], [8.8, 13.9, 11.8], "hoa", ("x", 22.5))
    add("hoa_5", [5.8, 12.2, 5.6], [7.2, 13.6, 7], "hoa", ("y", 45))
    add("nhuy_1", [10, 14.9, 7.75], [10.6, 15.5, 8.25], "nhuy", ("z", 22.5))
    add("nhuy_2", [5.4, 14, 7.75], [6, 14.6, 8.25], "nhuy", ("z", -22.5))
    add("nhuy_3", [7.35, 14.5, 4.6], [7.65, 15.1, 5.2], "nhuy", ("x", -22.5))
    add("nhuy_4", [7.75, 12.5, 11.4], [8.25, 13.1, 12], "nhuy", ("x", 22.5))
    add("la_1", [8.6, 12.4, 8.1], [10.4, 12.8, 9.1], "la", ("z", 22.5))
    add("la_2", [5.8, 12.2, 8.2], [7.4, 12.6, 9.2], "la", ("z", -22.5))
    add("nu_1", [8.7, 15.2, 6.2], [9.5, 16, 7], "hoa", ("y", 45))
    return L


def _stool():
    L = []
    for i, (x, z) in enumerate(((3.5, 3.5), (10.5, 3.5), (3.5, 10.5), (10.5, 10.5))):
        L.append(("chan_%d_ban" % i, [x - 0.4, 0, z - 0.4], [x + 2.4, 1, z + 2.4], "gomun", None, None))
        L.append(("chan_%d" % i, [x, 1, z], [x + 2, 9.5, z + 2], "go", None, ["up"]))
    L += [("vanh_truoc", [5.5, 3.5, 4], [10.5, 4.7, 5], "canh", None, ["up"]),
          ("vanh_sau", [5.5, 3.5, 11], [10.5, 4.7, 12], "canh", None, ["up"]),
          ("vanh_trai", [4, 3.5, 5.5], [5, 4.7, 10.5], "canh", None, ["up"]),
          ("vanh_phai", [11, 3.5, 5.5], [12, 4.7, 10.5], "canh", None, ["up"]),
          ("dai_truoc", [5.5, 7.7, 4], [10.5, 9.5, 5], "canh", None, ["up"]),
          ("dai_sau", [5.5, 7.7, 11], [10.5, 9.5, 12], "canh", None, ["up"]),
          ("dai_trai", [4, 7.7, 5.5], [5, 9.5, 10.5], "canh", None, ["up"]),
          ("dai_phai", [11, 7.7, 5.5], [12, 9.5, 10.5], "canh", None, ["up"]),
          ("mat_duoi_a", [2.5, 9.5, 3.5], [13.5, 10.5, 12.5], "go", None, ["down"]),
          ("mat_duoi_b", [3.5, 9.5, 2.5], [12.5, 10.45, 13.5], "go", None, ["down"]),
          ("mat_tren", [3.5, 10.5, 3.5], [12.5, 11.3, 12.5], "go", None, ["down"]),
          ("mat_khay", [5, 11.3, 5], [11, 11.5, 11], "sonvang", None, ["down"])]
    return L


def _bench():
    L = []
    for s, x in (("trai", 1.5), ("phai", 12.5)):
        L.append(("de_" + s, [x, 0, 3.5], [x + 2, 1.5, 12.5], "gomun", None, ["up"]))
        L.append(("chan_a_" + s, [x + 0.25, 1.5, 4.5], [x + 1.75, 9, 6.5], "go", None, ["up"]))
        L.append(("chan_b_" + s, [x + 0.25, 1.5, 9.5], [x + 1.75, 9, 11.5], "go", None, ["up"]))
        L.append(("vong_" + s, [x + 0.25, 5.5, 6.5], [x + 1.75, 8.5, 9.5], "canh", None, ["up", "down"]))
    L += [("giang", [3.5, 4.5, 7.4], [12.5, 6, 8.6], "canh", None, ["up", "down"]),
          ("dai_truoc", [3.5, 7, 4.8], [12.5, 9, 5.8], "canh", None, ["up"]),
          ("dai_sau", [3.5, 7, 10.2], [12.5, 9, 11.2], "canh", None, ["up"]),
          ("mat_a", [0.5, 9, 3.5], [15.5, 10, 12.5], "go", None, ["down"]),
          ("mat_b", [1, 9, 3], [15, 9.95, 13], "go", None, ["down"]),
          ("mat_tren", [0.5, 10, 4], [15.5, 10.6, 12], "go", None, ["down"]),
          ("dai_tren_truoc", [0.5, 10.6, 3.5], [15.5, 11.2, 4.5], "gomun", None, ["down"]),
          ("dai_tren_sau", [0.5, 10.6, 11.5], [15.5, 11.2, 12.5], "gomun", None, ["down"])]
    return L


def _cushion():
    L = [("than_a", [3, 0, 3.5], [13, 3, 12.5], "vai", None, ["down"]),
         ("than_b", [3.5, 0, 3], [12.5, 2.9, 13], "vai", None, ["down"]),
         ("dinh", [4, 3, 4], [12, 3.8, 12], "vai", None, ["down"]),
         ("vien_vang_truoc", [3.2, 2.2, 3.4], [12.8, 2.6, 3.6], "vang", None, ["up", "down"]),
         ("vien_vang_sau", [3.2, 2.2, 12.4], [12.8, 2.6, 12.6], "vang", None, ["up", "down"]),
         ("khuy", [7.3, 3.8, 7.3], [8.7, 4.4, 8.7], "vang", None, ["down"]),
         ("chi_ngang", [5, 3.8, 7.7], [11, 3.95, 8.3], "vang", None, ["down"]),
         ("chi_doc", [7.7, 3.8, 5], [8.3, 3.95, 11], "vang", None, ["down"])]
    for i, (x, z) in enumerate(((2.1, 2.1), (12.5, 2.1), (2.1, 12.5), (12.5, 12.5))):
        L.append(("tua_%d" % i, [x, 0, z], [x + 1.4, 1.6, z + 1.4], "vang", None, ["down"]))
        L.append(("tua_soi_%d" % i, [x + 0.2, 1.6, z + 0.2], [x + 1.2, 2.4, z + 1.2], "vang", None, ["down"]))
    return L


def _bonsai():
    L = []
    L += octa("chau_chan", 8, 8, 0, 1.5, 7, "datnung")
    L += octa("chau_than", 8, 8, 1.5, 5, 10, "dat")
    L += octa("chau_mieng", 8, 8, 5, 6.5, 11.5, "datnung")
    L += octa("dat_trong", 8, 8, 6.3, 7, 9.8, "dattoi", ["down"])
    L += [("than_cay", [7.2, 7, 7], [8.8, 10.5, 8.6], "canh", None, ["down"]),
          ("canh_trai", [4.6, 9, 7.2], [8.4, 10.2, 8.8], "canh", ("z", 22.5), ["down"]),
          ("canh_phai", [7.8, 9.6, 7.2], [11.8, 10.8, 8.8], "canh", ("z", -22.5), ["down"]),
          ("la_a", [2.5, 9.8, 5.2], [8, 12.6, 10.8], "la", None, ["down"]),
          ("la_a2", [3.2, 10.2, 5.8], [7.4, 12.2, 10.2], "la", ("y", 45), ["down"]),
          ("la_b", [7.6, 10.8, 4.2], [13.4, 14.4, 10.6], "la", None, ["down"]),
          ("la_b2", [8.4, 11.4, 5], [12.6, 14, 9.8], "la", ("y", 45), ["down"]),
          ("la_c", [5, 13.4, 5.6], [10.6, 16, 10.6], "la", None, ["down"]),
          ("la_c2", [5.8, 13.8, 6.4], [9.8, 15.6, 9.8], "la", ("y", 45), ["down"])]
    return L


def _jar():
    L = []
    L += octa("chan", 8, 8, 0, 1, 7, "datnung")
    L += octa("thap", 8, 8, 1, 3, 9.5, "dat")
    L += octa("bung", 8, 8, 3, 9, 13, "dat")
    L += octa("dai", 8, 8, 5.4, 6.4, 13.4, "gomun")
    L += octa("vai", 8, 8, 9, 11, 10.5, "datnung")
    L += octa("co", 8, 8, 11, 12.5, 7.5, "dat")
    L += octa("mieng", 8, 8, 12.5, 13.5, 9, "datnung")
    L += octa("nap", 8, 8, 13.5, 14.5, 8, "gomun")
    L.append(("nut", [7, 14.5, 7], [9, 15.8, 9], "vang", None, ["down"]))
    return L


def _drum():
    L = []
    L += octa("chan", 8, 8, 0, 4, 13.5, "dongco")
    L += octa("eo", 8, 8, 4, 8, 11.5, "dongco")
    L += octa("tang", 8, 8, 8, 9.5, 15, "dongco")
    L += octa("mat", 8, 8, 9.5, 10.5, 14, "dongco")
    L += [("sao_a", [5.8, 10.5, 7.4], [10.2, 10.8, 8.6], "vang", None, ["down"]),
          ("sao_b", [7.4, 10.5, 5.8], [8.6, 10.8, 10.2], "vang", None, ["down"]),
          ("sao_c", [5.8, 10.5, 7.4], [10.2, 10.8, 8.6], "vang", ("y", 45), ["down"]),
          ("sao_d", [5.8, 10.5, 7.4], [10.2, 10.8, 8.6], "vang", ("y", -45), ["down"]),
          ("quai_trai", [2, 5.5, 7], [4, 7.5, 9], "dongco", None, ["down"]),
          ("quai_phai", [12, 5.5, 7], [14, 7.5, 9], "dongco", None, ["down"]),
          ("quai_truoc", [7, 5.5, 2], [9, 7.5, 4], "dongco", None, ["down"]),
          ("quai_sau", [7, 5.5, 12], [9, 7.5, 14], "dongco", None, ["down"])]
    for i, (x, z) in enumerate(((3.4, 3.4), (10.6, 3.4), (3.4, 10.6), (10.6, 10.6))):
        L.append(("ech_than_%d" % i, [x, 10.5, z], [x + 2, 11.5, z + 2], "dongco", None, ["down"]))
        L.append(("ech_dau_%d" % i, [x + 0.4, 11.5, z + 0.4], [x + 1.6, 12.3, z + 1.6], "dongco", None, ["down"]))
    return L


def _flag():
    return [("de_a", [4, 0, 4], [12, 1.2, 12], "gomun", None, ["down"]),
            ("de_b", [5, 1.2, 5], [11, 2.2, 11], "go", None, ["down"]),
            ("cot", [7.2, 2.2, 7.2], [8.8, 15.2, 8.8], "gomun", None, ["down"]),
            ("dinh", [6.9, 15.2, 6.9], [9.1, 16, 9.1], "vang", None, ["down"]),
            ("vai_co", [8.8, 8.4, 7.6], [15.6, 14.6, 8.4], "co", None, None),
            ("moc", [8.6, 13.9, 7.4], [9, 14.9, 8.6], "vang", None, ["down"])]


# id mo hinh khoi -> danh sach hop
HAND = {
    "ghe_tua": _chair(),
    "ban_tra": _table(),
    "binh_gom": _vase(),
    "ghe_dau": _stool(),
    "ghe_dai": _bench(),
    "goi_dem": _cushion(),
    "chau_cay": _bonsai(),
    "lu_gom": _jar(),
    "trong_ech": _drum(),
    "co_dat": _flag(),
}


from furn_hand2 import HAND2 as _H2  # noqa: E402

HAND.update(_H2)
