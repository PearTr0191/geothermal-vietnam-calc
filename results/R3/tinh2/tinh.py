#!/usr/bin/env python3
"""R3 bước 2-5 (lần 2): dựng lại phép tính của bảng tính Powell & Cumming (bản v3 KHÔNG CHÍNH THỨC)
bằng Python, kiểm chéo bằng LibreOffice, rồi so với Bảng 3 và Bảng 5 của UNU-GTP 1996-17.

Chạy:   cd results/R3/tinh2 && python3 -I tinh.py

Phụ thuộc (ghi rõ):
  - Python 3.13 (thư viện chuẩn: csv, hashlib, math, re, zipfile, subprocess, tempfile ...).
  - openpyxl (đọc công thức/ô của bảng tính; ghi bản sao có dữ liệu Bảng 2).
  - LibreOffice (soffice) chạy headless, chỉ cho phần kiểm chéo. Không có soffice thì
    phần kiểm chéo ghi "không làm được" và mọi phần khác vẫn chạy.
Không có yếu tố ngẫu nhiên. Không lên mạng.

Mọi phương trình và hằng số lấy từ bảng tính (tên trang tính và ô nằm ngay cạnh mỗi hàm).
Script kiểm lại từng hằng số có đúng trong văn bản công thức của ô nguồn (hàm kiem_hang_so).
Mọi chỗ dùng: "theo bản v3 không chính thức".
"""
import csv
import hashlib
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "input")
OUT = os.path.join(HERE, "ket-qua")
LODIR = os.path.join(HERE, "kiem-cheo-lo")
XLSX = os.path.normpath(os.path.join(HERE, "..", "..", "..", "data",
                                     "liquid-analysis-v3-powell-cumming-2010-KHONG-CHINH-THUC.xlsx"))
XLSX_SHA_GHI_TRONG_NGUON_TAI = "cef456cdcf4781fabeac0e2882cbeebc42c6cebda732399dada7a64a0a000119"
PRIOR_CSV = os.path.normpath(os.path.join(HERE, "..", "tinh", "ket-qua", "can-bang-dien-tich.csv"))
NHAN_V3 = "theo bản v3 không chính thức"

# Ánh xạ mã mẫu theo hàng (không sửa CSV).
# Bảng 2, hàng 16 in "M!8" (lỗi in của M18). Bảng 3, hàng 24 in "M56"; Bảng 2 và 5 in "M53".
MAP_BANG2 = {"M!8": "M18"}
MAP_BANG3 = {"M56": "M53"}

# Cột Bảng 2 (CSV) -> tên ion/chỉ tiêu theo tiêu đề hàng 7 của trang Input.
CSV_TO_ION = {"pH": "pH", "Li": "Li", "Na": "Na", "K": "K", "Ca": "Ca", "Mg": "Mg", "SiO2": "SiO2",
              "B": "B", "CL": "Cl", "SO4": "SO4", "HCO3": "HCO3", "CO3": "CO3", "As": "As", "Fe": "Fe"}
# Cột nhập của trang Input (hàng 7: J=pH, K=Li, L=Na ...) và cột ẩn sao chép (hàng 7: AN=pH ...).
INP = {"pH": "J", "Li": "K", "Na": "L", "K": "M", "Ca": "N", "Mg": "O", "SiO2": "P", "B": "Q", "Cl": "R",
       "F": "S", "SO4": "T", "HCO3": "U", "CO3": "V", "NH4": "W", "As": "X", "Fe": "AC"}
HID = {"pH": "AN", "Li": "AO", "Na": "AP", "K": "AQ", "Ca": "AR", "Mg": "AS", "SiO2": "AT", "B": "AU",
       "Cl": "AV", "F": "AW", "SO4": "AX", "HCO3": "AY", "CO3": "AZ", "NH4": "BA", "As": "BB", "Fe": "BG"}
HANG0 = 8            # mẫu thứ nhất nằm ở hàng 8 của Input và Report
HANG_CUOI_BANG_TINH = 37   # bảng tính có 30 hàng dữ liệu (8..37)


# ------------------------------------------------------------------ tiện ích
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def so(x):
    """Đọc một ô CSV. Ô trống -> None. Dấu phẩy thập phân (M31) đổi thành dấu chấm khi đọc."""
    x = (x or "").strip()
    if not x:
        return None
    return float(x.replace(",", "."))


def doc_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ghi_csv(ten, cot, hang):
    with open(os.path.join(OUT, ten), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, lineterminator="\n")
        w.writeheader()
        for h in hang:
            w.writerow({c: h.get(c, "") for c in cot})


def f2(x):
    if x is None or x == "":
        return ""
    if isinstance(x, str):
        return x
    return "%.2f" % x


def f4(x):
    if x is None or x == "":
        return ""
    if isinstance(x, str):
        return x
    return "%.4f" % x


def f10(x):
    if x is None or x == "":
        return ""
    if isinstance(x, str):
        return x
    return "%.10g" % x


def vn(x, nd=2):
    """Số trong câu văn: dấu phẩy thập phân."""
    return ("%." + str(nd) + "f") % x if False else (("%." + str(nd) + "f") % x).replace(".", ",")


def la_loi(x):
    return isinstance(x, str) and x.startswith("#")


# ------------------------------------------------------------------ nhóm cân bằng điện tích
def nhom_cb(cb):
    """Ngưỡng đã chốt: |CB|<5 dùng; 5<=|CB|<=15 giữ, gắn cờ; |CB|>15 loại. (CB tính bằng %)"""
    if cb is None:
        return ""
    a = abs(cb)
    if a < 5:
        return "dùng"
    if a <= 15:
        return "giữ, gắn cờ"
    return "loại"


# ------------------------------------------------------------------ đọc dữ liệu bài
def doc_bang():
    b2 = doc_csv(os.path.join(IN, "bang2.csv"))
    b3 = doc_csv(os.path.join(IN, "bang3.csv"))
    b5 = doc_csv(os.path.join(IN, "bang5.csv"))
    assert len(b2) == len(b3) == len(b5) == 24
    mau = []
    for i in range(24):
        m2 = MAP_BANG2.get(b2[i]["sample"], b2[i]["sample"])
        m3 = MAP_BANG3.get(b3[i]["sample"], b3[i]["sample"])
        m5 = b5[i]["sample"]
        assert m2 == m3 == m5, (i, m2, m3, m5)
        v = {}
        for c, ion in CSV_TO_ION.items():
            v[ion] = so(b2[i][c])
        mau.append({"ma": m2, "ma_in_bang2": b2[i]["sample"], "ma_in_bang3": b3[i]["sample"],
                    "ma_in_bang5": b5[i]["sample"], "v": v, "surf_temp": so(b2[i]["surf_temp_C"]),
                    "b3": b3[i], "b5": b5[i], "b2": b2[i]})
    return mau


# ------------------------------------------------------------------ đọc bảng tính
class BangTinh:
    def __init__(self):
        self.sha = sha256(XLSX)
        self.wf = openpyxl.load_workbook(XLSX)                  # công thức
        self.wv = openpyxl.load_workbook(XLSX, data_only=True)  # giá trị lưu sẵn (chỉ để kiểm hằng số/hạt giống)
        self.inp = self.wf["Input"]
        self.rep = self.wf["Report"]
        self.ref = self.wf["Ref"]
        self.tg = self.wf["Tgrid"]
        self.kiem_tra_cot()

    def f(self, sheet, cell):
        v = self.wf[sheet][cell].value
        return v

    def kiem_tra_cot(self):
        """Hàng 5/7 của Input: cột ẩn sao chép đúng cột nhập (J=pH ... AC=Fe)."""
        for ion in HID:
            assert self.inp[HID[ion] + "5"].value == INP[ion], ion
            assert self.inp[HID[ion] + "7"].value == self.inp[INP[ion] + "7"].value, ion

    # ---- hằng số kiểm trong văn bản công thức
    def kiem_hang_so(self):
        """Mỗi hằng số dùng trong hàm Python phải nằm trong văn bản công thức của ô nguồn."""
        kt = [
            ("Report", "B8", ["731/(4.52-LOG(", "-273.15"]),
            ("Report", "C8", ["1000/(4.78-LOG(", "-273.15"]),
            ("Report", "D8", ["781/(4.51-LOG(", "-273.15"]),
            ("Report", "E8", ["1032/(4.69-LOG(", "-273.15"]),
            ("Report", "F8", ["0.00000031665", "0.00036686", "0.28831", "77.034", "42.198"]),
            ("Report", "G8", ["1522/(5.75-LOG(", "-273.15"]),
            ("Report", "H8", ["+2.06"]),
            ("Report", "I8", ["Input!AO8=0", "1647/(", "1.333*(", "+2.06)+2.47)-273.15"]),
            ("Report", "J8", ["H8>0", "I8<100", "1.333", "0.333"]),
            ("Report", "K8", ["Input!AP8=0", "1647/(", "J8*(", "+2.06)+2.47)-273.15"]),
            ("Report", "L8", ["0.08226*Input!AS8", "0.0499*Input!AR8", "0.02557*Input!AQ8", "100*("]),
            ("Report", "M8", ["L8<1.5", "0.01", "-1.03+59.971*LOG(L8)+145.05*", "36711", "16700000"]),
            ("Report", "N8", ["10.66-4.7415*(L8)+325.87*", "103200", "19680000", "16050000"]),
            ("Report", "O8", ["L8<5", "M8<0", "N8<0"]),
            ("Report", "P8", ["1217/(", "+1.483)-273.15"]),
            ("Report", "Q8", ["855.6/(", "+0.8573)-273.15"]),
            ("Report", "R8", ["1390/(1.75-LOG(", "-273.15"]),
            ("Report", "S8", ["883/(0.78-LOG(", "-273.15"]),
            ("Report", "T8", ["1178/(1.47-LOG(", "-273.15"]),
            ("Report", "U8", ["933/(0.993-LOG(", "-273.15"]),
            ("Report", "V8", ["4410/(13.95-LOG(", "^2/Input!AS8", "-273.15"]),
            ("Input", "BM8", ["0.992*10^(3-AN8)", "AN8=0"]),
            ("Input", "BM28", ["0.05372", "0.992*10^(3-AN28)", "0.14411", "0.0435", "0.02557", "0.0499",
                               "0.08226", "0.05544"]),
            ("Input", "BN28", ["0.02821", "0.05264", "0.02082", "0.01639", "0.03333"]),
            ("Input", "BO8", ["(BM8-BN8)/(BM8+BN8)"]),
            ("Ref", "D31", ["10^((1390/(B31+273))-1.75)"]),
            ("Ref", "G31", ["10^(4410/(B31+273)-14)"]),
        ]
        for sh, cell, parts in kt:
            txt = self.f(sh, cell)
            for p in parts:
                assert p in txt, "hằng số %r không có trong %s!%s: %s" % (p, sh, cell, txt)
        return len(kt)

    # ---- hệ số mg/kg -> meq/kg theo từng hàng
    def he_so_cb(self, r):
        """Hệ số cation/anion cho hàng r của Input!BM, BN.
        Hàng 8..27: đọc ở hàng 6 (Input!AO6:BG6). Hàng 28..37: số nhập thẳng trong công thức BM/BN."""
        cat_cols = ["AO", "AP", "AQ", "AR", "AS", "BA", "BG"]
        an_cols = ["AV", "AW", "AX", "AY", "AZ"]
        if r <= 27:
            fac = {c: float(self.inp[c + "6"].value) for c in cat_cols + an_cols}
            nguon = "Input!%s6" % "/".join(cat_cols[:1]) + ".."
        else:
            fac = {}
            tm = self.f("Input", "BM%d" % r)
            tn = self.f("Input", "BN%d" % r)
            for c in cat_cols:
                mm = re.search(r"ABS\(%s%d\)\*([0-9.]+)" % (c, r), tm)
                fac[c] = float(mm.group(1))
            for c in an_cols:
                mm = re.search(r"ABS\(%s%d\)\*([0-9.]+)" % (c, r), tn)
                fac[c] = float(mm.group(1))
            nguon = "số nhập thẳng trong Input!BM%d, BN%d" % (r, r)
        return fac, nguon


# ------------------------------------------------------------------ bản Python của bảng tính
def hang_an(v):
    """Cột ẩn AH..BK của Input: ABS(INDIRECT(cột nhập)); pH (AN) không lấy ABS. Ô trống = 0."""
    h = {}
    for ion, col in HID.items():
        x = v.get(ion)
        if x is None:
            x = 0.0
        h[col] = x if ion == "pH" else abs(x)
    h["AM"] = 0.0   # Input!AM = Steam Fraction (cột I), để trống = 0
    return h


def cb_bang_tinh(bt, h, r, fe_chuan=False):
    """Input!BM{r}, BN{r}, BO{r}. fe_chuan=True: dùng hệ số hàng 6 cho mọi hàng (kiểm độ nhạy)."""
    fac, nguon = bt.he_so_cb(r)
    if fe_chuan and r > 27:
        fac, nguon = bt.he_so_cb(8)
    cat = {}
    for c in ["AO", "AP", "AQ", "AR", "AS", "BA", "BG"]:
        cat[c] = abs(h[c]) * fac[c]
    an = {}
    for c in ["AV", "AW", "AX", "AY", "AZ"]:
        an[c] = abs(h[c]) * fac[c]
    # H+ : Input!BM: 0.992*10^(3-AN) khi AN (pH) khác 0
    hp = 0.0 if h["AN"] == 0 else 0.992 * math.pow(10, 3 - h["AN"])
    bm = sum(cat.values()) + hp
    bn = sum(an.values())
    bo = None if bm == 0 else (bm - bn) / (bm + bn)
    return {"BM": bm, "BN": bn, "BO": bo, "cat": cat, "an": an, "Hp": hp, "nguon_he_so": nguon}


def lg(x):
    return math.log10(x)


def thu(fn):
    try:
        return fn()
    except (ValueError, ZeroDivisionError, OverflowError):
        return "#NUM!"


def report_bang_tinh(h):
    """Report!B{r}:V{r} theo công thức hàng 8..37 (xem input/phuong-trinh-bang-tinh.md).
    Trả về dict cột -> số hoặc chuỗi lỗi. Quy ước của bảng tính: thiếu dữ liệu -> 0 (IF(...=0,0,...))."""
    AT, AP, AQ, AR, AS, AO = h["AT"], h["AP"], h["AQ"], h["AR"], h["AS"], h["AO"]
    R = {}
    # Report!B..G: nhiệt kế silic. Điều kiện IF(Input!AT=0,0,...)
    R["B"] = 0.0 if AT == 0 else thu(lambda: 731 / (4.52 - lg(AT)) - 273.15)                  # Amorphous silica
    R["C"] = 0.0 if AT == 0 else thu(lambda: 1000 / (4.78 - lg(AT)) - 273.15)                 # Alpha cristobalite
    R["D"] = 0.0 if AT == 0 else thu(lambda: 781 / (4.51 - lg(AT)) - 273.15)                  # Beta cristobalite
    R["E"] = 0.0 if AT == 0 else thu(lambda: 1032 / (4.69 - lg(AT)) - 273.15)                 # Chalcedony conductive
    R["F"] = 0.0 if AT == 0 else thu(lambda: 0.00000031665 * AT ** 3 - 0.00036686 * AT ** 2    # Quartz conductive
                                     + 0.28831 * AT + 77.034 * lg(AT) - 42.198)
    R["G"] = 0.0 if AT == 0 else thu(lambda: 1522 / (5.75 - lg(AT)) - 273.15)                 # Quartz adiabatic
    # H: log(Ca^.5/Na)+2.06 (không có IF bảo vệ)
    R["H"] = thu(lambda: lg(math.sqrt(AR) / AP) + 2.06)
    # I: T beta = 4/3; điều kiện IF(Input!AO=0,...)  <- AO là Li (quan sát: không phải AP là Na)
    def I():
        if AO == 0:
            return 0.0
        return 1647 / (lg(AP / AQ) + 1.333 * (lg(math.sqrt(AR) / AP) + 2.06) + 2.47) - 273.15
    R["I"] = thu(I)
    # J: beta
    if la_loi(R["H"]) or la_loi(R["I"]):
        R["J"] = "#NUM!"
    else:
        R["J"] = 1.333 if (R["H"] > 0 and R["I"] < 100) else 0.333
    # K: Na-K-Ca
    def K():
        if AP == 0:
            return 0.0
        return 1647 / (lg(AP / AQ) + R["J"] * (lg(math.sqrt(AR) / AP) + 2.06) + 2.47) - 273.15
    R["K"] = "#NUM!" if la_loi(R["J"]) else thu(K)
    # L: R factor Mg (%)
    def L():
        if AP == 0:
            return 0.0
        return 100 * (0.08226 * AS / (0.08226 * AS + 0.0499 * AR + 0.02557 * AQ))
    R["L"] = thu(L)
    Lv, Kv = R["L"], R["K"]

    def M():
        if Lv == 0:
            return 0.0
        if Lv < 1.5:
            return 0.01
        lL = lg(Lv)
        return (-1.03 + 59.971 * lL + 145.05 * (lL ** 2) - 36711 * (lL ** 2) / (Kv + 273)
                - 16700000 * lL / ((Kv + 273) ** 2))

    def N():
        if Lv == 0:
            return 0.0
        if Lv < 1.5:
            return 0.01
        lL = lg(Lv)
        return (10.66 - 4.7415 * Lv + 325.87 * lL ** 2 - 103200 * (lL ** 2) / (Kv + 273)
                - 19680000 * (lL ** 2) / ((Kv + 273) ** 2) + 16050000 * (lL ** 3) / ((Kv + 273) ** 2))
    if la_loi(Lv) or la_loi(Kv):
        R["M"] = R["N"] = R["O"] = "#NUM!"
    else:
        R["M"] = thu(M)
        R["N"] = thu(N)
        if la_loi(R["M"]) or la_loi(R["N"]):
            R["O"] = "#NUM!"
        elif Kv == 0:
            R["O"] = 0.0
        elif Lv < 5:
            R["O"] = Kv if R["M"] < 0 else Kv - R["M"]
        else:
            R["O"] = Kv if R["N"] < 0 else Kv - R["N"]
    # P..U: Na/K
    R["P"] = 0.0 if AP == 0 else thu(lambda: 1217 / (lg(AP / AQ) + 1.483) - 273.15)            # Fournier 1979
    R["Q"] = 0.0 if AP == 0 else thu(lambda: 855.6 / (lg(AP / AQ) + 0.8573) - 273.15)          # Truesdell 1976
    R["R"] = 0.0 if AP == 0 else thu(lambda: 1390 / (1.75 - lg(AQ / AP)) - 273.15)             # Giggenbach 1988
    R["S"] = 0.0 if AP == 0 else thu(lambda: 883 / (0.78 - lg(AQ / AP)) - 273.15)              # Tonani 1980
    R["T"] = 0.0 if AP == 0 else thu(lambda: 1178 / (1.47 - lg(AQ / AP)) - 273.15)             # Nieva & Nieva 1987
    R["U"] = 0.0 if AP == 0 else thu(lambda: 933 / (0.993 - lg(AQ / AP)) - 273.15)             # Arnorsson 1983
    # V: K/Mg Giggenbach 1986. Điều kiện IF(Input!AQ=0,0,...)
    R["V"] = 0.0 if AQ == 0 else thu(lambda: 4410 / (13.95 - lg(AQ ** 2 / AS)) - 273.15)
    return R


# tên cột Report (hàng 7) -> tên cột CSV
REPORT_COT = [
    ("B", "amorphous_silica", "silic"), ("C", "alpha_cristobalite", "silic"), ("D", "beta_cristobalite", "silic"),
    ("E", "chalcedony_conductive", "silic"), ("F", "quartz_conductive", "silic"), ("G", "quartz_adiabatic", "silic"),
    ("H", "chi_so_log_Ca05_Na_cong_2.06", "phu"), ("I", "T_beta_4_3", "phu"), ("J", "beta", "phu"),
    ("K", "Na_K_Ca", "nhiet"), ("L", "R_Mg_pct", "phu"), ("M", "dT_R_nho_hon_5", "phu"),
    ("N", "dT_R_lon_hon_5", "phu"), ("O", "Na_K_Ca_hieu_chinh_Mg", "nhiet"),
    ("P", "NaK_Fournier1979", "nhiet"), ("Q", "NaK_Truesdell1976", "nhiet"), ("R", "NaK_Giggenbach1988", "nhiet"),
    ("S", "NaK_Tonani1980", "nhiet"), ("T", "NaK_NievaNieva1987", "nhiet"), ("U", "NaK_Arnorsson1983", "nhiet"),
    ("V", "KMg_Giggenbach1986", "nhiet"),
]
TEN_COT = {c: n for c, n, _ in REPORT_COT}
SILIC = ["B", "C", "D", "E", "F", "G"]
# Tên đầy đủ (trích hàng 7 của Report, đọc lúc chạy)


# ------------------------------------------------------------------ Na-K-Mg: toạ độ và hai đường
def nkm_toa_do(h, bt):
    """Input!CS..CW hàng r: ((1-AM)*AP*CS6)/(...). CS6=1, CT6=10, CU6=1000 (Input!CS6:CU6)."""
    m1, m2, m3 = [float(bt.inp[c + "6"].value) for c in ("CS", "CT", "CU")]
    a = (1 - h["AM"]) * h["AP"] * m1
    k = (1 - h["AM"]) * h["AQ"] * m2
    m = math.pow((1 - h["AM"]) * h["AS"], 0.5) * m3
    s = a + k + m
    ca, ck, cm = a / s, k / s, m / s
    return {"CS": ca, "CT": ck, "CU": cm, "CV": 0.5774 * ca + 1.1547 * cm, "CW": ca}


def nkm_duong(bt):
    """Hai đường của tam giác Na-K-Mg trong trang ẩn Ref (theo bản v3 không chính thức).
    Đường cân bằng hoàn toàn : Ref!AK31:AO50 (toạ độ X,Y: AN, AO). Biểu đồ Tnkm vẽ AN32:AO50 (chuỗi 'Equilibration line').
    Đường nước chưa trưởng thành: Ref!AP31:AT50 (X,Y: AS, AT), hệ số Ref!AQ30 = 0.08 (chuỗi 'immature waters').
    Hàng 31..49: nhiệt độ ở Ref!B31:B49; D = Na, E = K (=1), G = Mg theo Ref!D31, G31. Hàng 50: đỉnh K."""
    ref = bt.ref
    m1, m2, m3 = [float(bt.inp[c + "6"].value) for c in ("CS", "CT", "CU")]
    assert (ref["AK3"].value, ref["AL3"].value, ref["AM3"].value) == ("=Input!CS6", "=Input!CT6", "=Input!CU6")
    he = float(ref["AQ30"].value)
    T, full, imm, tab = [], [], [], []
    for r in range(31, 50):
        t = float(ref["B%d" % r].value)
        assert float(ref["E%d" % r].value) == 1.0
        tk = t + 273
        na = math.pow(10, (1390 / tk) - 1.75)       # Ref!D
        k_ = 1.0                                    # Ref!E
        mg = math.pow(10, 4410 / tk - 14)           # Ref!G
        # đường cân bằng hoàn toàn: Ref!AK,AL,AM
        a, k, m = na * m1, k_ * m2, math.sqrt(mg) * m3
        s = a + k + m
        pf = (a / s, k / s, m / s)
        # đường chưa trưởng thành: Ref!AP,AQ,AR (Na và K nhân he)
        a2, k2 = na * he * m1, k_ * he * m2
        s2 = a2 + k2 + m
        pi = (a2 / s2, k2 / s2, m / s2)
        T.append(t)
        full.append((r,) + pf)
        imm.append((r,) + pi)
        tab.append({"hang": r, "T": t, "AK": pf[0], "AL": pf[1], "AM": pf[2],
                    "AN": 0.5774 * pf[0] + 1.1547 * pf[2], "AO": pf[0],
                    "AP": pi[0], "AQ": pi[1], "AR": pi[2],
                    "AS": 0.5774 * pi[0] + 1.1547 * pi[2], "AT": pi[0]})
    # hàng 50: đỉnh K (giá trị hằng trong bảng tính)
    r = 50
    pf = (float(ref["AK50"].value), float(ref["AL50"].value), float(ref["AM50"].value))
    pi = (float(ref["AP50"].value), float(ref["AQ50"].value), float(ref["AR50"].value))
    full.append((r,) + pf)
    imm.append((r,) + pi)
    tab.append({"hang": r, "T": None, "AK": pf[0], "AL": pf[1], "AM": pf[2],
                "AN": 0.5774 * pf[0] + 1.1547 * pf[2], "AO": pf[0],
                "AP": pi[0], "AQ": pi[1], "AR": pi[2],
                "AS": 0.5774 * pi[0] + 1.1547 * pi[2], "AT": pi[0]})
    # đường cân bằng hoàn toàn như biểu đồ vẽ: từ hàng 32; đường chưa trưởng thành: từ hàng 31
    full_vẽ = [p for p in full if p[0] >= 32]
    imm_vẽ = list(imm)
    return {"full": full_vẽ, "imm": imm_vẽ, "tab": tab, "he": he}


def m_tai_rho(duong, rho):
    """Giao điểm của tia từ đỉnh sqrt(Mg) qua mẫu (tỉ lệ K/(Na+K) = rho không đổi) với đường gấp khúc.
    Mỗi đoạn là đoạn thẳng trong tam giác (giữa hai điểm đã tính trong bảng tính).
    Trả về phần sqrt(Mg) (toạ độ m) tại giao điểm, hoặc None nếu rho ngoài phạm vi đường."""
    kq = []
    for (r1, a1, k1, m1), (r2, a2, k2, m2) in zip(duong[:-1], duong[1:]):
        f1 = k1 - rho * (a1 + k1)
        f2 = k2 - rho * (a2 + k2)
        if f1 == 0:
            kq.append(m1)
        elif f1 * f2 < 0 or f2 == 0:
            u = f1 / (f1 - f2)
            kq.append(m1 + u * (m2 - m1))
    if not kq:
        return None
    return kq[0] if len(set(round(x, 12) for x in kq)) == 1 else kq[0]


def phan_loai_nkm(duongs, tdo):
    ca, ck, cm = tdo["CS"], tdo["CT"], tdo["CU"]
    rho = ck / (ca + ck)
    mf = m_tai_rho(duongs["full"], rho)
    mi = m_tai_rho(duongs["imm"], rho)
    if mf is None or mi is None:
        return rho, mf, mi, "chưa phân loại được (K/(Na+K) ngoài phạm vi hai đường)"
    if cm <= mf:
        pl = "cân bằng hoàn toàn (trên hoặc phía Na-K của đường cân bằng hoàn toàn)"
    elif cm <= mi:
        pl = "cân bằng một phần"
    else:
        pl = "chưa trưởng thành (ngoài đường nước chưa trưởng thành, phía góc sqrt(Mg))"
    return rho, mf, mi, pl


# ------------------------------------------------------------------ thống kê so sánh
def nhom_chenh(d):
    a = abs(d)
    if a < 1:
        return "< 1 °C"
    if a <= 5:
        return "1-5 °C"
    return "> 5 °C"


def thong_ke(ds):
    """ds: list (mau, chenh). Trả về dict thống kê."""
    n = len(ds)
    if n == 0:
        return {"n": 0}
    ab = [abs(d) for _, d in ds]
    imax = max(range(n), key=lambda i: ab[i])
    return {"n": n, "tb_co_dau": sum(d for _, d in ds) / n, "tb_tuyet_doi": sum(ab) / n, "max": ab[imax],
            "mau_max": ds[imax][0], "khop_lam_tron": sum(1 for x in ab if x <= 0.1 + 1e-9),
            "n_lt1": sum(1 for x in ab if x < 1), "n_1_5": sum(1 for x in ab if 1 <= x <= 5),
            "n_gt5": sum(1 for x in ab if x > 5)}


def doc_khoang(s):
    """'160-200' -> (160.0, 200.0); số đơn -> (x, x); trống -> None; trả về (loai, lo, hi)."""
    s = (s or "").strip()
    if not s:
        return ("trống", None, None)
    m = re.fullmatch(r"([0-9.]+)\s*-\s*([0-9.]+)", s)
    if m:
        return ("khoảng", float(m.group(1)), float(m.group(2)))
    return ("số", float(s), float(s))


# ------------------------------------------------------------------ phương trình -> md
def viet_phuong_trinh(bt, nkm, thong_tin_chart):
    wf = bt.wf
    inp, rep, ref, tg = bt.inp, bt.rep, bt.ref, bt.tg
    L = []
    w = L.append
    w("# Phương trình của bảng tính Powell & Cumming (%s)" % NHAN_V3)
    w("")
    w("Tệp này do `tinh.py` sinh ra từ chính bảng tính. Mọi công thức chép nguyên văn từ ô nguồn. "
      "Không có phương trình hay hằng số nào viết theo trí nhớ.")
    w("")
    w("**Cảnh báo nguồn.** Bảng tính là `data/liquid-analysis-v3-powell-cumming-2010-KHONG-CHINH-THUC.xlsx` "
      "(SHA-256 `%s`). Đây là bản v3 KHÔNG CHÍNH THỨC, tải từ Scribd. Tác giả tạo tệp là Thomas S. Powell; "
      "người lưu cuối là người khác (xem `data/NGUON-TAI.md`). Bài Powell & Cumming 2010 mô tả bản v1, "
      "nên v3 có thể khác. Chưa đối chiếu được với bản chính thức." % bt.sha)
    w("")
    w("Quy ước: `Trang!Ô` là tên trang tính và ô. Hàng 8 là hàng mẫu đầu tiên. Công thức các hàng 9..37 giống hàng 8 "
      "(đổi số hàng), trừ chỗ ghi rõ ở mục Quan sát.")
    w("")
    w("## 1. Hệ số mg/kg sang meq (Input hàng 6)")
    w("")
    w("Ô `Input!AL6` ghi: `%s`. Các hệ số:" % inp["AL6"].value)
    w("")
    w("| Ô | Cột nhập | Ion (Input hàng 7) | Hệ số |")
    w("| --- | --- | --- | --- |")
    for c in ["AO", "AP", "AQ", "AR", "AS", "AV", "AW", "AX", "AY", "AZ", "BA", "BG"]:
        w("| `Input!%s6` | %s | %s | %s |" % (c, inp[c + "5"].value, inp[c + "7"].value, inp[c + "6"].value))
    w("")
    w("Hàm Python: `BangTinh.he_so_cb`, `cb_bang_tinh`. Hàng 28..37 không đọc hàng 6 mà nhập thẳng số vào công thức "
      "(xem Quan sát 1).")
    w("")
    w("## 2. Cột ẩn sao chép ô nhập (Input!AH:BK)")
    w("")
    w("Hàng 5 của Input ghi cột nguồn (ví dụ `Input!AN5` = `%s`, `Input!AO5` = `%s`). Công thức mẫu:" %
      (inp["AN5"].value, inp["AO5"].value))
    w("")
    w("```")
    for c in ["AL8", "AM8", "AN8", "AO8", "AP8", "AT8", "BG8"]:
        w("Input!%s  %s" % (c, inp[c].value))
    w("```")
    w("")
    w("Ý nghĩa: cột AN..BK lấy giá trị ô nhập cùng hàng; cột từ AO trở đi lấy ABS (số âm là giới hạn phát hiện). "
      "Ô nhập trống cho giá trị 0. Hàm Python: `hang_an`.")
    w("")
    w("## 3. Cân bằng điện tích (Input!BM, BN, BO)")
    w("")
    w("```")
    for c in ["BM7", "BM8", "BN7", "BN8", "BO7", "BO8", "BM28", "BN28"]:
        w("Input!%s  %s" % (c, inp[c].value))
    w("```")
    w("")
    w("- Cation: Li, Na, K, Ca, Mg, NH4, Fe và H+ (H+ = 0.992*10^(3-pH) khi có pH).")
    w("- Anion: Cl, F, SO4, HCO3, CO3.")
    w("- BO = (BM-BN)/(BM+BN), là tỉ số (nhân 100 để ra %). Hàm Python: `cb_bang_tinh`.")
    w("")
    w("## 4. Nhiệt kế (trang Report)")
    w("")
    w("Hàng 7 là tiêu đề cột; hàng 8 là công thức. Mỗi dòng dưới đây là `Report!<cột>8` kèm hàm Python.")
    w("")
    w("```")
    w("Report!A8  %s" % rep["A8"].value)
    for col, ten, _ in REPORT_COT:
        w("")
        w("Report!%s7  [%s]" % (col, str(rep[col + "7"].value).replace("  ", " ").strip()))
        w("Report!%s8  %s" % (col, rep[col + "8"].value))
    w("```")
    w("")
    w("Hàm Python: `report_bang_tinh` (một nhánh cho mỗi cột). Quy ước của bảng tính: thiếu dữ liệu thì ô bằng 0. "
      "Báo cáo của chúng tôi ghi 'không có silica' thay cho số 0 ở mẫu không có SiO2.")
    w("")
    w("## 5. Toạ độ tam giác Na-K-Mg (Input!CS:CW)")
    w("")
    w("```")
    for c in ["CS3", "CT3", "CU3", "CS6", "CT6", "CU6", "CS8", "CT8", "CU8", "CV8", "CW8"]:
        w("Input!%s  %s" % (c, inp[c].value))
    w("```")
    w("")
    w("Hệ số `Input!CS6:CU6` = 1, 10, 1000 (tức Na/1000 : K/100 : sqrt(Mg)). Hàm Python: `nkm_toa_do`.")
    w("")
    w("## 6. Khảo sát trang ẩn Tgrid và Ref (đường Na-K-Mg)")
    w("")
    w("**Tgrid** (ẩn). Chỉ chứa dữ liệu lưới tam giác: đường viền (`Tgrid!A5:B8`), lưới phần trăm A, B, C "
      "(`Tgrid!D5:Q22`), lưới tam giác dạng cation (`Tgrid!D35:Q42`) và anion (`Tgrid!D46:Q53`), lưới Piper "
      "(`Tgrid!D58:L65`). KHÔNG có đường cân bằng hoàn toàn và KHÔNG có ranh giới nước chưa trưởng thành.")
    w("")
    w("**Ref** (ẩn). Có cả hai đường, ở dạng công thức:")
    w("")
    w("| Nội dung | Ô | Ghi chú |")
    w("| --- | --- | --- |")
    w("| Nhiệt độ các điểm | `Ref!B31:B49` | %s °C; hàng 50 không có nhiệt độ (đỉnh K) |" %
      ", ".join("%g" % float(ref["B%d" % r].value) for r in range(31, 50)))
    w("| Na theo nhiệt độ (K = 1) | `Ref!D31:D49` | `%s` |" % ref["D31"].value)
    w("| K | `Ref!E31:E49` | hằng 1 |")
    w("| Mg theo nhiệt độ | `Ref!G31:G49` | `%s` |" % ref["G31"].value)
    w("| Đường cân bằng hoàn toàn: phần Na, K, sqrt(Mg) | `Ref!AK31:AM50` | `%s` |" % ref["AK31"].value)
    w("| Đường cân bằng hoàn toàn: toạ độ X, Y | `Ref!AN31:AO50` | `%s` ; `%s` |" % (ref["AN31"].value, ref["AO31"].value))
    w("| Hệ số của đường chưa trưởng thành | `Ref!AP30:AQ30` | ô AP30 = `%s`, ô AQ30 = %s |" %
      (ref["AP30"].value, ref["AQ30"].value))
    w("| Đường chưa trưởng thành: phần Na, K, sqrt(Mg) | `Ref!AP31:AR50` | `%s` |" % ref["AP31"].value)
    w("| Đường chưa trưởng thành: toạ độ X, Y | `Ref!AS31:AT50` | `%s` ; `%s` |" % (ref["AS31"].value, ref["AT31"].value))
    w("| Đỉnh K (hàng cuối của cả hai đường) | `Ref!AK50:AT50` | hằng số: AK50=0, AL50=1, AM50=0; AP50=0, AQ50=1, AR50=0 |")
    w("")
    w("Nhãn của hai đường nằm ở chuỗi dữ liệu của biểu đồ, không nằm ở ô:")
    w("")
    for t in thong_tin_chart:
        w("- %s" % t)
    w("")
    w("Cách đọc: đường 'Equilibration line' là đường cân bằng hoàn toàn (Na/K theo `1390/(T+273)-1.75`, K/Mg theo "
      "`4410/(T+273)-14`). Đường 'immature waters' có cùng tỉ lệ K/Na nhưng nhân Na và K với 0.08 trước khi chuẩn hoá, "
      "nên nằm gần góc sqrt(Mg) hơn. Hệ số 0.08 lấy từ bảng tính (%s). Hình 3 của báo cáo UNU-GTP số 17 (tr. 406) cũng vẽ "
      "đường 'Immature waters'; agent kiểm đối chiếu bằng mắt thấy đỉnh đường này khoảng 0,21 trên trục Na và đỉnh đường "
      "cân bằng khoảng 0,56, gần với 0,21 và 0,57 của bảng tính. Chưa đo tọa độ trên hình, nên hệ số 0.08 mới được "
      "ủng hộ ở mức bằng mắt." % NHAN_V3)
    w("")
    w("Hàm Python: `nkm_duong` (dựng lại hai đường từ công thức Ref), `phan_loai_nkm`.")
    w("")
    w("## 7. Quan sát về bảng tính (ghi lại, không sửa)")
    w("")
    w("1. **Hệ số Fe đổi theo hàng.** `Input!BM8:BM27` dùng `BG$6` = %s cho Fe; "
      "`Input!BM28:BM37` nhập thẳng `0.05372`. Các hệ số còn lại giống nhau. "
      "(Suy luận, chưa có nguồn: 0.03581 và 0.05372 lần lượt là 2/55.845 và 3/55.845, tức Fe2+ và Fe3+.) "
      "Mẫu thứ 21..24 (hàng 28..31) của chúng ta bị ảnh hưởng. Ảnh hưởng nhỏ; xem cột độ nhạy trong "
      "`ket-qua/can-bang-dien-tich.csv`." % inp["BG6"].value)
    w("2. **`Report!I8` dùng điều kiện `Input!AO8=0` (Li)** thay vì `AP8` (Na). Dữ liệu Bảng 2 có Li ở cả 24 mẫu, "
      "nên không ảnh hưởng kết quả của chúng ta. Nếu thiếu Li, `I` bằng 0 và hệ số beta chọn nhánh 1.333.")
    w("3. **Cột tên mẫu lệch một hàng.** `Report!A8` đọc `Input!A9` (công thức `INDIRECT(\"Input!R\"&CELL(\"row\",A9)...)`). "
      "Trong bảng tính gốc tên 'FM-1' nằm ở `Input!A9` còn dữ liệu của nó ở hàng 8. Bản sao kiểm chéo ghi tên ở `A(r+1)`.")
    w("4. **Report không áp hệ số hơi.** Trang Info nói hệ số hơi (Input!I) được áp cho giá trị nhiệt kế, nhưng công thức "
      "Report dùng thẳng `Input!AT`, `AP`, `AQ`... không nhân (1-AM). Bảng 2 không có phần hơi, nên không ảnh hưởng.")
    w("5. **`Report!O` (Na-K-Ca hiệu chỉnh Mg) dùng nhánh R>5 cho mọi R từ 5 trở lên**, không giới hạn trên. Chỉ ghi lại.")
    w("6. **Công thức `Input!DL8` (cột Piper) tham chiếu `$AY88`** (hàng +80) thay vì `$AY8`. Cột này không dùng ở "
      "bước 2-5. Chỉ ghi lại.")
    w("7. **Quartz conductive (`Report!F`)** là đa thức theo `Input!DC7` ghi chú 'Fournier & Potter 1982'. "
      "Các ô khác không ghi nguồn tài liệu ngoài tên nhiệt kế ở hàng 7.")
    w("8. **Trang Info** nói Report có 'Na-K-Ca' và 'Na/K' thêm ở v3 và sửa hiệu chỉnh Mg ở v2/v3. Đó là lịch sử do "
      "người viết bảng tính ghi, chưa kiểm được.")
    w("")
    return "\n".join(L) + "\n"


def thong_tin_chart_nkm(path):
    """Đọc trong xlsx (là tệp zip) các chuỗi 'Equilibration line' và 'immature waters' và trang đồ thị chứa chúng."""
    kq = []
    z = zipfile.ZipFile(path)
    names = z.namelist()
    wbx = z.read("xl/workbook.xml").decode("utf8")
    rels = z.read("xl/_rels/workbook.xml.rels").decode("utf8")
    rid2target = dict(re.findall(r'<Relationship Id="(rId\d+)"[^>]*?Target="([^"]+)"', rels))
    rid2target.update({a: b for b, a in re.findall(r'<Relationship [^>]*?Target="([^"]+)"[^>]*?Id="(rId\d+)"', rels)})
    sheets = re.findall(r'<sheet name="([^"]+)"[^>]*?r:id="(rId\d+)"', wbx)
    for name, rid in sheets:
        tgt = rid2target.get(rid, "")
        if "chartsheets/" not in tgt:
            continue
        cs = tgt.split("/")[-1]
        crel = "xl/chartsheets/_rels/%s.rels" % cs
        if crel not in names:
            continue
        dr = re.findall(r'Target="\.\./drawings/([^"]+)"', z.read(crel).decode("utf8"))
        for d in dr:
            drel = "xl/drawings/_rels/%s.rels" % d
            if drel not in names:
                continue
            for ch in re.findall(r'Target="\.\./charts/([^"]+)"', z.read(drel).decode("utf8")):
                t = z.read("xl/charts/" + ch).decode("utf8")
                for s in re.findall(r"<c:ser>.*?</c:ser>", t, flags=re.S):
                    tx = re.search(r"<c:tx>(.*?)</c:tx>", s, flags=re.S)
                    nm = re.findall(r"<c:v>(.*?)</c:v>", tx.group(1)) if tx else []
                    if nm and nm[0] in ("Equilibration line", "immature waters"):
                        refs = [x for x in re.findall(r"<c:f>(.*?)</c:f>", s) if ":" in x]
                        sm = re.findall(r'<c:smooth val="(\d)"/>', s)
                        kq.append("Trang đồ thị `%s` (xl/charts/%s), chuỗi '%s': %s%s" %
                                  (name, ch, nm[0], ", ".join(x.replace("$", "") for x in refs),
                                   "; đường vẽ làm mượt (smooth)" if sm and sm[0] == "1" else ""))
    return kq


# ------------------------------------------------------------------ kiểm chéo LibreOffice
def tao_ban_sao(bt, mau, path):
    """Ghi dữ liệu Bảng 2 vào BẢN SAO của bảng tính (không sửa tệp gốc trong data/)."""
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["Input"]
    for r in range(HANG0, HANG_CUOI_BANG_TINH + 1):
        for c in range(1, 34):        # A..AG: vùng nhập
            cell = ws.cell(r, c)
            assert not (isinstance(cell.value, str) and cell.value.startswith("=")), cell.coordinate
            cell.value = None
    for i, m in enumerate(mau):
        r = HANG0 + i
        ws["A%d" % (r + 1)].value = m["ma"]       # Report!A{r} đọc Input!A{r+1}
        ws["D%d" % r].value = m["ma"]
        if m["surf_temp"] is not None:
            ws["H%d" % r].value = m["surf_temp"]
        for ion, x in m["v"].items():
            if x is not None:
                ws["%s%d" % (INP[ion], r)].value = x
    wb.save(path)


def chay_lo(path_in, outdir):
    soffice = shutil.which("soffice") or "/usr/bin/soffice"
    if not os.path.exists(soffice):
        return None, "không tìm thấy soffice"
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as prof:
        cmd = [soffice, "-env:UserInstallation=file://" + prof, "--headless", "--norestore", "--calc",
               "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", outdir, path_in]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        except Exception as e:  # noqa
            return None, "lỗi khi chạy soffice: %r" % (e,)
    out = os.path.join(outdir, os.path.basename(path_in))
    if p.returncode != 0 or not os.path.exists(out):
        return None, "soffice trả mã %s; stderr: %s" % (p.returncode, p.stderr.strip()[:300])
    return out, (p.stdout + p.stderr).strip()[:200]


def lo_version():
    soffice = shutil.which("soffice") or "/usr/bin/soffice"
    try:
        return subprocess.run([soffice, "--version"], capture_output=True, text=True, timeout=120).stdout.strip()
    except Exception:  # noqa
        return "không đọc được"


def so_khop(a, b):
    """a: số Python; b: giá trị LibreOffice. Trả về (chenh_tuyet_doi hoặc None, ket_luan)."""
    if isinstance(a, str) or a is None:
        # Python báo lỗi hoặc trống
        if isinstance(b, str) and isinstance(a, str):
            return None, "khớp (cùng lỗi)" if (b.startswith("#") or b.startswith("Err")) else "lệch (chuỗi)"
        if a is None and (b is None or b == ""):
            return None, "khớp (cùng trống)"
        return None, "lệch (Python %r, LibreOffice %r)" % (a, b)
    if b is None or isinstance(b, str):
        return None, "lệch (Python %r, LibreOffice %r)" % (a, b)
    d = abs(a - b)
    return d, ("khớp" if d <= 1e-9 * max(1.0, abs(a)) else "LỆCH")


# ------------------------------------------------------------------ chương trình chính
def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(LODIR, exist_ok=True)
    assert sha256(XLSX) == XLSX_SHA_GHI_TRONG_NGUON_TAI, "SHA-256 bảng tính khác với data/NGUON-TAI.md"
    bt = BangTinh()
    n_kt = bt.kiem_hang_so()
    mau = doc_bang()
    sha_in = {n: sha256(os.path.join(IN, n)) for n in ("bang2.csv", "bang3.csv", "bang5.csv")}

    # ---- chạy bản Python, mẫu i ở hàng 8+i
    kq = []
    for i, m in enumerate(mau):
        r = HANG0 + i
        h = hang_an(m["v"])
        cb = cb_bang_tinh(bt, h, r)
        cb_fe = cb_bang_tinh(bt, h, r, fe_chuan=True)
        rp = report_bang_tinh(h)
        td = nkm_toa_do(h, bt)
        kq.append({"i": i, "r": r, "m": m, "h": h, "cb": cb, "cb_fe": cb_fe, "rep": rp, "nkm": td})
    duong = nkm_duong(bt)

    # ---- phân loại Na-K-Mg
    for k in kq:
        k["rho"], k["mf"], k["mi"], k["pl"] = phan_loai_nkm(duong, k["nkm"])

    # ---- nhóm cân bằng điện tích
    prior = {}
    if os.path.exists(PRIOR_CSV):
        for row in doc_csv(PRIOR_CSV):
            prior[row["mau"]] = row
    for k in kq:
        k["cb_pct"] = None if k["cb"]["BO"] is None else 100 * k["cb"]["BO"]
        k["nhom"] = nhom_cb(k["cb_pct"])
        k["cb_fe_pct"] = None if k["cb_fe"]["BO"] is None else 100 * k["cb_fe"]["BO"]
        k["nhom_fe"] = nhom_cb(k["cb_fe_pct"])
        k["cb_tg"] = so(k["m"]["b3"]["ionic_balance"])
        k["nhom_tg"] = nhom_cb(k["cb_tg"])
        p = prior.get(k["m"]["ma"])
        k["cb_truoc"] = float(p["CB_A_pct"]) if p else None
        k["nhom_truoc"] = nhom_cb(k["cb_truoc"]) if p else ""
        k["trang_thai"] = ("loại theo cân bằng điện tích" if k["nhom"] == "loại" else k["nhom"])
        # độ nhạy: cùng công thức bảng tính nhưng để trống cột CO3 (nếu cột CO3 của Bảng 2 trùng độ kiềm với HCO3)
        hn = dict(k["h"])
        hn["AZ"] = 0.0
        cn = cb_bang_tinh(bt, hn, k["r"])
        k["cb_nc_pct"] = 100 * cn["BO"]
        k["nhom_nc"] = nhom_cb(k["cb_nc_pct"])

    # =========================== can-bang-dien-tich.csv
    cot_cb = ["mau", "ma_in_bang2", "ma_in_bang3", "hang_trong_bang_tinh",
              "meq_Li", "meq_Na", "meq_K", "meq_Ca", "meq_Mg", "meq_NH4", "meq_Fe", "meq_H_theo_pH",
              "tong_cation_BM_meq", "meq_Cl", "meq_F", "meq_SO4", "meq_HCO3", "meq_CO3", "tong_anion_BN_meq",
              "CB_bang_tinh_pct", "nhom_theo_bang_tinh",
              "CB_tac_gia_bang3_pct", "nhom_theo_tac_gia", "doi_nhom_so_voi_tac_gia", "chenh_bang_tinh_tru_tac_gia",
              "CB_lan_truoc_pct", "nhom_lan_truoc", "doi_nhom_so_voi_lan_truoc", "chenh_lan_truoc_tru_tac_gia",
              "do_nhay_CB_neu_Fe_0.03581_moi_hang_pct", "do_nhay_nhom",
              "do_nhay_CB_neu_de_trong_CO3_pct", "do_nhay_nhom_de_trong_CO3", "ghi_chu"]
    hang = []
    for k in kq:
        c = k["cb"]
        m = k["m"]
        co = lambda ion, col, grp: (c[grp][col] if m["v"].get(ion) is not None else None)  # noqa
        ghi = []
        if k["r"] >= 28:
            ghi.append("hàng %d: hệ số Fe nhập thẳng 0.05372 trong công thức" % k["r"])
        if m["v"].get("CO3") is None:
            ghi.append("CO3 để trống")
        if k["nhom_fe"] != k["nhom"]:
            ghi.append("đổi nhóm nếu dùng hệ số Fe của hàng 6")
        hang.append({
            "mau": m["ma"], "ma_in_bang2": m["ma_in_bang2"], "ma_in_bang3": m["ma_in_bang3"],
            "hang_trong_bang_tinh": k["r"],
            "meq_Li": f4(co("Li", "AO", "cat")), "meq_Na": f4(co("Na", "AP", "cat")), "meq_K": f4(co("K", "AQ", "cat")),
            "meq_Ca": f4(co("Ca", "AR", "cat")), "meq_Mg": f4(co("Mg", "AS", "cat")),
            "meq_NH4": "", "meq_Fe": f4(co("Fe", "BG", "cat")), "meq_H_theo_pH": f4(c["Hp"]),
            "tong_cation_BM_meq": f4(c["BM"]),
            "meq_Cl": f4(co("Cl", "AV", "an")), "meq_F": "", "meq_SO4": f4(co("SO4", "AX", "an")),
            "meq_HCO3": f4(co("HCO3", "AY", "an")), "meq_CO3": f4(co("CO3", "AZ", "an")),
            "tong_anion_BN_meq": f4(c["BN"]),
            "CB_bang_tinh_pct": f4(k["cb_pct"]), "nhom_theo_bang_tinh": k["nhom"],
            "CB_tac_gia_bang3_pct": f4(k["cb_tg"]), "nhom_theo_tac_gia": k["nhom_tg"],
            "doi_nhom_so_voi_tac_gia": "có" if k["nhom"] != k["nhom_tg"] else "không",
            "chenh_bang_tinh_tru_tac_gia": f4(k["cb_pct"] - k["cb_tg"]),
            "CB_lan_truoc_pct": f4(k["cb_truoc"]), "nhom_lan_truoc": k["nhom_truoc"],
            "doi_nhom_so_voi_lan_truoc": ("có" if k["nhom"] != k["nhom_truoc"] else "không") if k["nhom_truoc"] else "",
            "chenh_lan_truoc_tru_tac_gia": f4(k["cb_truoc"] - k["cb_tg"]) if k["cb_truoc"] is not None else "",
            "do_nhay_CB_neu_Fe_0.03581_moi_hang_pct": f4(k["cb_fe_pct"]), "do_nhay_nhom": k["nhom_fe"],
            "do_nhay_CB_neu_de_trong_CO3_pct": f4(k["cb_nc_pct"]), "do_nhay_nhom_de_trong_CO3": k["nhom_nc"],
            "ghi_chu": "; ".join(ghi)})
    ghi_csv("can-bang-dien-tich.csv", cot_cb, hang)

    # thống kê tái lập số của tác giả (cách đo như lần trước: |CB - CB_tác giả| theo điểm phần trăm, 24 mẫu)
    def tk_cb(gtri):
        d = [abs(a - b) for a, b in gtri]
        return {"tb": sum(d) / len(d), "max": max(d), "lt05": sum(1 for x in d if x < 0.5),
                "lt1": sum(1 for x in d if x < 1), "lt5": sum(1 for x in d if x < 5),
                "mau_max": kq[max(range(len(d)), key=lambda i: d[i])]["m"]["ma"]}
    tk_moi = tk_cb([(k["cb_pct"], k["cb_tg"]) for k in kq])
    tk_moi_dau = tk_cb([(-k["cb_pct"], k["cb_tg"]) for k in kq])
    tk_nc = tk_cb([(k["cb_nc_pct"], k["cb_tg"]) for k in kq])
    tk_truoc = tk_cb([(k["cb_truoc"], k["cb_tg"]) for k in kq]) if prior else None
    # hệ số tương quan (Pearson) giữa CB bảng tính và CB tác giả (chỉ để mô tả)
    def pearson(x, y):
        n = len(x)
        mx, my = sum(x) / n, sum(y) / n
        sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
        sx = math.sqrt(sum((a - mx) ** 2 for a in x))
        sy = math.sqrt(sum((b - my) ** 2 for b in y))
        return sxy / (sx * sy)
    r_moi = pearson([k["cb_pct"] for k in kq], [k["cb_tg"] for k in kq])
    r_truoc = pearson([k["cb_truoc"] for k in kq], [k["cb_tg"] for k in kq]) if prior else None
    r_nc = pearson([k["cb_nc_pct"] for k in kq], [k["cb_tg"] for k in kq])

    # =========================== nhiet-do.csv
    cot_nd = ["mau", "hang_trong_bang_tinh", "nhom_theo_bang_tinh", "trang_thai_can_bang_dien_tich", "SiO2_mg_kg"]
    cot_nd += [TEN_COT[c] for c, _, _ in REPORT_COT]
    cot_nd += ["phan_loai_Na_K_Mg", "ghi_chu"]
    hang = []
    for k in kq:
        m = k["m"]
        rp = k["rep"]
        row = {"mau": m["ma"], "hang_trong_bang_tinh": k["r"], "nhom_theo_bang_tinh": k["nhom"],
               "trang_thai_can_bang_dien_tich": k["trang_thai"],
               "SiO2_mg_kg": "" if m["v"]["SiO2"] is None else "%g" % m["v"]["SiO2"],
               "phan_loai_Na_K_Mg": k["pl"]}
        for c, ten, loai in REPORT_COT:
            v = rp[c]
            if c in SILIC and m["v"]["SiO2"] is None:
                row[ten] = "không có silica"
            elif la_loi(v):
                row[ten] = "lỗi " + v
            else:
                row[ten] = f4(v)
        ghi = []
        if m["v"]["SiO2"] is None:
            ghi.append("bảng tính ghi 0 ở các cột silic; ở đây ghi 'không có silica'")
        if k["nhom"] == "loại":
            ghi.append("loại theo cân bằng điện tích (|CB|>15%); số vẫn tính, chỉ gắn cờ")
        if k["nhom"] == "giữ, gắn cờ":
            ghi.append("cân bằng điện tích 5-15%: giữ, gắn cờ")
        row["ghi_chu"] = "; ".join(ghi)
        hang.append(row)
    ghi_csv("nhiet-do.csv", cot_nd, hang)

    # =========================== Na-K-Mg
    nhan_tg = {}
    for k in kq:
        ma = k["m"]["ma"]
        if ma == "M06":
            nhan_tg[ma] = "ngoài vùng cân bằng một phần (tr. 414: M06 là nước đun nóng bằng hơi)"
        else:
            nhan_tg[ma] = "cân bằng một phần (tr. 406, 414)"
    gan_tg = {"M13": "gần đường cân bằng hoàn toàn", "M14": "gần đường cân bằng hoàn toàn",
              "M33": "gần đường cân bằng hoàn toàn"}
    cot_nkm = ["mau", "trang_thai_can_bang_dien_tich", "pct_Na_CS", "pct_K_CT", "pct_sqrtMg_CU", "X_CV", "Y_CW",
               "K_tren_Na_K_rho", "sqrtMg_tai_duong_can_bang_hoan_toan", "sqrtMg_tai_duong_chua_truong_thanh",
               "sqrtMg_cua_mau", "phan_loai_bang_tinh", "nhan_dinh_tac_gia", "gan_theo_tac_gia_tr406",
               "khop_voi_tac_gia", "pct_Na_lan_truoc", "pct_K_lan_truoc", "pct_Mg_lan_truoc"]
    nkm_prior = {}
    pnk = os.path.normpath(os.path.join(HERE, "..", "tinh", "ket-qua", "na-k-mg.csv"))
    if os.path.exists(pnk):
        for row in doc_csv(pnk):
            nkm_prior[row["mau"]] = row
    hang = []
    sai_lech_truoc = 0.0
    for k in kq:
        ma = k["m"]["ma"]
        t = k["nkm"]
        p = nkm_prior.get(ma)
        if p:
            sai_lech_truoc = max(sai_lech_truoc, abs(100 * t["CS"] - float(p["pct_Na_eq6"])),
                                 abs(100 * t["CT"] - float(p["pct_K_eq7"])), abs(100 * t["CU"] - float(p["pct_Mg_eq8"])))
        tg_mot_phan = (ma != "M06")
        pl_mot_phan = k["pl"].startswith("cân bằng một phần")
        khop = "khớp" if pl_mot_phan == tg_mot_phan else "lệch"
        hang.append({"mau": ma, "trang_thai_can_bang_dien_tich": k["trang_thai"],
                     "pct_Na_CS": f4(100 * t["CS"]), "pct_K_CT": f4(100 * t["CT"]), "pct_sqrtMg_CU": f4(100 * t["CU"]),
                     "X_CV": f4(t["CV"]), "Y_CW": f4(t["CW"]), "K_tren_Na_K_rho": f4(k["rho"]),
                     "sqrtMg_tai_duong_can_bang_hoan_toan": f4(k["mf"]),
                     "sqrtMg_tai_duong_chua_truong_thanh": f4(k["mi"]),
                     "sqrtMg_cua_mau": f4(t["CU"]), "phan_loai_bang_tinh": k["pl"],
                     "nhan_dinh_tac_gia": nhan_tg[ma], "gan_theo_tac_gia_tr406": gan_tg.get(ma, "gần góc sqrt(Mg)"),
                     "khop_voi_tac_gia": khop,
                     "pct_Na_lan_truoc": p["pct_Na_eq6"] if p else "", "pct_K_lan_truoc": p["pct_K_eq7"] if p else "",
                     "pct_Mg_lan_truoc": p["pct_Mg_eq8"] if p else ""})
    ghi_csv("na-k-mg.csv", cot_nkm, hang)

    # =========================== so sánh Bảng 3 và Bảng 5
    nhiet_ke = {c: n for c, n, loai in REPORT_COT if loai == "nhiet"}
    ten_dai = {
        "E": "Chalcedony conductive", "F": "Quartz conductive", "G": "Quartz adiabatic", "B": "Amorphous silica",
        "K": "Na-K-Ca", "O": "Na-K-Ca hiệu chỉnh Mg", "P": "Na/K Fournier 1979", "Q": "Na/K Truesdell 1976",
        "R": "Na/K Giggenbach 1988", "S": "Na/K Tonani 1980", "T": "Na/K Nieva & Nieva 1987",
        "U": "Na/K Arnorsson 1983", "V": "K/Mg Giggenbach 1986", "C": "Alpha cristobalite", "D": "Beta cristobalite"}

    def gt_nhiet(k, c):
        """Giá trị nhiệt kế cho so sánh: None nếu không có silica (cột silic) hoặc lỗi."""
        if c in SILIC and k["m"]["v"]["SiO2"] is None:
            return None
        v = k["rep"][c]
        return None if la_loi(v) else v

    # cột của bài -> các nhiệt kế thử
    BANG3 = [("quartz_C", "Quartz (Bảng 3, chú thích: Fournier & Potter 1982)", ["F", "G"]),
             ("chalc_C", "Chalcedony (Bảng 3, chú thích: Fournier 1977)", ["E"]),
             ("Na_K_C", "Na/K (Bảng 3, chú thích: Arnórsson et al. 1983)", ["P", "Q", "R", "S", "T", "U"])]
    BANG5 = [("NaKMg_Na_K_C", "Na-K đọc từ Hình 3 (Bảng 5, chú thích: Giggenbach et al. 1983)", ["P", "Q", "R", "S", "T", "U"]),
             ("NaKMg_K_Mg_C", "K-Mg đọc từ Hình 3 (Bảng 5, chú thích: Giggenbach et al. 1983)", ["V"])]
    cot_ss = ["bang", "mau", "trang_thai_can_bang_dien_tich", "cot_cua_bai", "dang_so_bai", "so_cua_bai_C",
              "nhiet_ke_bang_tinh", "o_bang_tinh", "so_bang_tinh_C", "chenh_C_bang_tinh_tru_bai", "nhom_chenh",
              "khoang_thap", "khoang_cao", "trong_khoang", "ghi_chu"]
    hang3, hang5 = [], []
    tk_rows = []     # thống kê tóm tắt
    cac = {}         # (bang, cot, nk) -> list (mau, chenh, loai_mau)

    def them(bang, hang_ds, k, cot_bai, txt, nk_code, ten_nk):
        lo = doc_khoang(txt)
        gt = gt_nhiet(k, nk_code)
        row = {"bang": bang, "mau": k["m"]["ma"], "trang_thai_can_bang_dien_tich": k["trang_thai"],
               "cot_cua_bai": cot_bai, "dang_so_bai": lo[0], "so_cua_bai_C": txt or "",
               "nhiet_ke_bang_tinh": "%s (Report!%s)" % (ten_nk, nk_code),
               "o_bang_tinh": "Report!%s%d" % (nk_code, k["r"]), "so_bang_tinh_C": f4(gt) if gt is not None else "",
               "chenh_C_bang_tinh_tru_bai": "", "nhom_chenh": "", "khoang_thap": "", "khoang_cao": "",
               "trong_khoang": "", "ghi_chu": ""}
        if gt is None:
            row["ghi_chu"] = "không có silica" if nk_code in SILIC else "không tính được"
        elif lo[0] == "trống":
            row["ghi_chu"] = "bài để trống"
        elif lo[0] == "số":
            d = gt - lo[1]
            row["chenh_C_bang_tinh_tru_bai"] = f4(d)
            row["nhom_chenh"] = nhom_chenh(d)
            cac.setdefault((bang, cot_bai, nk_code), []).append((k["m"]["ma"], d, k["nhom"]))
        else:   # khoảng
            row["khoang_thap"], row["khoang_cao"] = "%g" % lo[1], "%g" % lo[2]
            ok = lo[1] <= gt <= lo[2]
            row["trong_khoang"] = "có" if ok else "không"
            dist = 0.0 if ok else (gt - lo[2] if gt > lo[2] else gt - lo[1])
            row["chenh_C_bang_tinh_tru_bai"] = f4(dist)
            row["ghi_chu"] = "bài in khoảng; chênh = khoảng cách tới đầu mút gần nhất (0 nếu trong khoảng)"
            cac.setdefault((bang, cot_bai, nk_code, "khoảng"), []).append((k["m"]["ma"], dist, k["nhom"], ok))
        hang_ds.append(row)

    for cot, mo_ta, ds in BANG3:
        for nk in ds:
            for k in kq:
                them("Bảng 3", hang3, k, cot, k["m"]["b3"][cot], nk, ten_dai[nk])
    for cot, mo_ta, ds in BANG5:
        for nk in ds:
            for k in kq:
                them("Bảng 5", hang5, k, cot, k["m"]["b5"][cot], nk, ten_dai[nk])

    # cột trung bình của Bảng 5: thử trung bình các nhiệt kế của bảng tính (silic + Na/K)
    tb_combos = []
    for q in ["F", "G"]:
        for nk in ["P", "Q", "R", "S", "T", "U"]:
            tb_combos.append((q, "E", nk))
    for q, c, nk in tb_combos:
        ten = "trung bình(%s, %s, %s)" % (ten_dai[q], ten_dai[c], ten_dai[nk])
        for k in kq:
            gts = [gt_nhiet(k, x) for x in (q, c, nk)]
            gts = [g for g in gts if g is not None]
            gt = sum(gts) / len(gts) if gts else None
            txt = k["m"]["b5"]["average_geothermometer_C"]
            lo = doc_khoang(txt)
            row = {"bang": "Bảng 5", "mau": k["m"]["ma"], "trang_thai_can_bang_dien_tich": k["trang_thai"],
                   "cot_cua_bai": "average_geothermometer_C", "dang_so_bai": lo[0], "so_cua_bai_C": txt,
                   "nhiet_ke_bang_tinh": ten, "o_bang_tinh": "Report!%s%d, %s%d, %s%d" % (q, k["r"], c, k["r"], nk, k["r"]),
                   "so_bang_tinh_C": f4(gt), "chenh_C_bang_tinh_tru_bai": "", "nhom_chenh": "", "khoang_thap": "",
                   "khoang_cao": "", "trong_khoang": "",
                   "ghi_chu": "trung bình cộng các nhiệt kế có số (mẫu không có silica chỉ còn Na/K)"}
            d = gt - lo[1]
            row["chenh_C_bang_tinh_tru_bai"] = f4(d)
            row["nhom_chenh"] = nhom_chenh(d)
            hang5.append(row)
            cac.setdefault(("Bảng 5", "average_geothermometer_C", "TB:%s+%s+%s" % (q, c, nk)), []).append(
                (k["m"]["ma"], d, k["nhom"]))
    # tham chiếu: trung bình các số IN ở Bảng 3 (chính tác giả) so với cột trung bình Bảng 5
    for k in kq:
        b3 = k["m"]["b3"]
        xs = [so(b3[c]) for c in ("quartz_C", "chalc_C", "Na_K_C")]
        xs = [x for x in xs if x is not None]
        gt = sum(xs) / len(xs)
        txt = k["m"]["b5"]["average_geothermometer_C"]
        d = gt - float(txt)
        hang5.append({"bang": "Bảng 5", "mau": k["m"]["ma"], "trang_thai_can_bang_dien_tich": k["trang_thai"],
                      "cot_cua_bai": "average_geothermometer_C", "dang_so_bai": "số", "so_cua_bai_C": txt,
                      "nhiet_ke_bang_tinh": "tham chiếu: trung bình các số IN ở Bảng 3 (không dùng bảng tính)",
                      "o_bang_tinh": "", "so_bang_tinh_C": f4(gt), "chenh_C_bang_tinh_tru_bai": f4(d),
                      "nhom_chenh": nhom_chenh(d), "khoang_thap": "", "khoang_cao": "", "trong_khoang": "",
                      "ghi_chu": "đây là số của bài, không phải của bảng tính"})
        cac.setdefault(("Bảng 5", "average_geothermometer_C", "TB:Bảng3-in"), []).append((k["m"]["ma"], d, k["nhom"]))
    ghi_csv("so-sanh-bang3.csv", cot_ss, hang3)
    ghi_csv("so-sanh-bang5.csv", cot_ss, hang5)

    # tóm tắt theo nhiệt kế
    def ten_nk_key(code):
        if code.startswith("TB:"):
            if code == "TB:Bảng3-in":
                return "tham chiếu: trung bình các số in ở Bảng 3 (số của bài)"
            q, c, nk = code[3:].split("+")
            return "trung bình(%s, %s, %s)" % (ten_dai[q], ten_dai[c], ten_dai[nk])
        return "%s (Report!%s)" % (ten_dai[code], code)
    cot_tk = ["bang", "cot_cua_bai", "nhiet_ke_bang_tinh", "pham_vi", "n_o_so_duoc", "chenh_trung_binh_co_dau_C",
              "chenh_tuyet_doi_trung_binh_C", "chenh_lon_nhat_C", "mau_chenh_lon_nhat", "so_o_khop_lam_tron_le_0.1",
              "so_o_lech_duoi_1", "so_o_lech_1_den_5", "so_o_lech_tren_5", "so_o_trong_khoang", "so_o_ngoai_khoang"]
    tk_ds = []
    tkq = {}
    for key, ds in cac.items():
        bang, cot = key[0], key[1]
        code = key[2]
        khoang = len(key) == 4
        for pv in ("cả 24 mẫu", "bỏ mẫu loại theo cân bằng điện tích"):
            sub = [x for x in ds if pv == "cả 24 mẫu" or x[2] != "loại"]
            if khoang:
                n = len(sub)
                if n == 0:
                    continue
                trong = sum(1 for x in sub if x[3])
                row = {"bang": bang, "cot_cua_bai": cot, "nhiet_ke_bang_tinh": ten_nk_key(code), "pham_vi": pv,
                       "n_o_so_duoc": n, "so_o_trong_khoang": trong, "so_o_ngoai_khoang": n - trong,
                       "chenh_lon_nhat_C": f4(max(abs(x[1]) for x in sub)),
                       "mau_chenh_lon_nhat": max(sub, key=lambda x: abs(x[1]))[0],
                       "chenh_tuyet_doi_trung_binh_C": f4(sum(abs(x[1]) for x in sub) / n)}
                tk_ds.append(row)
                tkq[(key, pv)] = {"khoang": True, "n": n, "trong": trong}
                continue
            st = thong_ke([(x[0], x[1]) for x in sub])
            if st["n"] == 0:
                continue
            row = {"bang": bang, "cot_cua_bai": cot, "nhiet_ke_bang_tinh": ten_nk_key(code), "pham_vi": pv,
                   "n_o_so_duoc": st["n"], "chenh_trung_binh_co_dau_C": f4(st["tb_co_dau"]),
                   "chenh_tuyet_doi_trung_binh_C": f4(st["tb_tuyet_doi"]), "chenh_lon_nhat_C": f4(st["max"]),
                   "mau_chenh_lon_nhat": st["mau_max"], "so_o_khop_lam_tron_le_0.1": st["khop_lam_tron"],
                   "so_o_lech_duoi_1": st["n_lt1"], "so_o_lech_1_den_5": st["n_1_5"], "so_o_lech_tren_5": st["n_gt5"]}
            tk_ds.append(row)
            tkq[(key, pv)] = st
    ghi_csv("tai-lap-theo-nhiet-ke.csv", cot_tk, tk_ds)

    # =========================== phương trình md
    tt_chart = thong_tin_chart_nkm(XLSX)
    md = viet_phuong_trinh(bt, nkm=None, thong_tin_chart=tt_chart)
    with open(os.path.join(IN, "phuong-trinh-bang-tinh.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(md)

    # =========================== kiểm chéo LibreOffice
    ban_sao = os.path.join(LODIR, "ban-sao-co-du-lieu-bang2.xlsx")
    tao_ban_sao(bt, mau, ban_sao)
    out_lo, thongbao = chay_lo(ban_sao, os.path.join(LODIR, "da-tinh-lo"))
    lo_ket = {"lam_duoc": False, "thongbao": thongbao}
    hang_lo = []
    if out_lo:
        wlo = openpyxl.load_workbook(out_lo, data_only=True)
        rep_l, inp_l, ref_l = wlo["Report"], wlo["Input"], wlo["Ref"]

        def them_lo(nhom, o, mau_ma, py, lo):
            d, kl = so_khop(py, lo)
            hang_lo.append({"nhom": nhom, "o_bang_tinh": o, "mau": mau_ma,
                            "python": f10(py) if not isinstance(py, str) else py,
                            "libreoffice": f10(lo) if not isinstance(lo, str) and lo is not None else (lo or ""),
                            "chenh_tuyet_doi": "" if d is None else "%.3g" % d, "ket_luan": kl})
        for k in kq:
            r = k["r"]
            ma = k["m"]["ma"]
            # nhãn mẫu (Report!A, đọc Input!A{r+1} bằng INDIRECT/CELL)
            lo_a = rep_l["A%d" % r].value
            hang_lo.append({"nhom": "Report!A (nhãn)", "o_bang_tinh": "Report!A%d" % r, "mau": ma,
                            "python": ma, "libreoffice": "" if lo_a is None else str(lo_a),
                            "chenh_tuyet_doi": "", "ket_luan": "khớp" if lo_a == ma else "lệch (nhãn)"})
            for c, ten, loai in REPORT_COT:
                them_lo("Report!B:V", "Report!%s%d" % (c, r), ma, k["rep"][c], rep_l["%s%d" % (c, r)].value)
            them_lo("Input!BM:BO", "Input!BM%d" % r, ma, k["cb"]["BM"], inp_l["BM%d" % r].value)
            them_lo("Input!BM:BO", "Input!BN%d" % r, ma, k["cb"]["BN"], inp_l["BN%d" % r].value)
            them_lo("Input!BM:BO", "Input!BO%d" % r, ma, k["cb"]["BO"], inp_l["BO%d" % r].value)
            for c in ("CS", "CT", "CU", "CV", "CW"):
                them_lo("Input!CS:CW", "Input!%s%d" % (c, r), ma, k["nkm"][c], inp_l["%s%d" % (c, r)].value)
        for t in duong["tab"]:
            for c in ("AK", "AL", "AM", "AN", "AO", "AP", "AQ", "AR", "AS", "AT"):
                them_lo("Ref!AK:AT", "Ref!%s%d" % (c, t["hang"]), "", t[c], ref_l["%s%d" % (c, t["hang"])].value)
        n_tot = len(hang_lo)
        n_ok = sum(1 for h in hang_lo if h["ket_luan"].startswith("khớp"))
        lo_ket.update({"lam_duoc": True, "n": n_tot, "n_khop": n_ok,
                       "ds_lech": [h for h in hang_lo if not h["ket_luan"].startswith("khớp")]})
        cot_lo = ["nhom", "o_bang_tinh", "mau", "python", "libreoffice", "chenh_tuyet_doi", "ket_luan"]
        ghi_csv("kiem-cheo-libreoffice.csv", cot_lo, hang_lo)
        nmax = max([float(h["chenh_tuyet_doi"]) for h in hang_lo if h["chenh_tuyet_doi"] != ""] or [0.0])
        lo_ket["chenh_max"] = nmax
        # so sánh LibreOffice với giá trị lưu sẵn trong bảng tính gốc là không áp dụng (gốc là dữ liệu mẫu FM-1..14)
    else:
        with open(os.path.join(OUT, "kiem-cheo-libreoffice.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# Kiểm chéo bằng LibreOffice: không làm được\n\nLý do: %s\n\n"
                    "Chỉ dựa vào bản Python kèm trích công thức trong `input/phuong-trinh-bang-tinh.md`.\n" % thongbao)

    # =========================== tom-tat.md
    # =========================== chẩn đoán: SiO2 suy ngược từ số của bài
    chan_doan_silica(kq)
    viet_tom_tat(bt, kq, mau, sha_in, n_kt, tk_moi, tk_moi_dau, tk_truoc, r_moi, r_truoc, duong, tkq, cac, lo_ket,
                 sai_lech_truoc, ten_dai, ten_nk_key, tk_nc, r_nc)
    print("Xong. Kết quả ở", OUT)


def ds_nhom(kq, key, ten):
    return ", ".join(k["m"]["ma"] for k in kq if k[key] == ten)


def chan_doan_silica(kq):
    """Chỉ là chẩn đoán, không thay đổi kết quả: với mỗi mẫu có quartz và chalcedony ở Bảng 3, tìm SiO2 để hàm của
    bảng tính (Report!F và Report!E) cho đúng số của bài, rồi so với SiO2 ở Bảng 2. Nếu hai cột của bài cho cùng một
    SiO2 khác Bảng 2, thì chênh lệch đến từ SiO2 mà tác giả dùng, không phải từ phương trình."""
    def nghich(col, muc, h0):
        lo, hi = 1.0, 1000.0
        for _ in range(200):
            mid = (lo + hi) / 2
            h = dict(h0)
            h["AT"] = mid
            if report_bang_tinh(h)[col] < muc:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    cot = ["mau", "SiO2_bang2_mg_kg", "quartz_bai_C", "chalc_bai_C", "SiO2_suy_ra_tu_quartz_bai_mg_kg",
           "SiO2_suy_ra_tu_chalc_bai_mg_kg", "ti_so_quartz_tren_bang2", "ti_so_chalc_tren_bang2",
           "hai_cot_bai_cho_cung_SiO2", "ghi_chu"]
    hang = []
    for k in kq:
        b3 = k["m"]["b3"]
        q, c = so(b3["quartz_C"]), so(b3["chalc_C"])
        if q is None or c is None or k["m"]["v"]["SiO2"] is None:
            continue
        sq = nghich("F", q, k["h"])
        sc = nghich("E", c, k["h"])
        s2 = k["m"]["v"]["SiO2"]
        # sai số làm tròn 0.05 °C của bài tương ứng bao nhiêu mg/kg: lấy độ dốc số
        h = dict(k["h"])
        h["AT"] = s2 + 0.01
        dT = report_bang_tinh(h)["F"] - report_bang_tinh(k["h"])["F"]
        tol = 0.05 / (dT / 0.01) * 2
        hang.append({"mau": k["m"]["ma"], "SiO2_bang2_mg_kg": "%g" % s2, "quartz_bai_C": "%g" % q, "chalc_bai_C": "%g" % c,
                     "SiO2_suy_ra_tu_quartz_bai_mg_kg": f2(sq), "SiO2_suy_ra_tu_chalc_bai_mg_kg": f2(sc),
                     "ti_so_quartz_tren_bang2": f4(sq / s2), "ti_so_chalc_tren_bang2": f4(sc / s2),
                     "hai_cot_bai_cho_cung_SiO2": "có" if abs(sq - sc) <= tol else "không",
                     "ghi_chu": "ngưỡng cùng SiO2 = +-%.2f mg/kg (làm tròn 0.1 °C của bài, hai cột)" % tol})
    ghi_csv("silica-suy-nguoc.csv", cot, hang)


def viet_tom_tat(bt, kq, mau, sha_in, n_kt, tk_moi, tk_moi_dau, tk_truoc, r_moi, r_truoc, duong, tkq, cac, lo_ket,
                 sai_lech_truoc, ten_dai, ten_nk_key, tk_nc, r_nc):
    L = []
    w = L.append
    w("# R3 bước 2-5 (lần 2, dùng bảng tính Powell & Cumming): tóm tắt (do tinh.py sinh)")
    w("")
    w("Trạng thái: agent đã làm, chưa có agent kiểm, chưa có người kiểm (Quý phải kiểm).")
    w("")
    w("**Cảnh báo.** Mọi phương trình lấy từ bảng tính Powell & Cumming %s (nguồn Scribd; người lưu cuối khác tác giả). "
      "Chưa đối chiếu với bản chính thức." % NHAN_V3)
    w("")
    w("## Môi trường và đầu vào")
    w("")
    w("- Python %s; openpyxl %s; %s." % (platform.python_version(), openpyxl.__version__, lo_version()))
    w("- Không có yếu tố ngẫu nhiên. Bản chạy khác nhau cho cùng CSV (trừ hai tệp xlsx trong kiem-cheo-lo/, có dấu thời gian).")
    for n, s in sha_in.items():
        w("- input/%s: SHA-256 %s" % (n, s))
    w("- Bảng tính (data/): SHA-256 %s (khớp ghi chú ở data/NGUON-TAI.md)." % bt.sha)
    w("- Đã kiểm %d ô công thức nguồn có đủ hằng số mà hàm Python dùng." % n_kt)
    w("")

    # ---- bước 2
    w("## Bước 2: cân bằng điện tích theo bảng tính (Input!BM:BO)")
    w("")
    nh = ["dùng", "giữ, gắn cờ", "loại"]
    w("| Nhóm | Theo bảng tính | Theo cột tác giả (Bảng 3) | Lần trước (tự chọn, phương án A) | Độ nhạy: bảng tính, để trống cột CO3 |")
    w("| --- | --- | --- | --- | --- |")
    for n in nh:
        a = [k["m"]["ma"] for k in kq if k["nhom"] == n]
        b = [k["m"]["ma"] for k in kq if k["nhom_tg"] == n]
        c = [k["m"]["ma"] for k in kq if k["nhom_truoc"] == n]
        d_ = [k["m"]["ma"] for k in kq if k["nhom_nc"] == n]
        w("| %s | %d: %s | %d: %s | %d: %s | %d: %s |" % (n, len(a), ", ".join(a), len(b), ", ".join(b), len(c), ", ".join(c),
                                                      len(d_), ", ".join(d_)))
    w("")
    dtg = [k for k in kq if k["nhom"] != k["nhom_tg"]]
    dtr = [k for k in kq if k["nhom_truoc"] and k["nhom"] != k["nhom_truoc"]]
    w("Mẫu khác nhóm so với cột tác giả (%d): %s." % (len(dtg), "; ".join(
        "%s (%s / %s)" % (k["m"]["ma"], k["nhom"], k["nhom_tg"]) for k in dtg)))
    w("")
    w("Mẫu đổi nhóm so với lần trước (%d): %s." % (len(dtr), "; ".join(
        "%s (%s -> %s)" % (k["m"]["ma"], k["nhom_truoc"], k["nhom"]) for k in dtr) or "không có"))
    w("")
    w("Thử tái lập cột 'ionic balance' của tác giả (|chênh| tính bằng điểm phần trăm, 24 mẫu, cùng cách đo với lần trước):")
    w("")
    w("| Cách tính | |chênh| trung bình | |chênh| lớn nhất (mẫu) | số mẫu < 0.5 | số mẫu < 1 | số mẫu < 5 | hệ số tương quan |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    w("| Bảng tính (Input!BO x 100) | %.2f | %.2f (%s) | %d | %d | %d | %.3f |" % (
        tk_moi["tb"], tk_moi["max"], tk_moi["mau_max"], tk_moi["lt05"], tk_moi["lt1"], tk_moi["lt5"], r_moi))
    if tk_truoc:
        w("| Lần trước (phương án A) | %.2f | %.2f (%s) | %d | %d | %d | %.3f |" % (
            tk_truoc["tb"], tk_truoc["max"], tk_truoc["mau_max"], tk_truoc["lt05"], tk_truoc["lt1"], tk_truoc["lt5"], r_truoc))
    w("| Độ nhạy: bảng tính, để trống cột CO3 | %.2f | %.2f (%s) | %d | %d | %d | %.3f |" % (
        tk_nc["tb"], tk_nc["max"], tk_nc["mau_max"], tk_nc["lt05"], tk_nc["lt1"], tk_nc["lt5"], r_nc))
    w("| Bảng tính, đổi dấu | %.2f | %.2f (%s) | %d | %d | %d | |" % (
        tk_moi_dau["tb"], tk_moi_dau["max"], tk_moi_dau["mau_max"], tk_moi_dau["lt05"], tk_moi_dau["lt1"], tk_moi_dau["lt5"]))
    w("")
    w("Độ nhạy: nếu dùng hệ số Fe của hàng 6 (0.03581) cho mọi hàng thay vì 0.05372 ở hàng 28..31, mẫu đổi nhóm: %s. "
      "Chênh CB lớn nhất vì việc này: %.4f điểm phần trăm." % (
          ", ".join(k["m"]["ma"] for k in kq if k["nhom_fe"] != k["nhom"]) or "không có",
          max(abs(k["cb_pct"] - k["cb_fe_pct"]) for k in kq)))
    w("")

    # ---- bước 3
    w("## Bước 3: phân loại Na-K-Mg bằng hai đường trong trang ẩn Ref (%s)" % NHAN_V3)
    w("")
    w("- Tgrid chỉ có lưới. Ref có đường cân bằng hoàn toàn (Ref!AK31:AO50) và đường 'immature waters' (Ref!AP31:AT50, "
      "hệ số Ref!AQ30 = %g). Chi tiết ở input/phuong-trinh-bang-tinh.md mục 6." % duong["he"])
    w("- Thuật toán: mẫu có tọa độ (Na, K, sqrt(Mg)) chuẩn hoá. Tia từ đỉnh sqrt(Mg) qua mẫu giữ tỉ lệ K/(Na+K) không đổi. "
      "Tìm giao điểm của tia với mỗi đường (nội suy tuyến tính giữa hai điểm đã tính của bảng tính) rồi so phần sqrt(Mg): "
      "<= đường cân bằng hoàn toàn: cân bằng hoàn toàn; giữa hai đường: cân bằng một phần; > đường chưa trưởng thành: chưa trưởng thành.")
    w("")
    cnt = {}
    for k in kq:
        cnt.setdefault(k["pl"], []).append(k["m"]["ma"])
    for pl, ds in cnt.items():
        w("- %s: %d mẫu (%s)" % (pl, len(ds), ", ".join(ds)))
    w("")
    kh = [k["m"]["ma"] for k in kq if (k["pl"].startswith("cân bằng một phần")) != (k["m"]["ma"] != "M06")]
    w("So với lời văn của tác giả (tr. 406: 'All waters' ở vùng cân bằng một phần; tr. 414 loại M06): mẫu lệch = %s. "
      "Theo Hình 3 (agent kiểm đối chiếu bằng mắt) các điểm gần khớp với phân loại của bảng tính, nên số mẫu lệch này "
      "chỉ đúng với lời văn, không phải với hình." % (", ".join(kh) or "không có"))
    w("Tọa độ phần trăm khớp với lần trước (chênh lớn nhất %.2e điểm phần trăm)." % sai_lech_truoc)
    w("")

    # ---- bước 4
    w("## Bước 4: nhiệt độ")
    w("")
    w("Bảng đầy đủ: ket-qua/nhiet-do.csv. Mẫu không có SiO2 (M01, M03, M04, M05, M06, M08, M12) ghi 'không có silica'. "
      "Mẫu loại theo cân bằng điện tích (%s) vẫn có số, gắn trạng thái 'loại theo cân bằng điện tích'. "
      "Chưa chọn nhiệt kế nào theo phân loại Na-K-Mg." % (ds_nhom(kq, "nhom", "loại") or "không có"))
    w("")
    ts = ["quartz_conductive", "chalcedony_conductive", "NaK_Arnorsson1983", "NaK_Giggenbach1988", "KMg_Giggenbach1986"]
    w("| Mẫu | Nhóm CB | Quartz cond. | Chalcedony | Na/K Arnórsson 1983 | Na/K Giggenbach 1988 | K/Mg Giggenbach 1986 | Na-K-Ca hc. Mg |")
    w("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for k in kq:
        def cell(c):
            if c in SILIC and k["m"]["v"]["SiO2"] is None:
                return "không có silica"
            v = k["rep"][c]
            return "lỗi" if la_loi(v) else "%.1f" % v
        w("| %s | %s | %s | %s | %s | %s | %s | %s |" % (k["m"]["ma"], k["trang_thai"], cell("F"), cell("E"), cell("U"),
                                                         cell("R"), cell("V"), cell("O")))
    w("")

    # ---- bước 5
    w("## Bước 5: so với Bảng 3 và Bảng 5")
    w("")
    w("Chênh = bảng tính trừ bài. Nhóm chênh: dưới 1 °C, 1-5 °C, trên 5 °C (theo giá trị tuyệt đối). "
      "'Khớp làm tròn' là số ô chênh <= 0.1 °C (bài làm tròn đến 0.1). Cột đầy đủ: ket-qua/tai-lap-theo-nhiet-ke.csv.")
    w("")
    for bang, tieu in (("Bảng 3", "Bảng 3 (cả 24 mẫu có số)"), ("Bảng 5", "Bảng 5 (cả 24 mẫu có số)")):
        w("### %s" % tieu)
        w("")
        w("| Cột của bài | Nhiệt kế bảng tính | n | chênh TB có dấu | |chênh| TB | |chênh| lớn nhất (mẫu) | khớp làm tròn | <1 | 1-5 | >5 |")
        w("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for (key, pv), st in tkq.items():
            if key[0] != bang or pv != "cả 24 mẫu" or st.get("khoang"):
                continue
            w("| %s | %s | %d | %.2f | %.2f | %.2f (%s) | %d | %d | %d | %d |" % (
                key[1], ten_nk_key(key[2]), st["n"], st["tb_co_dau"], st["tb_tuyet_doi"], st["max"], st["mau_max"],
                st["khop_lam_tron"], st["n_lt1"], st["n_1_5"], st["n_gt5"]))
        w("")
        kh_rows = [(key, st) for (key, pv), st in tkq.items() if key[0] == bang and pv == "cả 24 mẫu" and st.get("khoang")]
        if kh_rows:
            w("Cột bài in khoảng (ví dụ '160-200'): số ô có nhiệt kế nằm trong khoảng.")
            w("")
            w("| Cột của bài | Nhiệt kế bảng tính | số ô khoảng | trong khoảng |")
            w("| --- | --- | --- | --- |")
            for key, st in kh_rows:
                w("| %s | %s | %d | %d |" % (key[1], ten_nk_key(key[2]), st["n"], st["trong"]))
            w("")

    # ---- LibreOffice
    w("## Kiểm chéo LibreOffice")
    w("")
    if lo_ket["lam_duoc"]:
        w("- Bản sao có dữ liệu Bảng 2: kiem-cheo-lo/ban-sao-co-du-lieu-bang2.xlsx (mẫu i ở hàng 8+i của Input). Đã tính lại: "
          "kiem-cheo-lo/da-tinh-lo/ban-sao-co-du-lieu-bang2.xlsx.")
        w("- So %d ô: %d khớp, %d lệch. Chênh tuyệt đối lớn nhất giữa hai bản: %.3g." % (
            lo_ket["n"], lo_ket["n_khop"], lo_ket["n"] - lo_ket["n_khop"], lo_ket["chenh_max"]))
        for h in lo_ket["ds_lech"][:30]:
            w("  - %s (%s): Python %s, LibreOffice %s: %s" % (h["o_bang_tinh"], h["mau"], h["python"], h["libreoffice"], h["ket_luan"]))
    else:
        w("- Không làm được: %s" % lo_ket["thongbao"])
    w("")
    w("Từng ô: ket-qua/kiem-cheo-libreoffice.csv.")
    w("")
    with open(os.path.join(OUT, "tom-tat.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
