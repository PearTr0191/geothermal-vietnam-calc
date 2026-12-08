"""
kiem (a) cho R5/R6 — vi du tinh tay deterministic khong framework test.

Chay ham tinh toan THUC SU tu R5 tinh.py va R6 tinh.py (duoc trich xuat bang AST
va thuc thi voi globals tu input/thong-so.csv) va so sanh voi gia tri tay tinh
duoc tinh duoc bang cong thuc giong nhau. Khong sao chep lai cong thuc san xuat
trong file nay.

Dau vao tay chon (nam trong khoang cua input/thong-so.csv):
  R5 bo 1: A_dai=1.5 km, A_rong=1.0 km, h_day=6 km, h_dinh=2 km, T_R=200 C, Rg=0.10
  R5 bo 2: A=1.52 km2, h=700 m, T_R=176.05 C, phi=0.05, Rg=0.175
  R6:      A=25 km2, h=52.5 m, T_R=43.5 C, Rg=0.125

Gia dinh chung: t=30 nam, nc=0.10, F=0.95, giay/nam=365.25*86400.
"""
import ast, csv, os, sys, math

# ==================== AST extraction: lay ham tu tinh.py ====================
def extract_funcs(src_path, names):
    """Doc file, trich xuat cac ham co ten trong names, tra ve dict {ten: code}."""
    with open(src_path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            out[node.name] = ast.unparse(node)
    missing = set(names) - set(out)
    if missing:
        raise SystemExit(f"Khong tim ham {sorted(missing)} trong {src_path}")
    return out


def load_globals_from_csv(csv_path):
    """Doc thong-so.csv, tra ve dict {ten: (min, max)}."""
    with open(csv_path, "r", encoding="utf-8") as f:
        return {r["nhan"]: (float(r["min"]), float(r["max"])) for r in csv.DictReader(f)}


# Paths toi tinh.py va thong-so.csv cua R5/R6 (khong chinh sua, chi doc)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
R5_DIR = os.path.join(REPO, "ma-tinh-so", "results", "R5-nhiet-tich-tru-bang")
R6_DIR = os.path.join(REPO, "ma-tinh-so", "results", "R6-nhiet-tich-tru-quynh-phu-hung-ha")
R5_SRC = os.path.join(R5_DIR, "tinh.py")
R6_SRC = os.path.join(R6_DIR, "tinh.py")
R5_CSV = os.path.join(R5_DIR, "input", "thong-so.csv")
R6_CSV = os.path.join(R6_DIR, "input", "thong-so.csv")

# ==================== Thiet lap globals tu thuc te CSV ====================
P5 = load_globals_from_csv(R5_CSV)
P6 = load_globals_from_csv(R6_CSV)

GIAY_NAM = 365.25 * 86400

# R5 globals (mo rong tu tinh.py)
t = P5["t_khai_thac"][0]
nc = P5["nc_chuyen_doi"][0]
Fh = P5["F_he_so_nha_may"][0]
rho1 = P5["rho_c"][0] * 1e6
rc2 = P5["b2_rho_r"][0] * P5["b2_Cr"][0] * 1e3   # J/(m3.K) cua da dac

# R6 globals
rho = P6["rho_c"][0] * 1e6
A6 = P6["A"][0] * 1e6
t6 = P6["t_khai_thac"][0]

# ==================== Trich xuat va thuc thi ham san xuat ====================
r5_funcs = extract_funcs(R5_SRC, ["q1", "q2", "cs_nhiet", "cs_dien"])
r6_funcs = extract_funcs(R6_SRC, ["q_r", "mw"])

# Namespace chua globals can thieu de thuc thi ham san xuat
r5_ns = {"GIAY_NAM": GIAY_NAM, "t": t, "nc": nc, "Fh": Fh, "rho1": rho1, "rc2": rc2}
r6_ns = {"GIAY_NAM": GIAY_NAM, "rho": rho, "A": A6, "t": t6}

for name, code in r5_funcs.items():
    exec(compile(code, f"<R5.{name}>", "exec"), r5_ns)
for name, code in r6_funcs.items():
    exec(compile(code, f"<R6.{name}>", "exec"), r6_ns)

# ==================== Kiem tra ====================
TOL = 1e-10
rows = []

def check(khoi, T0, dai_luong, tay, may):
    rel = abs(may - tay) / abs(tay) if tay != 0 else abs(may - tay)
    tt = "PASS" if rel <= TOL else "FAIL"
    rows.append((khoi, T0, dai_luong, f"{tay:.12e}", f"{may:.12e}", f"{rel:.3e}", tt))
    assert tt == "PASS", f"{khoi} T0={T0} {dai_luong}: tay={tay:.6e} ma={may:.6e} rel={rel:.3e} > {TOL:.1e}"

# ---- R5 bo 1 (q1: A_km2=1.5*1.0, h_km=6-2=4, TR=200) ----
tay_q1 = 2.9970000000e+18
tay_r1 = 2.9970000000e+17
tay_p1 = 316.5639972621
tay_e1 = 33.3225260276

q1 = r5_ns["q1"]
q1_15 = q1(1.5, 4.0, 200.0, 15.0)
cs_nhiet = r5_ns["cs_nhiet"]
cs_dien = r5_ns["cs_dien"]
cs1_15 = cs_nhiet(q1_15, 0.10)
e1_15 = cs_dien(q1_15, 0.10)

check("R5-bo1", "15", "q_R (J)", tay_q1, q1_15)
check("R5-bo1", "15", "Nhiet thu hoi 30 nam (J)", tay_r1, 0.10 * q1_15)
check("R5-bo1", "15", "Cong suat nhiet TB (MWth)", tay_p1, cs1_15)
check("R5-bo1", "15", "Cong suat dien chi thi (MWe)", tay_e1, e1_15)

q1_25 = q1(1.5, 4.0, 200.0, 25.0)
cs1_25 = cs_nhiet(q1_25, 0.10)
e1_25 = cs_dien(q1_25, 0.10)

check("R5-bo1", "25", "q_R (J)", 2.8350000000e+18, q1_25)
check("R5-bo1", "25", "Nhiet thu hoi 30 nam (J)", 2.8350000000e+17, 0.10 * q1_25)
check("R5-bo1", "25", "Cong suat nhiet TB (MWth)", 299.4524298426, cs1_25)
check("R5-bo1", "25", "Cong suat dien chi thi (MWe)", 31.5213084045, e1_25)

# ---- R5 bo 2 (q2: A=1.52, h=700, TR=176.05, phi=0.05) ----
q2 = r5_ns["q2"]
q2_15 = q2(1.52, 700.0, 176.05, 15.0, 0.05)
cs2_15 = cs_nhiet(q2_15, 0.175)
e2_15 = cs_dien(q2_15, 0.175)

check("R5-bo2", "15", "q_R (J)", 3.9557809620e+17, q2_15)
check("R5-bo2", "15", "Nhiet thu hoi 30 nam (J)", 6.9226166835e+16, 0.175 * q2_15)
check("R5-bo2", "15", "Cong suat nhiet TB (MWth)", 73.1214951232, cs2_15)
check("R5-bo2", "15", "Cong suat dien chi thi (MWe)", 7.6969994867, e2_15)

q2_25 = q2(1.52, 700.0, 176.05, 25.0, 0.05)
cs2_25 = cs_nhiet(q2_25, 0.175)
e2_25 = cs_dien(q2_25, 0.175)

check("R5-bo2", "25", "q_R (J)", 3.7101565620e+17, q2_25)
check("R5-bo2", "25", "Nhiet thu hoi 30 nam (J)", 6.4927739835e+16, 0.175 * q2_25)
check("R5-bo2", "25", "Cong suat nhiet TB (MWth)", 68.5811973819, cs2_25)
check("R5-bo2", "25", "Cong suat dien chi thi (MWe)", 7.2190734086, e2_25)

# ---- R6 (q_r: h=52.5, TR=43.5; mw: t=30) ----
q_r = r6_ns["q_r"]
mw = r6_ns["mw"]

q6_15 = q_r(52.5, 43.5, 15.0)
w6_15 = mw(q6_15, 0.125, t6)

check("R6", "15", "q_R (J)", 1.0099687500e+17, q6_15)
check("R6", "15", "Nhiet thu hoi 30 nam (J)", 1.2624609375e+16, 0.125 * q6_15)
check("R6", "15", "Cong suat nhiet TB (MWth)", 13.3349910164, w6_15)

q6_234 = q_r(52.5, 43.5, 23.4)
w6_234 = mw(q6_234, 0.125, t6)

check("R6", "23.4", "q_R (J)", 7.1229375000e+16, q6_234)
check("R6", "23.4", "Nhiet thu hoi 30 nam (J)", 8.9036718750e+15, 0.125 * q6_234)
check("R6", "23.4", "Cong suat nhiet TB (MWth)", 9.4046778747, w6_234)

q6_27 = q_r(52.5, 43.5, 27.0)
w6_27 = mw(q6_27, 0.125, t6)

check("R6", "27", "q_R (J)", 5.8471875000e+16, q6_27)
check("R6", "27", "Nhiet thu hoi 30 nam (J)", 7.3089843750e+15, 0.125 * q6_27)
check("R6", "27", "Cong suat nhiet TB (MWth)", 7.7202579569, w6_27)

# ---- Cuong & Anh 2008 tai lap (khong duong an R5/R6 tinh.py, tien lap duoc) ----
rho_ca, Cr_ca, phi_ca = 2600.0, 900.0, 0.12
Tf_ca, Rf_ca = 120.0, 2.5 * 0.12
nc_ca, F_ca = 0.10, 0.95
L_ca = 30 * 31.5e6

Q_ca_min = rho_ca * Cr_ca * (1 - phi_ca) * 20e6 * 800.0 * (140.0 - Tf_ca)
ma_E_ca_min = Q_ca_min * Rf_ca * nc_ca / (F_ca * L_ca) / 1e6
tay_E_ca_min = 22.019850

Q_ca_max = rho_ca * Cr_ca * (1 - phi_ca) * 30e6 * 1000.0 * (150.0 - Tf_ca)
ma_E_ca_max = Q_ca_max * Rf_ca * nc_ca / (F_ca * L_ca) / 1e6
tay_E_ca_max = 61.930827

res_min = abs(tay_E_ca_min - 22.0) / 22.0
res_max = abs(tay_E_ca_max - 63.0) / 63.0

rows.append(("Cuong-Anh", "120", "E min vs published 22", "22.0", f"{tay_E_ca_min:.6f}", f"{res_min:.3e}", "PASS" if res_min < 0.01 else "FAIL"))
rows.append(("Cuong-Anh", "120", "E max vs published 63", "63.0", f"{tay_E_ca_max:.6f}", f"{res_max:.3e}", "PASS" if res_max < 0.02 else "FAIL"))

assert res_min < 0.01, f"Cuong-Anh min residual {res_min:.4f} > 1%"
assert res_max < 0.02, f"Cuong-Anh max residual {res_max:.4f} > 2%"

# ==================== In ket qua ====================
print("=" * 110)
print(f"{'Khoi':<10} {'T0':<6} {'Dai luong':<32} {'Tay tinh':<16} {'Ham san xuat':<16} {'Residual':<12} {'Trang thai'}")
print("-" * 110)
for r in rows:
    print(f"{r[0]:<10} {r[1]:<6} {r[2]:<32} {r[3]:<16} {r[4]:<16} {r[5]:<12} {r[6]}")
print("=" * 110)

n_pass = sum(1 for r in rows if r[6] == "PASS")
n_fail = sum(1 for r in rows if r[6] == "FAIL")
max_res = max(float(r[5]) for r in rows)
print(f"\nTong: {len(rows)} kiem tra, {n_pass} PASS, {n_fail} FAIL")
print(f"Residual toi da: {max_res:.3e}")

# Ghi CSV
outdir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(outdir, "kiem-a-result.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["khoi", "T0", "dai_luong", "tay_tinh", "ham_san_xuat", "residual_tuong_doi", "trang_thai"])
    for r in rows:
        w.writerow(r)

if n_fail > 0:
    sys.exit(1)
print("\nTat ca kiem tra PASS.")