"""Dot 4 nhom A: bang mau rieng tung mo hinh (khong dung chung khoa voi cac mon da xong).
   PAL[ten][khoa] = [t0,t1,t2,t3,hoa_van]; REMAP[ten] = [(tien_to_ten_khoi, khoa_moi_cho_vat_lieu)]"""
GOLD = ["a8781c", "d8a030", "f6c850", "ffe890", "gloss"]
BRONZE = ["8a5a20", "b98030", "dba040", "ffd060", "gloss"]
PAL = {
    "ban_tho": {
        "son": ["6a1a12", "8e2a1a", "b43c24", "d85e3a", "gloss"],
        "go": ["5a2a1a", "7a3a24", "9a4e30", "bc6a44", "grain"],
        "gomun": GOLD,
        "dong": BRONZE,
        "lua": ["c8320f", "f26a1a", "ffa022", "ffe45a", "plain"],
        "cam": ["b04a0a", "dc6a14", "f58a22", "ffb458", "dom"],
    },
    "ghe_dau": {
        "go": ["5a3e20", "7a5a30", "946c3c", "b08850", "grain"],
        "canh": ["3a2812", "4e3520", "684628", "84603a", "grain"],
        "gomun": ["2e1c10", "46301a", "5e4424", "78582e", "grain"],
        "sonvang": ["8a6a1c", "b48a2c", "dcae44", "fcd878", "plain"],
    },
    "goi_dem": {
        "vai": ["a8141c", "d4202a", "f23a3c", "ff6a62", "weave"],
        "vang": ["b8861c", "e0b030", "ffd750", "fff08a", "gloss"],
    },
    "bat_dua": {
        "gom": ["b4c0d4", "dce4f0", "f4f8fc", "ffffff", "gloss"],
        "xanh": ["0a2a78", "0b47ab", "2f70d8", "6ba0f2", "gloss"],
        "giay": ["d8cdb0", "ece3c8", "f8f2e0", "ffffff", "dom"],
        "khay": ["5e4020", "7a5430", "946c40", "b08850", "plank"],
        "dua": ["a87c3a", "cfa24f", "e8c46e", "fce8a0", "pole"],
    },
    "den_dau_tat": {
        "dong": BRONZE,
        "vang": ["b8861c", "e0b030", "ffd750", "fff08a", "gloss"],
        "kinh": ["b8d8e8", "d8ecf6", "eef8fc", "ffffff", "plain"],
        "den": ["2a2a30", "3a3a44", "50505c", "6c6c7a", "plain"],
    },
    "chau_cay": {
        "datnung": ["9a4a24", "b86030", "d27a40", "ec9858", "dom"],
        "dat": ["b0562a", "cc6e36", "e48844", "f8a460", "dom"],
        "dattoi": ["3a2414", "4e321c", "644428", "7c5a38", "dom"],
        "canh": ["4a3018", "5e3e20", "78502c", "94683c", "grain"],
        "la": ["1e6a1e", "2f9028", "48b83a", "78dc58", "gan"],
        "la2": ["2a8a2a", "3fb034", "5cd048", "90ee70", "gan"],
        "la3": ["12561a", "208a2a", "34aa3a", "5ccc54", "gan"],
    },
    "co_dat": {
        "gomun": ["5a3a1e", "7a5230", "946a40", "b08850", "pole"],
        "go": ["6a4424", "86582e", "a2703c", "bc8a54", "grain"],
        "vang": ["b8861c", "e0b030", "ffd750", "fff08a", "gloss"],
        "co": ["c01418", "e02020", "f43a2a", "ff6a50", "plain"],
    },
    "lu_gom": {
        "datnung": ["8a3e1c", "a85428", "c46c34", "de8a4c", "dom"],
        "dat": ["a8502a", "c66a36", "dc8446", "f2a060", "dom"],
        "gomun": ["5a2a14", "743a1c", "8e4c28", "a86436", "dom"],
        "vang": ["b8861c", "e0b030", "ffd750", "fff08a", "gloss"],
    },
}
# doi vat lieu cua khoi co ten bat dau bang tien to (ap sau khi sinh defs)
REMAP = {
    "ban_tho": [("b1", "go")],
    "bat_dua": [("b0", "khay"), ("b1", "xanh|gom|gom"), ("b3", "xanh|gom|gom"), ("b5", "dua"), ("b6", "dua")],
    "chau_cay": [("la_b*", "la2"), ("la_c*", "la3")],
}
# khoi co mat decal: khong dua mat do vao atlas (them chu cai dau mat vao cot bo qua)
SKIP = {"co_dat": {"vai_co": "ns"}}

# ---- nhom B: mo hinh JSON cu -> defs moi (mau cu -> khoa palette moi) ----
_GO = ["4a2a16", "6a3c20", "8a5430", "a66e42", "grain"]
_NEN = ["3a1e10", "54301a", "724628", "8c6038", "grain"]
_XA = ["4a2812", "643a1e", "82522c", "a06c3c", "grain"]
_VANG = ["b8861c", "e0b030", "ffd750", "fff08a", "gloss"]
_DO = ["a8141c", "d4202a", "f23a3c", "ff6a62", "plain"]
_KHAY = ["6a4420", "8a5a2c", "aa7440", "c88c54", "plank"]
_SU = ["b4c0d4", "dce4f0", "f4f8fc", "ffffff", "gloss"]
_XANH = ["0a2a78", "0b47ab", "2f70d8", "6ba0f2", "gloss"]
_LUA = ["c8320f", "f26a1a", "ffa022", "ffe45a", "plain"]
_TREE = {
    "cui": {"vo": ["4a2c14", "664020", "845a2c", "a47440", "pole"], "vod": ["34200e", "4a2e16", "643e1e", "7e5230", "pole"],
            "ruot": ["b88848", "d4a464", "e8bc7c", "f8d498", "dom"]},
    "chay": {"vo": ["2e1c10", "44281a", "5e3a24", "7a4e30", "pole"], "vod": ["22140a", "342010", "4a2c18", "603c24", "pole"],
             "ruot": ["9a6a38", "b88848", "d4a464", "ecc080", "dom"], "than": ["8a1c0c", "c8381a", "e8601c", "ffa030", "dom"]},
    "tan": {"vo": ["2c2420", "3e342e", "54463c", "6e5c4e", "dom"], "vod": ["241c18", "342a24", "463a30", "5c4c40", "dom"],
            "tro": ["8a8a84", "b0b0aa", "d0d0ca", "ecece6", "dom"], "tro2": ["6a6a68", "8a8a88", "a6a6a2", "c4c4c0", "dom"], "lua": _LUA},
}
PAL.update({
    "cui": _TREE["cui"], "cui_chay": _TREE["chay"], "cui_chay2": _TREE["chay"], "cui_tan": _TREE["tan"],
    "cau_doi": {"go": _GO, "do": _DO},
    "chu_phuc": {"nen": _NEN, "go": _GO, "do": _DO, "xa": _XA, "vang": _VANG},
    "chu_loc": {"nen": _NEN, "go": _GO, "do": _DO, "xa": _XA, "vang": _VANG},
    "chu_tho": {"nen": _NEN, "go": _GO, "do": _DO, "xa": _XA, "vang": _VANG},
    "lich": {"go": _GO, "do": _DO, "vang": _VANG},
    "mam_com": {"khay": _KHAY, "vien": ["8a5a20", "b98030", "dba040", "ffd060", "gloss"], "su": _SU, "xanh": _XANH,
                "com": ["e8dcc0", "f4ecd8", "fff8ea", "ffffff", "dom"], "nau": ["3a1c08", "5a3010", "7a4818", "9a6228", "plain"],
                "rau": ["1e6a1e", "2f9028", "48b83a", "78dc58", "gan"], "trung": ["d8c840", "ece060", "fff078", "ffffb0", "dom"],
                "cam": ["b04a0a", "dc6a14", "f58a22", "ffb458", "dom"], "dua": ["a87c3a", "cfa24f", "e8c46e", "fce8a0", "pole"]},
    "ban_che_tao": {"nen": _NEN, "go": _GO, "vang": _VANG, "khay": _KHAY, "dong": ["8a5a20", "b98030", "dba040", "ffd060", "gloss"],
                    "su": _SU, "xanh": _XANH, "do": ["8a1018", "b4202a", "d83a38", "f2605a", "plain"]},
})
_CHU = {"map": {"3c2114": "nen", "5b331c": "go", "d40023": "do", "502b17": "xa", "e1ab18": "vang", "532d13": "nen", "814720": "go"}}
MAP = {
    "cui": {"map": {"bb854b": "ruot", "503018": "vo", "442714": "vod", "d29e64": "ruot"}},
    "cui_chay": {"map": {"bc864b": "ruot", "71421a": "vo", "472915": "vod", "dca569": "ruot", "f34800": "than"}},
    "cui_chay2": {"map": {"dea360": "ruot", "503018": "vo", "643815": "vod", "9a734e": "ruot", "71421a": "vo", "472915": "vod", "f34800": "than"}},
    "cui_tan": {"map": {"3f332b": "vo", "312722": "vod", "382e2d": "vod", "261d1a": "vod", "b8b6ab": "tro", "b3b3ad": "tro",
                        "989893": "tro2", "6b6a6b": "tro2", "d03c04": "lua"}},
    "cau_doi": {"map": {"8f562b": "go", "94021f": "do"}},
    "chu_phuc": _CHU, "chu_loc": _CHU, "chu_tho": _CHU,
    "lich": {"map": {"683f1b": "go", "b47331": "go", "94021f": "do", "d40023": "do", "ffc614": "vang", "aca28b": "do", "fff5d7": "do"}},
    "mam_com": {"map": {"7d4e25": "khay", "3c2114": "vien", "f2f2f2": "su", "1f59b2": "xanh", "ffffff": "com", "5b290f": "nau",
                        "327b32": "rau", "fbfd9a": "trung", "f68311": "cam", "d29e64": "dua"}},
    "ban_che_tao": {"map": {"5b331c": "go", "3c2114": "nen", "e1ab18": "vang", "7d4e25": "khay", "b26e2c": "dong", "d5bb4b": "vang",
                            "d3b540": "dong", "f2f2f2": "su", "3a75cb": "xanh", "970b05": "do", "6a0a0a": "do"}},
}


def _mix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]
    cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "".join("%02x" % round(x + (y - x) * t) for x, y in zip(ca, cb))


_DIM = ["8a1c0c", "c8381a", "e8601c", "ffa030"]
_BRI = ["c8320f", "f26a1a", "ffa022", "ffe45a"]
_LV = [0.85, 1.0, 0.9, 0.65, 0.45, 0.5, 0.7, 0.8]
# than hong nhap nhay: 8 khung (nhieu mau do -> cam -> vang), moi khung chi doi bang mau "than"
ANIM = {
    n: {"frametime": 2, "frames": [{"than": [_mix(a, b, t) for a, b in zip(_DIM, _BRI)] + ["dom"]} for t in _LV]}
    for n in ("cui_chay", "cui_chay2")
}
PAL["cui_chay"]["than"] = PAL["cui_chay2"]["than"] = ANIM["cui_chay"]["frames"][0]["than"]
# cui_chay2: go nau do hon, than hong lech pha 1 khung so voi cui_chay
PAL["cui_chay2"] = {"vo": ["38201a", "54301f", "724630", "906044", "pole"], "vod": ["28160e", "3c2214", "563424", "70462e", "pole"],
                    "ruot": ["a67444", "c49458", "dcb070", "f2cc8c", "dom"], "than": ANIM["cui_chay"]["frames"][1]["than"]}
ANIM["cui_chay2"] = {"frametime": 2, "frames": ANIM["cui_chay"]["frames"][1:] + ANIM["cui_chay"]["frames"][:1]}
# tach mat dong phang con lai (inflate -0.02): khoi -> (from, to)
FIX = {"chau_cay": {"canh_phai": ([7.8, 9.6, 7.22], [11.8, 10.8, 8.78])}}
