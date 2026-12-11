#!/usr/bin/env python3
"""Hinh dang tung mon do noi that/trang tri (toan hop). Mat truoc huong BAC (z nho). Don vi: pixel 0..16.
Hop = (x0,y0,z0,x1,y1,z1, texture_canh, texture_mat_tren). Tu thiet ke, khong sao chep tu mod nao.
"""


def post(x0, z0, x1, z1, y0, y1, m):
    return (x0, y0, z0, x1, y1, z1, m + "_v", m + "_h")


def rx(x0, x1, y0, y1, z0, z1, m):
    """Thanh nam doc theo truc x."""
    return (x0, y0, z0, x1, y1, z1, m + "_h", m + "_h")


def rz(x0, x1, y0, y1, z0, z1, m):
    """Thanh nam doc theo truc z."""
    return (x0, y0, z0, x1, y1, z1, m + "_h", m + "_v")


def slab(x0, y0, z0, x1, y1, z1, m):
    return (x0, y0, z0, x1, y1, z1, m + "_h", m + "_h")


def solid(x0, y0, z0, x1, y1, z1, t, top=None):
    return (x0, y0, z0, x1, y1, z1, t, top or t)


# ---------------------------------------------------------------- ghe
def stool(seat, leg, rail):
    b = [slab(3, 9.5, 2, 13, 11.5, 14, seat), slab(2, 9.5, 3, 14, 11.5, 13, seat)]
    for x, z in ((3, 3), (11, 3), (3, 11), (11, 11)):
        b.append(post(x, z, x + 2, z + 2, 0, 9.5, leg))
    b += [rx(5, 11, 3, 4.5, 3.5, 4.5, rail), rx(5, 11, 3, 4.5, 11.5, 12.5, rail),
          rz(3.5, 4.5, 3, 4.5, 5, 11, rail), rz(11.5, 12.5, 3, 4.5, 5, 11, rail)]
    return b


def chair(frame, post_m, rail, seat_tex):
    b = []
    b += [post(2, 2, 4, 4, 0, 8.5, post_m), post(12, 2, 14, 4, 0, 8.5, post_m)]
    b += [post(2, 12, 4, 14, 0, 16, post_m), post(12, 12, 14, 14, 0, 16, post_m)]
    b.append(slab(2, 8.5, 2, 14, 10, 14, frame))
    b.append(solid(3, 10, 3, 13, 10.4, 13, seat_tex))
    b += [rx(4, 12, 3, 4.5, 2.5, 3.5, rail), rx(4, 12, 3, 4.5, 12.5, 13.5, rail),
          rz(2.5, 3.5, 3, 4.5, 4, 12, rail), rz(12.5, 13.5, 3, 4.5, 4, 12, rail)]
    b += [rx(4, 12, 13.5, 15.5, 12.3, 13.7, rail), rx(4, 12, 10.6, 12.2, 12.3, 13.7, rail)]
    for x in (5.7, 7.7, 9.7):
        b.append(post(x, 12.6, x + 0.8, 13.4, 12.2, 13.5, rail))
    return b


# ---------------------------------------------------------------- ban
def table_tra(top, leg, apron, inlay):
    b = [slab(1, 9, 1, 15, 11, 15, top), solid(2, 11, 2, 14, 11.4, 14, inlay)]
    b.append(slab(2.5, 7.5, 2.5, 13.5, 9, 13.5, apron))
    for x, z in ((1.5, 1.5), (11.5, 1.5), (1.5, 11.5), (11.5, 11.5)):
        b.append(post(x, z, x + 3, z + 3, 0, 9, leg))
    b.append(slab(4.5, 3, 4.5, 11.5, 4.2, 11.5, apron))
    return b


def table_go(top, leg, apron, inlay):
    b = [slab(0, 12, 0, 16, 14, 16, top)]
    if inlay:
        b.append(solid(1, 14, 1, 15, 14.3, 15, inlay))
    for x, z in ((1, 1), (12, 1), (1, 12), (12, 12)):
        b.append(post(x, z, x + 3, z + 3, 0, 12, leg))
    b += [rx(4, 12, 9.5, 12, 1.5, 2.5, apron), rx(4, 12, 9.5, 12, 13.5, 14.5, apron),
          rz(1.5, 2.5, 9.5, 12, 4, 12, apron), rz(13.5, 14.5, 9.5, 12, 4, 12, apron)]
    return b


def small_stool(cx, cz, seat, leg):
    x0, z0 = cx - 2.5, cz - 2.5
    b = [slab(x0, 5.5, z0, x0 + 5, 7, z0 + 5, seat)]
    for dx, dz in ((0.4, 0.4), (3.4, 0.4), (0.4, 3.4), (3.4, 3.4)):
        b.append(post(x0 + dx, z0 + dz, x0 + dx + 1.2, z0 + dz + 1.2, 0, 5.5, leg))
    return b


def set_ban_ghe(seat, leg, topm):
    b = []
    b += [slab(3.5, 8.5, 4.5, 12.5, 10.5, 11.5, topm), slab(4.5, 8.5, 3.5, 11.5, 10.5, 12.5, topm)]
    b += [post(6.5, 6.5, 9.5, 9.5, 0, 8.5, leg), rx(4, 12, 0, 1.5, 7.2, 8.8, leg), rz(7.2, 8.8, 0, 1.5, 4, 12, leg)]
    for cx, cz in ((8, 3), (8, 13), (3, 8), (13, 8)):
        b += small_stool(cx, cz, seat, leg)
    return b


def bench(seat, leg, rail):
    b = [slab(0, 8, 4.5, 16, 10, 11.5, seat)]
    b += [rz(1, 3, 0, 8, 5, 11, leg), rz(13, 15, 0, 8, 5, 11, leg)]
    b.append(rx(3, 13, 3, 4.5, 7, 9, rail))
    return b


def phan(frame, leg, topmat):
    b = [slab(0, 5, 0, 16, 8, 16, frame), solid(0.5, 8, 0.5, 15.5, 8.5, 15.5, topmat)]
    for x, z in ((0, 0), (13, 0), (0, 13), (13, 13)):
        b.append(post(x, z, x + 3, z + 3, 0, 5, leg))
    b += [rx(3, 13, 2.5, 4.5, 0.8, 2.2, leg), rx(3, 13, 2.5, 4.5, 13.8, 15.2, leg)]
    return b


def choung(pole, slat, leg):
    b = [rz(0, 2, 6.5, 9.5, 0, 16, pole), rz(14, 16, 6.5, 9.5, 0, 16, pole)]
    for z in (1, 4.2, 7.4, 10.6, 13.8):
        b.append(rx(2, 14, 8.5, 9.8, z - 0.2, z + 1.8, slat))
    for x, z in ((0.3, 0.3), (13.7, 0.3), (0.3, 13.7), (13.7, 13.7)):
        b.append(post(x, z, x + 2, z + 2, 0, 6.5, leg))
    b += [rx(2, 14, 2.5, 4, 0.8, 1.8, pole), rx(2, 14, 2.5, 4, 14.2, 15.2, pole)]
    return b


# ---------------------------------------------------------------- tu ke
def tu_go():
    b = [slab(1, 0, 3, 15, 16, 15, "go")]
    b.append(slab(1, 0, 2, 15, 2.5, 3, "mun"))
    b.append(slab(0.4, 14.3, 1.6, 15.6, 16, 3, "mun"))
    for x0, x1 in ((1.6, 7.7), (8.3, 14.4)):
        b.append(slab(x0, 2.5, 2.2, x1, 14.3, 3, "go"))
        b.append(slab(x0 + 1.2, 4, 1.8, x1 - 1.2, 12.8, 2.2, "mun"))
    b += [solid(6.6, 7, 1.4, 7.3, 10, 2.2, "dong"), solid(8.7, 7, 1.4, 9.4, 10, 2.2, "dong")]
    return b


def ke_sach():
    b = [post(0, 3, 1.5, 13, 0, 16, "go"), post(14.5, 3, 16, 13, 0, 16, "go")]
    b.append(slab(1.5, 0, 12, 14.5, 16, 13, "mun"))
    b.append(slab(0, 14.5, 3, 16, 16, 13, "go"))
    for y in (0, 5, 10):
        b.append(slab(1.5, y, 3, 14.5, y + 1.5, 12, "go"))
    rows = [(1.5, "sach_do", "sach_xanh", "sach_luc", "sach_nau"),
            (6.5, "sach_xanh", "sach_nau", "sach_do", "sach_luc"),
            (11.5, "sach_nau", "sach_luc", "sach_xanh", "sach_do")]
    widths = [1.4, 1.1, 1.6, 1.2, 1.5, 1.3, 1.0]
    heights = [3.2, 2.6, 3.4, 2.8, 3.1, 2.4, 3.3]
    for r, (y0, *cols) in enumerate(rows):
        x = 2.0
        for i in range(7):
            w = widths[(i + r) % 7]
            h = heights[(i * 2 + r) % 7]
            if x + w > 14:
                break
            if r == 1 and i in (3, 4):
                x += 0  # chua de trong mot khoang nho cho bo vat nho
            b.append(solid(x, y0, 4, x + w, y0 + h, 11, cols[i % 4], "giay"))
            x += w + 0.1
    return b


def tu_thap():
    b = [slab(0, 1, 3, 16, 9, 15, "go"), slab(0, 9, 2.4, 16, 10, 15.6, "mun")]
    b += [post(0.5, 3.5, 2.5, 5.5, 0, 1, "mun"), post(13.5, 3.5, 15.5, 5.5, 0, 1, "mun"),
          post(0.5, 12.5, 2.5, 14.5, 0, 1, "mun"), post(13.5, 12.5, 15.5, 14.5, 0, 1, "mun")]
    for x0, x1 in ((1, 7.6), (8.4, 15)):
        b.append(slab(x0, 1.8, 2.3, x1, 8.2, 3, "go"))
        b.append(slab(x0 + 1, 2.8, 1.9, x1 - 1, 7.2, 2.3, "mun"))
    b += [solid(3.6, 4.4, 1.4, 5.0, 5.6, 1.9, "dong"), solid(11.0, 4.4, 1.4, 12.4, 5.6, 1.9, "dong")]
    return b


# ---------------------------------------------------------------- trang tri nho
def goi_dem():
    b = [solid(3, 0, 3, 13, 3, 13, "vai_do"), solid(4, 3, 4, 12, 4, 12, "vai_do"),
         solid(2.4, 0.2, 2.4, 3.2, 1.4, 3.2, "dong"), solid(12.8, 0.2, 2.4, 13.6, 1.4, 3.2, "dong"),
         solid(2.4, 0.2, 12.8, 3.2, 1.4, 13.6, "dong"), solid(12.8, 0.2, 12.8, 13.6, 1.4, 13.6, "dong")]
    return b


def binh_gom():
    return [solid(5.5, 0, 5.5, 10.5, 1.5, 10.5, "gom"), solid(4, 1.5, 4, 12, 8.5, 12, "gom"),
            solid(5, 8.5, 5, 11, 10.5, 11, "gom"), solid(6.5, 10.5, 6.5, 9.5, 13, 9.5, "gom"),
            solid(5.7, 13, 5.7, 10.3, 14, 10.3, "gom")]


def lu_gom():
    return [solid(3.5, 0, 3.5, 12.5, 1, 12.5, "dat_nung"), solid(2, 1, 2, 14, 8, 14, "dat_nung"),
            solid(3, 8, 3, 13, 10, 13, "dat_nung"), solid(4, 10, 4, 12, 11.5, 12, "dat_nung"),
            slab(3.5, 11.5, 3.5, 12.5, 13, 12.5, "mun"), solid(7, 13, 7, 9, 14.5, 9, "mun_v")]


def chau_cay():
    return [solid(3.5, 0, 3.5, 12.5, 4.5, 12.5, "dat_nung"), solid(3, 4.5, 3, 13, 5.5, 13, "dat_nung"),
            solid(4, 5.5, 4, 12, 6, 12, "dat"), post(7.2, 7.2, 8.8, 8.8, 6, 10, "mun"),
            solid(8.8, 8.5, 7.4, 11.5, 9.6, 8.6, "mun_h"),
            solid(3.2, 9.5, 4.5, 9.2, 13, 10.5, "la"), solid(7, 10.5, 5.5, 13.2, 14.5, 11.5, "la"),
            solid(4.8, 12.5, 4.2, 10.4, 15.6, 9.8, "la")]


def bat_dua():
    return [solid(1, 0, 1, 15, 1, 15, "tre_h", "trekho_h"), solid(2.5, 1, 2.5, 7.5, 3.5, 7.5, "gom"),
            solid(3.2, 3.5, 3.2, 6.8, 3.7, 6.8, "giay"), solid(9, 1, 3, 14, 3.5, 8, "gom"),
            solid(9.7, 3.5, 3.7, 13.3, 3.7, 7.3, "giay"), solid(3, 1, 10, 13, 1.6, 10.7, "tre_h"),
            solid(3, 1, 11.4, 13, 1.6, 12.1, "tre_h"), solid(9, 1, 10, 14, 1.5, 14, "gom")]


# ------------------------------------------------ lam lai do trang tri cu theo phong cach moi
def ro_tre():
    b = [solid(3, 0, 3, 13, 1, 13, "trekho_h", "trekho_h")]
    for x0, z0, x1, z1 in ((2, 2, 14, 3.4), (2, 12.6, 14, 14), (2, 3.4, 3.4, 12.6), (12.6, 3.4, 14, 12.6)):
        b.append(solid(x0, 1, z0, x1, 8, z1, "may"))
    b.append(solid(3.4, 1, 3.4, 12.6, 2, 12.6, "may"))
    b += [rx(1.6, 14.4, 8, 9, 1.6, 3.4, "trekho"), rx(1.6, 14.4, 8, 9, 12.6, 14.4, "trekho"),
          rz(1.6, 3.4, 8, 9, 3.4, 12.6, "trekho"), rz(12.6, 14.4, 8, 9, 3.4, 12.6, "trekho")]
    b += [post(2, 7, 3.2, 9, 9, 12, "tre"), post(12.8, 7, 14, 9, 9, 12, "tre"), rx(2, 14, 12, 13.2, 7, 9, "tre")]
    return b


def am_chen():
    b = [solid(1, 0, 3, 15, 1, 13, "son"), solid(3, 1, 5, 8.5, 5.5, 10.5, "gom"),
         solid(1.8, 3, 7, 3, 4.4, 8.4, "gom"), solid(4.5, 5.5, 6.5, 7, 6.5, 9, "gom"),
         solid(5.4, 6.5, 7.4, 6.2, 7.3, 8.2, "gom"), solid(8.5, 2.5, 7, 9.8, 4.8, 8.4, "gom")]
    for x, z in ((10.4, 3.4), (12.2, 6.6), (10.4, 9.8)):
        b.append(solid(x, 1, z, x + 2.2, 3.2, z + 2.2, "gom"))
    return b


def den_dau(lit):
    b = [solid(4.5, 0, 4.5, 11.5, 1.5, 11.5, "dong"), solid(6.8, 1.5, 6.8, 9.2, 4.5, 9.2, "dong"),
         solid(5, 4.5, 5, 11, 7, 11, "dong"), solid(5.6, 7, 5.6, 10.4, 7.6, 10.4, "dong")]
    for x, z in ((5.7, 5.7), (9.7, 5.7), (5.7, 9.7), (9.7, 9.7)):
        b.append(solid(x, 7.6, z, x + 0.6, 12.6, z + 0.6, "dong"))
    b.append(solid(5.2, 12.6, 5.2, 10.8, 13.8, 10.8, "dong"))
    b.append(solid(6.6, 13.8, 6.6, 9.4, 14.6, 9.4, "dong"))
    if lit:
        b.append(solid(7.2, 7.6, 7.2, 8.8, 8.8, 8.8, "mun_v"))
        b.append(solid(6.7, 8.8, 6.7, 9.3, 12.2, 9.3, "lua"))
        b.append(solid(7.3, 9.4, 7.3, 8.7, 12.8, 8.7, "lua"))
    else:
        b.append(solid(7.5, 7.6, 7.5, 8.5, 9, 8.5, "mun_v"))
    return b


def ban_tho():
    b = [solid(0.5, 0, 3, 15.5, 8, 15, "son", "go_h"), slab(0, 8, 2.5, 16, 9.5, 15.5, "mun")]
    for x0, x1 in ((1.5, 7.5), (8.5, 14.5)):
        b.append(solid(x0, 1.2, 2.4, x1, 7, 3, "mun_h"))
        b.append(solid(x0 + 0.8, 1.8, 2.2, x1 - 0.8, 6.4, 2.4, "son"))
    b += [solid(6.7, 3.5, 1.7, 7.3, 5.5, 2.4, "dong"), solid(8.7, 3.5, 1.7, 9.3, 5.5, 2.4, "dong")]
    b += [solid(5.5, 9.5, 6.5, 10.5, 10.5, 11.5, "dong"), solid(6.2, 10.5, 7.2, 9.8, 12.5, 10.8, "dong")]
    b += [solid(7.4, 12.5, 8.2, 7.9, 16, 8.7, "son"), solid(8.2, 12.5, 8.8, 8.7, 15.2, 9.3, "son")]
    b += [solid(2.5, 9.5, 7, 4.3, 12.8, 8.8, "son"), solid(11.7, 9.5, 7, 13.5, 12.8, 8.8, "son"),
          solid(2.9, 12.8, 7.4, 3.9, 13.8, 8.4, "lua"), solid(12.1, 12.8, 7.4, 13.1, 13.8, 8.4, "lua")]
    b += [solid(1.5, 9.5, 11, 5.5, 10.3, 14.8, "dong"), solid(2, 10.3, 11.5, 5, 11.4, 14.3, "qua_cam")]
    return b


def trong_ech():
    b = [solid(2.5, 0, 2.5, 13.5, 3, 13.5, "dongco"), solid(4, 3, 4, 12, 7, 12, "dongco"),
         solid(3, 7, 3, 13, 9, 13, "dongco"), solid(1.5, 9, 1.5, 14.5, 11, 14.5, "dongco"),
         solid(6.5, 11, 6.5, 9.5, 11.4, 9.5, "qua_vang")]
    for x, z in ((2.2, 2.2), (11.8, 2.2), (2.2, 11.8), (11.8, 11.8)):
        b.append(solid(x, 11, z, x + 2, 12.6, z + 2, "dongco"))
    return b


def mam_ngu_qua():
    b = [solid(6, 0, 6, 10, 3, 10, "son"), solid(2, 3, 2, 14, 4.2, 14, "son"),
         solid(1.4, 4.2, 1.4, 14.6, 5, 14.6, "dong")]
    b += [solid(3, 5, 3, 7.4, 8, 6.6, "qua_vang"), solid(8.2, 5, 3.4, 12.6, 9, 7.8, "qua_luc"),
          solid(3.4, 5, 8.2, 7.2, 8.4, 12, "qua_cam"), solid(8.6, 5, 8.8, 12.2, 8.2, 12.4, "qua_hong"),
          solid(6.4, 8, 6.4, 9.6, 10.6, 9.6, "qua_do")]
    return b


def co_dat():
    return [slab(5, 0, 6, 11, 1.5, 10, "mun"), post(7.4, 7.4, 8.6, 8.6, 1.5, 16, "mun"),
            solid(8.6, 9, 7.7, 15.6, 15, 8.3, "co"), solid(7.2, 15.6, 7.2, 8.8, 16, 8.8, "dong")]


def tho_ngoc():
    return [slab(3.5, 0, 3, 12.5, 1.2, 13, "mun"), solid(5.5, 1.2, 5, 10.5, 5.5, 11, "ngoc"),
            solid(6, 5.5, 4.5, 10, 9, 8.5, "ngoc"), solid(6.3, 9, 5.5, 7.5, 13, 6.7, "ngoc"),
            solid(8.5, 9, 5.5, 9.7, 13, 6.7, "ngoc"), solid(7, 2, 11, 9, 4, 12.4, "ngoc"),
            solid(6, 1.2, 4.2, 7.4, 3, 5.2, "ngoc"), solid(8.6, 1.2, 4.2, 10, 3, 5.2, "ngoc")]


STAR = [
    ".......X.......",
    ".......X.......",
    "......XXX......",
    "......XXX......",
    ".....XXXXX.....",
    "XXXXXXXXXXXXXXX",
    ".XXXXXXXXXXXXX.",
    "..XXXXXXXXXXX..",
    "...XXXXXXXXX...",
    "....XXXXXXX....",
    "....XXXXXXX....",
    "...XXXX.XXXX...",
    "...XXX...XXX...",
    "..XXX.....XXX..",
    "..XX.......XX..",
]


def long_den():
    """Den ong sao Trung Thu cam tren que tre: sao nam vien vang, ruot do, day 3px (mat truoc huong bac)."""
    boxes = [post(7.2, 7.2, 8.8, 8.8, 0, 6, "tre")]
    h = len(STAR)
    for r, row in enumerate(STAR):
        y1 = 16 - r
        y0 = y1 - 1
        c = 0
        while c < len(row):
            if row[c] != "X":
                c += 1
                continue
            edge = lambda cc: (r == 0 or cc == 0 or cc == len(row) - 1 or row[cc - 1] != "X" or row[cc + 1] != "X"
                               or STAR[r - 1][cc] != "X" or (r + 1 < h and STAR[r + 1][cc] != "X") or r + 1 == h)
            col = "long_vang" if edge(c) else "long_do"
            d = c
            while d + 1 < len(row) and row[d + 1] == "X" and ("long_vang" if edge(d + 1) else "long_do") == col:
                d += 1
            boxes.append(solid(0.5 + c, y0, 6.5, 0.5 + d + 1, y1, 9.5, col))
            c = d + 1
    boxes.append(solid(7.5, 0, 7.5, 8.5, 2, 8.5, "dong"))
    return boxes


def boxes_extent(boxes):
    xs0 = min(b[0] for b in boxes)
    ys0 = min(b[1] for b in boxes)
    zs0 = min(b[2] for b in boxes)
    xs1 = max(b[3] for b in boxes)
    ys1 = max(b[4] for b in boxes)
    zs1 = max(b[5] for b in boxes)
    return xs0, ys0, zs0, xs1, ys1, zs1


# do cu duoc ve lai (giu nguyen id, blockstate, trang thai): id -> {ten mo hinh: hop}
REDO = {
    "ro_tre": {"ro_tre": ro_tre()},
    "am_chen": {"am_chen": am_chen()},
    "den_dau": {"den_dau": den_dau(True), "den_dau_tat": den_dau(False)},
    "ban_tho": {"ban_tho": ban_tho()},
    "trong_ech": {"trong_ech": trong_ech()},
    "mam_ngu_qua": {"mam_ngu_qua": mam_ngu_qua()},
    "co_dat": {"co_dat": co_dat()},
    "tho_ngoc": {"tho_ngoc": tho_ngoc()},
    "long_den": {"long_den": long_den()},
}

# id -> (ten, hop, loai ghe/None, kieu cong thuc)
PIECES = {
    "ghe_dau": ("Ghế đẩu", stool("go", "go", "mun"), ("seat", 0.72)),
    "ghe_dau_tre": ("Ghế đẩu tre", stool("trekho", "tre", "tre"), ("seat", 0.72)),
    "ghe_tua": ("Ghế tựa", chair("go", "go", "mun", "may"), ("seat", 0.65)),
    "ghe_tre": ("Ghế tre", chair("trekho", "tre", "trekho", "may"), ("seat", 0.65)),
    "ban_tra": ("Bàn trà", table_tra("go", "go", "mun", "son"), None),
    "ban_go": ("Bàn gỗ", table_go("go", "go", "mun", "son"), None),
    "ban_tre": ("Bàn tre", table_go("trekho", "tre", "tre", None), None),
    "bo_ban_ghe": ("Bộ bàn ghế đẩu", set_ban_ghe("trekho", "tre", "go"), ("stool", 0.45)),
    "ghe_dai": ("Ghế dài", bench("go", "go", "mun"), ("bench", 0.62)),
    "phan_go": ("Phản gỗ", phan("go", "go", "chieu"), ("bench", 0.53)),
    "choung_tre": ("Chõng tre", choung("tre", "trekho", "tre"), ("bench", 0.62)),
    "tu_go": ("Tủ gỗ", tu_go(), None),
    "ke_sach": ("Kệ sách", ke_sach(), None),
    "tu_thap": ("Tủ thấp", tu_thap(), None),
    "goi_dem": ("Gối đệm", goi_dem(), None),
    "binh_gom": ("Bình hoa đào", binh_gom(), None),
    "lu_gom": ("Chum sành", lu_gom(), None),
    "chau_cay": ("Chậu cây cảnh", chau_cay(), None),
    "bat_dua": ("Bộ bát đũa", bat_dua(), None),
}
