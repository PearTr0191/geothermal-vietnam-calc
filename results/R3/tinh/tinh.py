#!/usr/bin/env python3
"""R3 bước 2–5: cân bằng điện tích, tọa độ Na–K–Mg, nhiệt kế, so với Bảng 3 và Bảng 5.

Chạy:  cd results/R3/tinh && python3 -I tinh.py
Chỉ dùng thư viện chuẩn. Không có yếu tố ngẫu nhiên.

Nguồn phương trình: UNU-GTP 1996-17 (Tran Trong Thang). Xem input/phuong-trinh.md.
Phương trình theo UNU-GTP 1996-17, chưa đối chiếu với bài gốc hay bảng tính Powell & Cumming.
Báo cáo không in phương trình nhiệt kế nào, nên script không tính nhiệt độ nhiệt kế.
"""
import csv
import hashlib
import html
import os
import platform
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "input")
OUT = os.path.join(HERE, "ket-qua")
CIAAW_HTML = os.path.normpath(os.path.join(HERE, "..", "..", "..", "data", "ciaaw-atomic-weights.html"))

# Ánh xạ mã mẫu. Không sửa CSV; chỉ ánh xạ ở đây.
# Bảng 2, hàng 16 in "M!8"; Bảng 3 và 5 in "M18" (trang in 403, 404, 413).
MAP_BANG2 = {"M!8": "M18"}
# Bảng 3, hàng 24 in "M56"; Bảng 2 và Bảng 5 in "M53" (trang in 403, 404, 413).
# Hàng 24 của cả ba bảng là cùng một vị trí, nên coi M56 ở Bảng 3 là M53.
MAP_BANG3 = {"M56": "M53"}

# Ngưỡng cân bằng điện tích đã chốt (CLAUDE.md, "Quyết định đã chốt").
# |CB| < 5: dùng; 5 <= |CB| <= 15: giữ, gắn cờ; |CB| > 15: loại.
def nhom_cb(cb):
    if cb is None:
        return ""
    a = abs(cb)
    if a < 5:
        return "dùng"
    if a <= 15:
        return "giữ, gắn cờ"
    return "loại"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def so(x):
    """Đọc một ô số. Ô trống trả None. Dấu phẩy thập phân (M31) đổi thành dấu chấm khi đọc."""
    x = (x or "").strip()
    if not x:
        return None
    return float(x.replace(",", "."))


def doc_csv(ten):
    with open(os.path.join(IN, ten), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ghi_csv(ten, cot, hang):
    with open(os.path.join(OUT, ten), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, lineterminator="\n")
        w.writeheader()
        for h in hang:
            w.writerow(h)


def f4(x):
    return "" if x is None else "%.4f" % x


# ---------------------------------------------------------------- nguyên tử khối
def doc_ciaaw():
    """Đọc input/ciaaw-trich.csv. Dạng khoảng [a, b] lấy trung điểm. Dạng 'x(u)' lấy x."""
    nt = {}
    chi_tiet = []
    for r in doc_csv("ciaaw-trich.csv"):
        s = r["nguyen_tu_khoi_chuan_nhu_in"].strip()
        if s.startswith("["):
            a, b = [float(v.replace(" ", "")) for v in s.strip("[]").split(",")]
            gt = (a + b) / 2
            cach = "trung điểm khoảng [%s, %s]" % (repr(a), repr(b))
        else:
            gt = float(re.sub(r"\(.*\)", "", s).replace(" ", ""))
            cach = "giá trị in, bỏ phần độ không đảm bảo trong ngoặc"
        nt[r["ky_hieu"]] = gt
        chi_tiet.append((r["ky_hieu"], s, gt, cach))
    return nt, chi_tiet


def kiem_ciaaw_voi_html():
    """Kiểm từng hàng trích có đúng trong tệp HTML gốc ở data/ không (nếu có tệp)."""
    if not os.path.exists(CIAAW_HTML):
        return "không tìm thấy %s, bỏ qua kiểm" % CIAAW_HTML
    t = open(CIAAW_HTML, encoding="utf-8").read()
    hang = {}
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, flags=re.S):
        o = [html.unescape(re.sub(r"<[^>]+>", "", c)).replace("\xa0", " ").strip()
             for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, flags=re.S)]
        if len(o) >= 4:
            hang[o[1]] = o[3]
    sai = [r["ky_hieu"] for r in doc_csv("ciaaw-trich.csv")
           if hang.get(r["ky_hieu"]) != r["nguyen_tu_khoi_chuan_nhu_in"]]
    if sai:
        return "LỆCH với HTML gốc ở: " + ", ".join(sai)
    return "khớp HTML gốc (%s, SHA-256 %s)" % (os.path.relpath(CIAAW_HTML, HERE), sha256(CIAAW_HTML))


# ---------------------------------------------------------------- bước 2
def buoc2(b2, b3, nt):
    M = {
        "Na": nt["Na"], "K": nt["K"], "Ca": nt["Ca"], "Mg": nt["Mg"], "Li": nt["Li"],
        "Cl": nt["Cl"],
        "SO4": nt["S"] + 4 * nt["O"],
        "HCO3": nt["H"] + nt["C"] + 3 * nt["O"],
        "CO3": nt["C"] + 3 * nt["O"],
    }
    dien_tich = {"Na": 1, "K": 1, "Ca": 2, "Mg": 2, "Li": 1, "Cl": 1, "SO4": 2, "HCO3": 1, "CO3": 2}
    cot_b2 = {"Na": "Na", "K": "K", "Ca": "Ca", "Mg": "Mg", "Li": "Li",
              "Cl": "CL", "SO4": "SO4", "HCO3": "HCO3", "CO3": "CO3"}
    tg = {MAP_BANG3.get(r["sample"], r["sample"]): r for r in b3}

    hang = []
    for r in b2:
        mau = MAP_BANG2.get(r["sample"], r["sample"])
        meq = {}
        for ion, cot in cot_b2.items():
            v = so(r[cot])
            meq[ion] = None if v is None else v / M[ion] * dien_tich[ion]
        cat = meq["Na"] + meq["K"] + meq["Ca"] + meq["Mg"]
        an_a = meq["Cl"] + meq["SO4"] + meq["HCO3"]
        an_b = an_a + (meq["CO3"] if meq["CO3"] is not None else 0.0)
        cat_c = cat + meq["Li"]

        def d1(c, a):
            return (c - a) / (c + a) * 100

        def d2(c, a):
            return (c - a) / ((c + a) / 2) * 100

        cb_a = d1(cat, an_a)
        rt = tg[mau]
        cb_tg = so(rt["ionic_balance"])
        hang.append({
            "mau": mau,
            "ma_in_bang2": r["sample"],
            "ma_in_bang3": rt["sample"],
            "meq_Na": f4(meq["Na"]), "meq_K": f4(meq["K"]), "meq_Ca": f4(meq["Ca"]),
            "meq_Mg": f4(meq["Mg"]), "meq_Li": f4(meq["Li"]),
            "meq_Cl": f4(meq["Cl"]), "meq_SO4": f4(meq["SO4"]),
            "meq_HCO3": f4(meq["HCO3"]),
            "meq_CO3": f4(meq["CO3"]) if meq["CO3"] is not None else "CO3 trống trong Bảng 2",
            "tong_cation_meq": f4(cat),
            "tong_anion_A_meq": f4(an_a),
            "CB_A_pct": f4(cb_a),
            "nhom_theo_CB_A": nhom_cb(cb_a),
            "CB_tac_gia_bang3": rt["ionic_balance"],
            "nhom_theo_tac_gia": nhom_cb(cb_tg),
            "nhom_khac_nhau": "có" if nhom_cb(cb_a) != nhom_cb(cb_tg) else "không",
            "chenh_A_tru_tac_gia": f4(cb_a - cb_tg),
            "CB_B_pct_co_CO3": f4(d1(cat, an_b)),
            "nhom_theo_CB_B": nhom_cb(d1(cat, an_b)),
            "CB_C_pct_them_Li": f4(d1(cat_c, an_a)),
            "CB_A_mau_trung_binh_pct": f4(d2(cat, an_a)),
            "CB_B_mau_trung_binh_pct": f4(d2(cat, an_b)),
            "_cb": {
                "A (HCO3, không CO3), mẫu số tổng": cb_a,
                "A, mẫu số trung bình (x2)": d2(cat, an_a),
                "B (HCO3 + CO3), mẫu số tổng": d1(cat, an_b),
                "B, mẫu số trung bình (x2)": d2(cat, an_b),
                "C (A thêm Li), mẫu số tổng": d1(cat_c, an_a),
                "A, đổi dấu": -cb_a,
            },
            "_tg": cb_tg,
            "_co3_trong": meq["CO3"] is None,
        })
    # Thử xem phương án nào gần số của tác giả nhất. Không chọn ngầm: chỉ báo.
    thu = []
    for ten in hang[0]["_cb"]:
        d = [abs(h["_cb"][ten] - h["_tg"]) for h in hang]
        thu.append((ten, sum(d) / len(d), sum(1 for x in d if x < 0.5), sum(1 for x in d if x < 1.0), max(d)))
    return hang, thu, M


# ---------------------------------------------------------------- bước 3
# Nhận định của tác giả, chép từ báo cáo (trang in).
NHAN_DINH_406 = ("tr. 406: 'All waters plot in the field of partially equilibrated waters.' "
                 "Nhóm gần đường cân bằng hoàn toàn: M13, M14, M33; các mẫu còn lại gần góc √Mg.")
NHAN_DINH_414 = "tr. 414: 'All the samples except for sample M06 which is steam-heated water, plotted in the field of partially equilibrated waters'"
BANG6 = {  # Bảng 6, tr. 414 (loại nước; dựa trên các phương pháp ở mục 3.2, không riêng Na–K–Mg)
    "Mature or close to it": ["M13", "M14", "M16", "M20", "M24", "M31", "M33", "M36"],
    "Peripheral": ["M01", "M03", "M04", "M07", "M09", "M11", "M12", "M18", "M19", "M22"],
    "Steam-heated": ["M06"],
    "Intermediate (mature-peripheral)": ["M53"],
    "Intermediate (peripheral-steam heated)": ["M05", "M08", "M10", "M17"],
}
CHUA_PHAN_LOAI = "chưa làm được, thiếu định nghĩa ranh giới có nguồn"


def buoc3(b2, nhom_cb_map):
    loai6 = {m: k for k, v in BANG6.items() for m in v}
    hang = []
    for r in b2:
        mau = MAP_BANG2.get(r["sample"], r["sample"])
        na, k, mg = so(r["Na"]), so(r["K"]), so(r["Mg"])
        S = na / 1000 + k / 100 + mg ** 0.5          # eq. (5), tr. 406
        pna = na / (10 * S)                          # eq. (6): C_Na/10S
        pk = k / S                                   # eq. (7): C_K/S
        pmg = 100 * mg ** 0.5 / S                    # eq. (8): 100√C_Mg/S
        if mau in ("M13", "M14", "M33"):
            nd = "gần đường cân bằng hoàn toàn nhưng vẫn trong vùng cân bằng một phần (tr. 406)"
        else:
            nd = "cân bằng một phần, gần góc √Mg (tr. 406)"
        if mau == "M06":
            nd += "; tr. 414 loại M06 ra (nước đun bởi hơi)"
        hang.append({
            "mau": mau,
            "nhom_CB_tu_tinh": nhom_cb_map[mau],
            "Na_mg_kg": r["Na"], "K_mg_kg": r["K"], "Mg_mg_kg": r["Mg"],
            "S_eq5": f4(S), "pct_Na_eq6": f4(pna), "pct_K_eq7": f4(pk), "pct_Mg_eq8": f4(pmg),
            "tong_pct_kiem": f4(pna + pk + pmg),
            "phan_loai_Na_K_Mg": CHUA_PHAN_LOAI,
            "chi_so_truong_thanh": "không tính, báo cáo không in công thức",
            "nhan_dinh_tac_gia_Na_K_Mg": nd,
            "loai_nuoc_bang6_tr414": loai6.get(mau, ""),
        })
    return hang


# ---------------------------------------------------------------- bước 4
THIEU_PT = "chưa làm được, thiếu phương trình có nguồn"


def buoc4(b2, cb_rows):
    cbm = {h["mau"]: h for h in cb_rows}
    hang = []
    for r in b2:
        mau = MAP_BANG2.get(r["sample"], r["sample"])
        h = cbm[mau]
        co_si = so(r["SiO2"]) is not None
        if h["nhom_theo_CB_A"] == "loại":
            tt = "loại ở bước 2 (CB tự tính > 15%), không tính"
            q = c = nk = km = tt
        else:
            q = c = THIEU_PT if co_si else "không có silica"
            nk = km = THIEU_PT
        hang.append({
            "mau": mau,
            "nhom_CB_tu_tinh": h["nhom_theo_CB_A"],
            "nhom_CB_tac_gia": h["nhom_theo_tac_gia"],
            "SiO2_mg_kg": r["SiO2"] if co_si else "không có silica",
            "phan_loai_Na_K_Mg": CHUA_PHAN_LOAI,
            "T_thach_anh": q, "T_chalcedon": c, "T_Na_K": nk, "T_K_Mg": km,
            "ghi_chu": "chọn nhiệt kế hợp lệ theo phân loại Na–K–Mg chưa áp dụng được vì bước 3 chưa phân loại",
        })
    return hang


# ---------------------------------------------------------------- bước 5
COT_SO = [
    # (nhiệt kế, bảng, cột CSV, cách tác giả lấy số theo chữ báo cáo, trang, so được với phương trình?)
    ("thạch anh", "Bảng 3", "quartz_C", "chương trình WATCH tính (tr. 408); chú thích: Fournier and Potter, 1982", "404", "có thể, nếu có phương trình"),
    ("chalcedon", "Bảng 3", "chalc_C", "chương trình WATCH tính (tr. 408); chú thích: Fournier, 1977", "404", "có thể, nếu có phương trình"),
    ("Na–K", "Bảng 3", "Na_K_C", "chương trình WATCH tính (tr. 408); chú thích: Arnórsson et al., 1983", "404", "có thể, nếu có phương trình"),
    ("Na–K (Na–K–Mg)", "Bảng 5", "NaKMg_Na_K_C", "đọc trên Hình 3 (tr. 415); chú thích: Giggenbach et al., 1983", "413", "không, đọc trên biểu đồ"),
    ("K–Mg (Na–K–Mg)", "Bảng 5", "NaKMg_K_Mg_C", "đọc trên Hình 3 (tr. 415); chú thích: Giggenbach et al., 1983", "413", "không, đọc trên biểu đồ"),
    ("log Q/K", "Bảng 5", "logQK_C", "đọc giao điểm đường cong trên Hình 5, WATCH (tr. 408, 415); chú thích: Reed and Spycher, 1984", "413", "không, đọc trên biểu đồ"),
    ("mô hình trộn", "Bảng 5", "mixing_model_C", "dựng trên biểu đồ silica–entanpi Hình 6 (tr. 408, 412); chú thích: Fournier, 1977", "413", "không, đọc trên biểu đồ"),
    ("trung bình", "Bảng 5", "average_geothermometer_C", "'calculated average' (tr. 412), không in cách tính", "413", "kiểm nội bộ: so với trung bình cộng các cột Bảng 3"),
]


def nhom_chenh(d):
    a = abs(d)
    if a < 1:
        return "< 1 °C"
    if a <= 5:
        return "1–5 °C"
    return "> 5 °C"


def buoc5(b3, b5, nhom_cb_map):
    t3 = {MAP_BANG3.get(r["sample"], r["sample"]): r for r in b3}
    t5 = {r["sample"]: r for r in b5}
    hang = []
    for mau in [MAP_BANG3.get(r["sample"], r["sample"]) for r in b3]:
        for nk, bang, cot, cach, trang, so_duoc in COT_SO:
            src = t3[mau] if bang == "Bảng 3" else t5[mau]
            gt = src[cot].strip()
            row = {"mau": mau, "nhom_CB_tu_tinh": nhom_cb_map[mau], "nhiet_ke": nk,
                   "bang": bang, "cot_csv": cot, "trang_in": trang,
                   "tac_gia_lay_so": cach, "so_truc_tiep_voi_phuong_trinh": so_duoc,
                   "gia_tri_tac_gia_C": gt, "gia_tri_tinh_C": "", "chenh_C": "", "chenh_pct": "",
                   "nhom_chenh": "", "trang_thai": ""}
            if not gt:
                row["trang_thai"] = "tác giả để trống"
            elif nk == "trung bình":
                v = [so(t3[mau][c]) for c in ("quartz_C", "chalc_C", "Na_K_C")]
                v = [x for x in v if x is not None]
                tb = sum(v) / len(v)
                d = tb - float(gt)
                row.update({"gia_tri_tinh_C": f4(tb), "chenh_C": f4(d),
                            "chenh_pct": f4(d / float(gt) * 100), "nhom_chenh": nhom_chenh(d),
                            "trang_thai": "đã so: trung bình cộng %d cột nhiệt kế Bảng 3 có số" % len(v)})
            elif "-" in gt:
                row["trang_thai"] = "tác giả in khoảng; chưa tính (thiếu phương trình có nguồn)"
            else:
                row["trang_thai"] = "chưa tính (thiếu phương trình có nguồn), không so được"
            hang.append(row)
    return hang


# ---------------------------------------------------------------- 144 / 141
def tim_144_141(b3, b5):
    ket = []
    for ten_bang, rows, cots, trang in (
        ("Bảng 3", b3, ("quartz_C", "chalc_C", "Na_K_C"), "404"),
        ("Bảng 5", b5, ("NaKMg_Na_K_C", "NaKMg_K_Mg_C", "logQK_C", "mixing_model_C", "average_geothermometer_C"), "413"),
    ):
        for r in rows:
            mau = MAP_BANG3.get(r["sample"], r["sample"])
            for c in cots:
                for so_ in re.findall(r"\d+(?:\.\d+)?", r[c]):
                    v = float(so_)
                    for muc in (144, 141, 151):
                        if muc - 0.5 <= v < muc + 0.5:
                            ket.append((muc, ten_bang, trang, mau, c, r[c]))
    return sorted(ket)


# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    b2, b3, b5 = doc_csv("bang2.csv"), doc_csv("bang3.csv"), doc_csv("bang5.csv")
    assert len(b2) == len(b3) == len(b5) == 24
    nt, nt_ct = doc_ciaaw()
    kiem_html = kiem_ciaaw_voi_html()

    cb, thu, M = buoc2(b2, b3, nt)
    cot_cb = [k for k in cb[0] if not k.startswith("_")]
    ghi_csv("can-bang-dien-tich.csv", cot_cb, [{k: h[k] for k in cot_cb} for h in cb])
    nhom_map = {h["mau"]: h["nhom_theo_CB_A"] for h in cb}

    nkm = buoc3(b2, nhom_map)
    ghi_csv("na-k-mg.csv", list(nkm[0]), nkm)

    nd = buoc4(b2, cb)
    ghi_csv("nhiet-do.csv", list(nd[0]), nd)

    ss = buoc5(b3, b5, nhom_map)
    ghi_csv("so-sanh-bang3-bang5.csv", list(ss[0]), ss)

    moc = tim_144_141(b3, b5)

    # ------------------------------------------------ tóm tắt
    L = []
    w = L.append
    w("# R3 bước 2–5: tóm tắt (do tinh.py sinh)")
    w("")
    w("Trạng thái: agent đã làm, chưa có agent kiểm, chưa có người kiểm (Quý phải kiểm).")
    w("")
    w("Python %s. Không có yếu tố ngẫu nhiên." % platform.python_version())
    w("")
    w("Phương trình theo UNU-GTP 1996-17, eq. (5)–(8), tr. 406; chưa đối chiếu với bài gốc hay bảng tính Powell & Cumming. "
      "Báo cáo không in phương trình nhiệt kế nào (xem input/phuong-trinh.md).")
    w("")
    w("## Đầu vào")
    w("")
    for t in ("bang2.csv", "bang3.csv", "bang5.csv", "ciaaw-trich.csv"):
        w("- input/%s: SHA-256 %s" % (t, sha256(os.path.join(IN, t))))
    w("- Kiểm trích CIAAW: " + kiem_html)
    w("")
    w("Nguyên tử khối dùng (CIAAW, Standard Atomic Weights 2024):")
    w("")
    w("| Ký hiệu | Giá trị in | Giá trị dùng | Cách lấy |")
    w("| --- | --- | --- | --- |")
    for k, s, g, c in nt_ct:
        w("| %s | %s | %s | %s |" % (k, s, ("%.8f" % g).rstrip("0"), c))
    w("")
    w("Khối lượng ion suy ra: " + ", ".join("%s = %.5f" % (k, v) for k, v in M.items()) + " g/mol.")
    w("")

    w("## Bước 2: cân bằng điện tích")
    w("")
    w("Định nghĩa dùng: CB% = (Σcation − Σanion)/(Σcation + Σanion) × 100, với Σ tính bằng meq/kg. "
      "Định nghĩa này chưa có nguồn in trong data/. Powell & Cumming (2010, trang PDF 3; bản PDF không in số trang) "
      "chỉ nói tổng cation, tổng anion tính bằng meq/kg và có tính charge balance, không in công thức.")
    w("")
    w("Phương án chính (A): cation Na, K, Ca, Mg; anion Cl, SO4, HCO3; KHÔNG cộng cột CO3. "
      "Phương án B cộng thêm CO3 (điện tích 2−). Phương án C là A cộng thêm Li.")
    w("")
    tl = [float(h["meq_CO3"]) / float(h["meq_HCO3"]) for h in cb if not h["_co3_trong"]]
    w("Lý do không cộng CO3 ở phương án chính: ở %d mẫu có số CO3, tỉ số meq(CO3)/meq(HCO3) nằm trong %.3f–%.3f, "
      "nghĩa là cột CO3 mang lượng đương lượng gần bằng cột HCO3. Nếu cộng cả hai thì có thể đếm hai lần cùng một độ kiềm. "
      "Đây là suy luận từ số liệu, báo cáo không giải thích cột CO3 (Bảng 1, tr. 402 chỉ ghi CO3 và HCO3 đo bằng chuẩn độ). "
      "Ba mẫu M33, M36, M53 để trống CO3; ở phương án B chúng không được cộng gì thêm." % (len(tl), min(tl), max(tl)))
    w("")
    tong = {}
    for h in cb:
        tong.setdefault(("A", h["nhom_theo_CB_A"]), []).append(h["mau"])
        tong.setdefault(("tg", h["nhom_theo_tac_gia"]), []).append(h["mau"])
        tong.setdefault(("B", h["nhom_theo_CB_B"]), []).append(h["mau"])
    w("| Nhóm | Theo CB tự tính (A) | Theo cột tác giả (Bảng 3) | Theo phương án B (có CO3) |")
    w("| --- | --- | --- | --- |")
    for g in ("dùng", "giữ, gắn cờ", "loại"):
        def o(key):
            m = tong.get((key, g), [])
            return "%d: %s" % (len(m), ", ".join(m))
        w("| %s | %s | %s | %s |" % (g, o("A"), o("tg"), o("B")))
    w("")
    khac = [h["mau"] for h in cb if h["nhom_khac_nhau"] == "có"]
    w("Mẫu khác nhóm giữa A và cột tác giả (%d): %s." % (len(khac), ", ".join(
        "%s (%s / %s)" % (h["mau"], h["nhom_theo_CB_A"], h["nhom_theo_tac_gia"]) for h in cb if h["nhom_khac_nhau"] == "có")))
    w("")
    w("Thử tái lập số của tác giả (|chênh| tính bằng điểm phần trăm):")
    w("")
    w("| Phương án | |chênh| trung bình | số mẫu |chênh| < 0,5 | số mẫu < 1 | |chênh| lớn nhất |")
    w("| --- | --- | --- | --- | --- |")
    for ten, mae, n05, n1, mx in thu:
        w("| %s | %.2f | %d | %d | %.2f |" % (ten, mae, n05, n1, mx))
    w("")
    w("Không phương án nào tái lập được cột tác giả. Tác giả ghi số được tính bằng chương trình WATCH (tr. 402); "
      "WATCH không có trong data/ nên không kiểm được cách tính của nó.")
    w("")
    w("## Bước 3: Na–K–Mg")
    w("")
    w("Đã tính tọa độ tam giác %%Na, %%K, %%Mg theo eq. (5)–(8) cho 24 mẫu (ket-qua/na-k-mg.csv). "
      "Tổng ba tọa độ = 100 ở mọi mẫu: %s." % ("đúng" if all(abs(float(h["tong_pct_kiem"]) - 100) < 1e-9 for h in nkm) else "SAI"))
    w("")
    w("Phân loại: " + CHUA_PHAN_LOAI + ". Báo cáo chỉ vẽ đường cân bằng hoàn toàn và ranh giới nước chưa trưởng thành trên Hình 3 (tr. 406), "
      "không in công thức. Báo cáo không in chỉ số trưởng thành.")
    w("")
    w("Nhận định của tác giả về Na–K–Mg: " + NHAN_DINH_406 + " " + NHAN_DINH_414 + ".")
    w("")
    w("Câu trong tóm tắt (tr. 399) 'M13 và M14 là nước trưởng thành, còn lại là nước ngoại vi' dựa trên biểu đồ Cl–SO4–HCO3 (tr. 405), "
      "không phải Na–K–Mg. Trên Na–K–Mg, tác giả xếp cả M13, M14 vào vùng cân bằng một phần (tr. 406).")
    w("")
    w("## Bước 4: nhiệt kế")
    w("")
    w("Thạch anh, chalcedon, Na–K, K–Mg: " + THIEU_PT + ". Báo cáo chỉ ghi tên tài liệu (chú thích Bảng 3, Bảng 5), "
      "không in phương trình. Không có số nhiệt độ nào được tính.")
    w("")
    mau_khong_si = [h["mau"] for h in nd if h["SiO2_mg_kg"] == "không có silica"]
    w("Mẫu không có silica (%d): %s." % (len(mau_khong_si), ", ".join(mau_khong_si)))
    w("Mẫu bị loại ở bước 2 nên không tính: %s." % ", ".join(h["mau"] for h in nd if h["nhom_CB_tu_tinh"] == "loại"))
    w("")
    w("## Bước 5: so với Bảng 3 và Bảng 5")
    w("")
    dem = {}
    for h in ss:
        dem[h["trang_thai"].split(":")[0] if h["trang_thai"].startswith("đã so") else h["trang_thai"]] = \
            dem.get(h["trang_thai"].split(":")[0] if h["trang_thai"].startswith("đã so") else h["trang_thai"], 0) + 1
    w("Tổng số ô: %d (24 mẫu × 8 cột)." % len(ss))
    for k, v in sorted(dem.items()):
        w("- %s: %d ô" % (k, v))
    w("")
    w("Ô nhiệt kế so được với phương trình: 0, vì bước 4 chưa tính được.")
    w("")
    da = [h for h in ss if h["nhom_chenh"]]
    w("Kiểm nội bộ cột 'trung bình' của Bảng 5 so với trung bình cộng các cột thạch anh, chalcedon, Na/K của Bảng 3 (%d ô):" % len(da))
    w("")
    for g in ("< 1 °C", "1–5 °C", "> 5 °C"):
        m = [h for h in da if h["nhom_chenh"] == g]
        w("- %s: %d ô%s" % (g, len(m), (" (" + ", ".join("%s: %s so với %s" % (h["mau"], h["gia_tri_tac_gia_C"], "%.2f" % float(h["gia_tri_tinh_C"])) for h in m) + ")") if g != "< 1 °C" else ""))
    lech01 = [h for h in da if h["nhom_chenh"] == "< 1 °C" and abs(float(h["chenh_C"])) > 0.1]
    w("- Trong nhóm < 1 °C, ô chênh trên 0,1 °C: %s" % (", ".join("%s (%s so với %.2f)" % (h["mau"], h["gia_tri_tac_gia_C"], float(h["gia_tri_tinh_C"])) for h in lech01) or "không có"))
    w("")
    w("## 144 °C và 141 °C")
    w("")
    w("Tóm tắt (tr. 399): 'The highest temperature predicted for a single hot spring is 144°C (sample M13)'. "
      "Kết luận (tr. 416): 'The highest estimated geothermometer temperature is 141 °C (sample M13)'. "
      "Mục 3.2 (tr. 408): trung bình 'in the range 95°C (sample M08) to 151°C (sample M13)'.")
    w("")
    w("Các ô trong Bảng 3 (tr. 404) và Bảng 5 (tr. 413) làm tròn ra 144, 141 hoặc 151:")
    w("")
    w("| Mốc | Bảng | Trang in | Mẫu | Cột | Ô in |")
    w("| --- | --- | --- | --- | --- | --- |")
    for muc, bang, tr, mau, c, v in moc:
        w("| %d | %s | %s | %s | %s | %s |" % (muc, bang, tr, mau, c, v))
    w("")
    m13 = [x for x in moc if x[3] == "M13"]
    w("Đọc bảng trên: số 144 có trong Bảng 5 (trung bình của M13 là 144.1). "
      "Không ô nào của M13 làm tròn ra 141; các ô làm tròn ra 141 đều thuộc mẫu khác (%s). "
      "Không ô nào làm tròn ra 151; số 151 ở tr. 408 khớp với trung bình cộng ba cột Bảng 3 của M13 do script tính (%.2f). "
      "Các ô của M13 tìm thấy: %s."
      % (", ".join(sorted({x[3] for x in moc if x[0] == 141})),
         [float(h["gia_tri_tinh_C"]) for h in ss if h["mau"] == "M13" and h["nhiet_ke"] == "trung bình"][0],
         ", ".join("%s %s" % (x[4], x[5]) for x in m13) or "không có"))
    w("")
    with open(os.path.join(OUT, "tom-tat.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("Xong. Python", platform.python_version(), "- kết quả trong", OUT)


if __name__ == "__main__":
    main()
