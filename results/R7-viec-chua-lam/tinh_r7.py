"""R7: các việc còn lại của kết quả 5 (Bang) và 6 (Quỳnh Phụ – Hưng Hà).
 A. Hệ số exergy của nước theo IAPWS-IF97 (thư viện iapws 1.5.5) và công suất điện chỉ thị phụ thuộc nhiệt độ cho Bang.
 B. Phép kiểm (b): tái lập đại lượng năng lượng của Hung et al. 2008 bằng định nghĩa của chính bài.
 C. Phép kiểm (c): thứ nguyên, giới hạn giải tích, hội tụ Monte Carlo của R5 và R6.
 D. Phép kiểm (d): không có tổng cấp công bố cùng định nghĩa; chỉ ghi lại lý do.
 E. Phép kiểm (e): công suất nhiệt mô hình so với lưu lượng nhiệt tự nhiên.
 F. Tầng chứa sâu bồn sông Hồng: không có A và h; chỉ tính ngược thể tích cần có để cho 13,1 MWe của luận án.
Đầu vào lấy từ ../R5-.../input/thong-so.csv và ../R6-.../input/thong-so.csv. Hạt giống 20261114.
Mọi số ở đây do agent tính, chưa có người trong nhóm kiểm."""
import csv, math, os, random, sys
from iapws import IAPWS97
HERE = os.path.dirname(os.path.abspath(__file__))
def load(p): return {r['nhan']: (float(r['min']), float(r['max'])) for r in csv.DictReader(open(os.path.join(HERE, p), encoding='utf-8'))}
P5 = load('../R5-nhiet-tich-tru-bang/input/thong-so.csv'); P6 = load('../R6-nhiet-tich-tru-quynh-phu-hung-ha/input/thong-so.csv')
SEED, N = 20261114, 100000
GN = 365.25 * 86400
NU = 0.4          # hệ số sử dụng (USGS Circular 790; Hung et al. 2008 trang PDF 5: "about 0,4 for the binary cycle")
F5, T30 = 0.95, 30
def hs(TC):
    w = IAPWS97(T=TC + 273.15, x=0); return w.h, w.s    # kJ/kg, kJ/(kg K); lỏng bão hòa
def eps_iapws(TR, T0):
    h, s = hs(TR); h0, s0 = hs(T0)
    return (h - h0 - (T0 + 273.15) * (s - s0)) / (h - h0)
def eps_cp(TR, T0):   # nguồn nhiệt dung hằng số nguội từ TR về T0
    a, b = TR + 273.15, T0 + 273.15
    return 1 - b * math.log(a / b) / (a - b)
class Grid:
    """Nội suy tuyến tính eps_iapws(TR) tại T0 cố định, bước 0,5 °C."""
    def __init__(s, T0, lo=30, hi=230):
        s.T0 = T0; s.lo = lo; s.step = 0.5
        s.v = [eps_iapws(lo + i * s.step, T0) for i in range(int((hi - lo) / s.step) + 1)]
    def __call__(s, TR):
        x = (TR - s.lo) / s.step; i = int(x); f = x - i
        return s.v[i] * (1 - f) + s.v[i + 1] * f
def pct(xs, p): xs = sorted(xs); return xs[int(p * len(xs))]
u = lambda r, ab: r.uniform(*ab)
out = ['# R7: các việc còn lại của kết quả 5 và 6 (sinh bởi tinh_r7.py)', '',
       'Trạng thái: agent đã làm; một agent khác đã kiểm (`kiem-tra.md`, đạt có điều kiện); chưa có người trong nhóm kiểm. Phiên bản Python %s, iapws %s.' % (sys.version.split()[0], __import__('iapws').__version__), '']
# ---------------- A ----------------
out += ['## A. Hệ số exergy của nước (IAPWS-IF97) và công suất điện chỉ thị của Bang', '',
        'ε = [h − h0 − T0·(s − s0)] / (h − h0), nước lỏng bão hòa ở T_R so với nước lỏng bão hòa ở T0 (kJ/kg và kJ/(kg·K), iapws.IAPWS97). Hiệu suất điện chỉ thị = ν·ε với ν = 0,4 (hệ số sử dụng, USGS Circular 790; cũng dùng trong Hung et al. 2008). Cột "cp hằng số" là công thức 1 − T0·ln(T_R/T0)/(T_R − T0) để so.', '',
        '| T_R (°C) | ε IAPWS, T0 = 15 | ε IAPWS, T0 = 25 | ε cp hằng số, T0 = 25 | ν·ε, T0 = 25 |', '| --- | --- | --- | --- | --- |']
for TR in (138.1, 150, 167, 176, 185, 200, 214):
    out.append('| %.1f | %.4f | %.4f | %.4f | %.4f |' % (TR, eps_iapws(TR, 15), eps_iapws(TR, 25), eps_cp(TR, 25), NU * eps_iapws(TR, 25)))
out += ['', 'Hằng số 10% của Cuong & Anh 2008 cao hơn ν·ε ở mọi T_R trong khoảng 138–214 °C (ν·ε từ 6,1% đến 9,2% ở T0 = 25 °C). Dùng ν·ε thì công suất điện chỉ thị thấp hơn hằng số 10%; mức giảm của P50 ghi ở dòng "Giảm" của bảng dưới (19,9% và 23,3% ở T0 = 25 °C; 14,1% và 17,4% ở T0 = 15 °C; bộ địa vật lý trước, bộ Hung sau). Pe tỉ lệ tuyến tính theo ν, nên các mức giảm này có điều kiện theo giả định ν = 0,4.', '']
G25, G15 = Grid(25), Grid(15)
def q1(Ad, Ar, hd, hy, TR, T0): return P5['rho_c'][0] * 1e6 * (Ad * Ar * 1e6) * ((hd - hy) * 1e3) * (TR - T0)
rc2 = P5['b2_rho_r'][0] * P5['b2_Cr'][0] * 1e3
def q2(A, h, TR, T0, phi): return rc2 * (1 - phi) * (A * 1e6) * h * (TR - T0)
def run_R5(T0, G):
    res = {}
    for bo in (1, 2):
        r = random.Random(SEED); W, Ec, Ex, Ee = [], [], [], []
        for _ in range(N):
            if bo == 1:
                Ad = u(r, P5['A_dai']); Ar = u(r, P5['A_rong']); hd = u(r, P5['h_day']); hy = u(r, P5['h_dinh']); TR = u(r, P5['T_R']); rg = u(r, P5['Rg'])
                q = q1(Ad, Ar, hd, hy, TR, T0)
            else:
                A = u(r, P5['b2_A']); h = u(r, P5['b2_h']); TR = u(r, P5['b2_T_R']); phi = u(r, P5['b2_phi']); q = q2(A, h, TR, T0, phi); rg = u(r, P5['b2_Rg'])
            th = rg * q / (T30 * GN) / 1e6
            W.append(th); Ec.append(th * 0.10 / F5); e = G(TR); Ex.append(th * NU * e / F5); Ee.append(NU * e)
        res[bo] = (W, Ec, Ex, Ee)
    return res
out += ['### Công suất điện chỉ thị của Bang: hằng số 10%% và theo exergy (Monte Carlo, hạt giống %d, %d lần, T0 = 25 °C)' % (SEED, N), '',
        'Cùng bộ đầu vào và cùng chuỗi số ngẫu nhiên như `R5`; chỉ thay hiệu suất. Công thức: công suất điện = công suất nhiệt trung bình × hiệu suất / F, F = 0,95, 30 năm.', '',
        '| Bộ | Đại lượng | P10 | P50 | P90 |', '| --- | --- | --- | --- | --- |']
for T0, G, tag in ((25, G25, 'T0 = 25 °C'), (15, G15, 'T0 = 15 °C')):
    R = run_R5(T0, G)
    for bo in (1, 2):
        W, Ec, Ex, Ee = R[bo]
        out.append('| %d (%s) | Công suất nhiệt TB (MWth) | %.1f | %.1f | %.1f |' % ((bo, tag) + tuple(pct(W, p) for p in (.1, .5, .9))))
        out.append('| %d (%s) | Điện chỉ thị, hằng số 10%% (MWe) | %.1f | %.1f | %.1f |' % ((bo, tag) + tuple(pct(Ec, p) for p in (.1, .5, .9))))
        out.append('| %d (%s) | Điện chỉ thị, theo exergy ν·ε (MWe) | %.1f | %.1f | %.1f |' % ((bo, tag) + tuple(pct(Ex, p) for p in (.1, .5, .9))))
        out.append('| %d (%s) | Hiệu suất ν·ε | %.3f | %.3f | %.3f |' % ((bo, tag) + tuple(pct(Ee, p) for p in (.1, .5, .9))))
        out.append('| %d (%s) | Giảm của P50 so với hằng số 10%% | | %.1f%% | |' % (bo, tag, 100 * (1 - pct(Ex, .5) / pct(Ec, .5))))
    if T0 == 25: R25 = R
out += ['', 'Giới hạn: ε tính cho nước lỏng bão hòa ở T_R (áp suất hồ chứa chưa biết; nước nén ở áp suất hồ chứa cho ε hơi khác); mọi nhiệt được coi là lấy ở nhiệt độ T_R rồi hạ về T0, nên ε này là cận trên của một chu trình thực. ν = 0,4 giữ nguyên theo USGS và Hung et al. Công suất điện vẫn là chỉ thị, chưa phải tiềm năng khai thác.', '']
# ---------------- B ----------------
out += ['## B. Phép kiểm (b): tái lập đại lượng năng lượng của Hung et al. 2008 (4,129 MW ở "90% probable", 13,678 MW ở "50% probable")', '',
       'Định nghĩa của bài (trang PDF 5): nhiệt dung và khối lượng riêng của đá 0,972 kJ/(kg·°C) và 2500 kg/m³, độ rỗng 3–7%, T_R 138,1–214,0 °C, diện tích 0,76–2,28 km² (trung bình 1,14), chiều dày 600–800 m, Rg 10–25%, nhiệt độ loại 25 °C, hệ số sử dụng 0,4, hệ số nhà máy 0,9, đời nhà máy 25 năm. Bài không ghi phân bố, không ghi cách đổi từ nhiệt sang điện và không ghi bao nhiêu lần chạy; ta thử hai cách đổi và hai phân bố diện tích.',
       'Cách 1: điện = Rg · q_R · ν / (0,9 · 25 năm). Cách 2: như cách 1 nhưng nhân thêm ε IAPWS (T0 = 25 °C). "90% probable" được hiểu là xác suất vượt 90% (P10 của nhóm); "50% probable" là P50.', '',
       '| Cách | Phân bố diện tích | P10 (MW) | P50 (MW) | Bài: P10 / P50 |', '| --- | --- | --- | --- | --- |']
def hung(cach, tri):
    r = random.Random(SEED); xs = []
    for _ in range(N):
        A = r.triangular(0.76, 2.28, 1.14) if tri else u(r, P5['b2_A'])
        h = u(r, P5['b2_h']); TR = u(r, P5['b2_T_R']); phi = u(r, P5['b2_phi']); rg = u(r, P5['b2_Rg'])
        q = q2(A, h, TR, 25, phi); e = NU * (G25(TR) if cach == 2 else 1.0)
        xs.append(rg * q * e / (0.9 * 25 * GN) / 1e6)
    return pct(xs, .1), pct(xs, .5)
for cach in (1, 2):
    for tri in (False, True):
        a, b = hung(cach, tri)
        out.append('| %d | %s | %.2f | %.2f | 4,129 / 13,678 |' % (cach, 'tam giác (mode 1,14)' if tri else 'đều', a, b))
def hung_det(cach, lo):
    A, h, TR, phi, rg = ((0.76, 600, 138.1, 0.07, 0.10) if lo else (2.28, 800, 214.0, 0.03, 0.25))
    e = NU * (G25(TR) if cach == 2 else 1.0)
    return rg * q2(A, h, TR, 25, phi) * e / (0.9 * 25 * GN) / 1e6
out += ['', 'Hai cận xác định (mọi đầu vào ở cận nhỏ nhất, rồi ở cận lớn nhất): cách 1 cho %.1f và %.1f MW; cách 2 cho %.2f và %.2f MW.' % (hung_det(1, True), hung_det(1, False), hung_det(2, True), hung_det(2, False)), '',
        '**Kết luận: không tái lập được số của Hung et al.** Cách 2 (có exergy) cho P10 thấp hơn 4,129 MW khoảng 19% và P50 thấp hơn 13,678 MW khoảng 2 lần; cách 1 (không exergy) cho số cao hơn 2,3 đến 4,5 lần. Bài gọi 4,129 MW là "minimum capacity" và 13,678 MW là "maximum capacity", kèm "90% probable" và "50% probable", và nói kết quả giống tính toán của J-Power năm 2006; bài không ghi phân bố, số lần chạy hay cách đổi nhiệt sang điện. Việc đọc hai số này là P10 và P50 chỉ là giả thuyết của nhóm, bài không xác nhận. Phép kiểm (b) cho kết quả 5 vì vậy **không tái lập được**; phần tái lập được là công thức của Cuong & Anh 2008 (22,0 và 61,9 MWe so với 22 và 63 đã công bố, do người kiểm ở R5 tính).', '']
# ---------------- C ----------------
out += ['## C. Phép kiểm (c)', '']
chk = []
def ok(name, cond, detail=''): chk.append((name, bool(cond), detail))
# thứ nguyên
ok('ρc 2,7 J/(cm³·°C) = 2,7e6 J/(m³·K)', abs(P5['rho_c'][0] * 1e6 - 2.7e6) < 1)
q_si = 2.7e6 * (1.5e3 * 0.5e3) * (2e3) * (167 - 15)     # J: J/(m3 K) * m2 * m * K
q_cgs = 2.7 * (1.5e5 * 0.5e5) * (2e5) * (167 - 15)      # J/(cm3 K) * cm2 * cm * K
ok('q_R theo m và theo cm trùng nhau', abs(q_si - q_cgs) / q_si < 1e-12, '%.4e J' % q_si)
ok('1 MW·năm: Rg·q_R/(t·s/năm) có đơn vị W', abs(1e16 / (30 * 365.25 * 86400) / 1e6 - 1e16 / 9.46728e8 / 1e6) < 1e-9 and abs(1e16 / (30 * GN) / 1e6 - 10.5627) < 1e-3, '%.4f MW cho Rg·q_R = 1e16 J (1 năm = 365,25 ngày)' % (1e16 / (30 * GN) / 1e6))
q2v = lambda A, h, TR, T0, phi: rc2 * (1 - phi) * A * 1e6 * h * (TR - T0)
ok('Bộ 2: 2500 kg/m³ × 0,972 kJ/(kg·K) = 2,43 J/(cm³·°C)', abs(rc2 / 1e6 - 2.43) < 1e-9)
# giới hạn giải tích
ok('q_R = 0 khi A = 0', q2v(0, 700, 180, 25, .05) == 0); ok('q_R = 0 khi h = 0', q2v(1, 0, 180, 25, .05) == 0); ok('q_R = 0 khi T_R = T0', q2v(1, 700, 25, 25, .05) == 0)
ok('q_R tuyến tính theo A (nhân đôi A thì nhân đôi q_R)', abs(q2v(2, 700, 180, 25, .05) / q2v(1, 700, 180, 25, .05) - 2) < 1e-12)
ok('ε = 0 khi T_R = T0', abs(eps_iapws(25.0001, 25)) < 1e-4); ok('ε tăng theo T_R', all(eps_iapws(a, 25) < eps_iapws(b, 25) for a, b in ((60, 100), (100, 150), (150, 214))))
ok('ε IAPWS gần ε cp hằng số (≤ 0,02) ở 138–214 °C', max(abs(eps_iapws(t, 25) - eps_cp(t, 25)) for t in (138.1, 167, 200, 214)) < 0.02, 'lệch lớn nhất %.4f' % max(abs(eps_iapws(t, 25) - eps_cp(t, 25)) for t in (138.1, 167, 200, 214)))
G = 4.1 / 100; Ts = 27.8; zs = [(167 - Ts) / G, (200 - Ts) / G]
ok('Dẫn nhiệt một chiều ổn định: T(z) = Ts + G·z tuyến tính; z(167) và z(200) khớp R4 (3,40 và 4,20 km)', abs(zs[0] / 1e3 - 3.40) < 0.01 and abs(zs[1] / 1e3 - 4.20) < 0.01, 'z = %.0f m và %.0f m' % tuple(zs))
ok('q = k·G: 2,04 W/(m·K) × 0,041 K/m = 83,6 mW/m²', abs(2.04 * 0.041 * 1e3 - 83.6) < 0.1)
# R6: kiểm V nước
ok('R6: 25 km² × 50 m × 0,30 = 3,75e8 m³', abs(25e6 * 50 * 0.30 - 3.75e8) < 1)
# hội tụ Monte Carlo
def conv_R5(bo, T0, G):
    rows = []
    for n in (25000, 50000, 100000, 200000):
        r = random.Random(SEED); W = []
        for _ in range(n):
            if bo == 1:
                Ad = u(r, P5['A_dai']); Ar = u(r, P5['A_rong']); hd = u(r, P5['h_day']); hy = u(r, P5['h_dinh']); TR = u(r, P5['T_R']); rg = u(r, P5['Rg']); q = q1(Ad, Ar, hd, hy, TR, T0)
            else:
                A = u(r, P5['b2_A']); h = u(r, P5['b2_h']); TR = u(r, P5['b2_T_R']); phi = u(r, P5['b2_phi']); q = q2(A, h, TR, T0, phi); rg = u(r, P5['b2_Rg'])
            W.append(rg * q / (T30 * GN) / 1e6)
        rows.append((n, [pct(W, p) for p in (.1, .5, .9)]))
    return rows
def conv_R6(T0):
    rows = []
    for n in (25000, 50000, 100000, 200000):
        r = random.Random(SEED); W = []
        for _ in range(n):
            h = u(r, P6['h']); TR = u(r, P6['T_R']); rg = u(r, P6['Rg'])
            W.append(rg * P6['rho_c'][0] * 1e6 * (P6['A'][0] * 1e6) * h * (TR - T0) / (T30 * GN) / 1e6)
        rows.append((n, [pct(W, p) for p in (.1, .5, .9)]))
    return rows
CV = {}
for lab, rows in (('R5 bộ 1, T0 25', conv_R5(1, 25, G25)), ('R5 bộ 2, T0 25', conv_R5(2, 25, G25)), ('R6, T0 15', conv_R6(15)), ('R6, T0 23,4', conv_R6(23.4)), ('R6, T0 27', conv_R6(27))):
    CV[lab] = rows
out += ['Kiểm tra từng mục (đạt khi điều kiện đúng). Các mục thứ nguyên và giới hạn giải tích là hằng đẳng: chúng cho thấy mã không đổi nghĩa chứ không phải kiểm độc lập. Mục dẫn nhiệt dùng Ts = 27,8 °C của R4 (đọc từ Hình 8), chỉ để kiểm công thức z = (T_R − Ts)/G. Ts ở đây là nhiệt độ mặt của phép kiểm R4, không phải T0_kb_b = 25 °C dùng trong R5; hai đại lượng không thay thế nhau và lựa chọn này không ảnh hưởng kết quả R7.', '', '| Mục | Kết quả | Chi tiết |', '| --- | --- | --- |']
for nm, c, d in chk: out.append('| %s | %s | %s |' % (nm, 'đạt' if c else 'KHÔNG ĐẠT', d))
out += ['', 'Hội tụ Monte Carlo (công suất nhiệt trung bình, MWth; cùng hạt giống, tăng số lần chạy). Tiêu chí của đề cương: P10, P50, P90 đổi dưới 1% khi tăng số lần chạy. Vì dùng cùng hạt giống, các mẫu của N nhỏ nằm trong mẫu của N lớn; bảng cho thấy độ ổn định của phân vị, không phải sai số lấy mẫu độc lập.', '',
        '| Trường hợp | N | P10 | P50 | P90 | thay đổi lớn nhất so với N trước (%) |', '| --- | --- | --- | --- | --- | --- |']
allconv = True
for lab, rows in CV.items():
    prev = None
    for n, v in rows:
        d = max(abs(a / b - 1) * 100 for a, b in zip(v, prev)) if prev else float('nan')
        out.append('| %s | %d | %.2f | %.2f | %.2f | %s |' % (lab, n, v[0], v[1], v[2], '-' if prev is None else '%.2f' % d))
        if prev is not None and n >= 100000 and d >= 1: allconv = False
        prev = v
out += ['', 'Hội tụ từ N = 50000 lên 100000 và 100000 lên 200000 dưới 1%%: **%s**.' % ('có' if allconv else 'không'),
        'Tổng vùng bằng tổng cả nước: chưa áp dụng, vì đề tài chưa cộng nhiều vùng (chỉ một điểm Bang và một vùng Quỳnh Phụ – Hưng Hà).', '']
# ---------------- D ----------------
out += ['## D. Phép kiểm (d): so với tổng cấp đã công bố', '',
        'Không làm được. Đề cương yêu cầu "chỉ khi định nghĩa hoàn toàn giống nhau". Các số công bố gần nhất khác định nghĩa: 23,7 MWe của Tran & Nguyen 2020 dùng phương pháp Muffler & Cataldi 1978 và không nêu diện tích hay chiều dày; 13,1 MWe của luận án cho tầng chứa sâu ở bồn sông Hồng không truy được về phép tính; Quỳnh Phụ – Hưng Hà nông không có tổng cấp công bố cho nhiệt tích trữ. Vì vậy (d) ghi "chưa áp dụng được" cho cả kết quả 5 và 6, không ghi "đạt".', '']
# ---------------- E ----------------
out += ['## E. Phép kiểm (e): công suất nhiệt mô hình so với lưu lượng nhiệt tự nhiên ṁ·(h(T_sp) − h(T0))', '',
        'Bang: lưu lượng 50 l/s (Hung et al. 2008, trang PDF 3) hoặc 40 l/s (Tran Anh Vu et al. 2017, tr. 289); nhiệt độ lớn nhất ghi được 105 °C (lỗ khoan 24 m, Hung et al.; Võ Công Nghiệp 2011 cũng ghi 105 °C). Chưa có nhiệt độ nước phun tự nhiên ở bề mặt, nên 105 °C là cận trên của T_sp và lưu lượng nhiệt tính ra là cận trên. 1 l/s lấy bằng ρ(T_sp) kg/s theo IAPWS.', '',
        '| ṁ (l/s) | T_sp (°C) | T0 (°C) | Lưu lượng nhiệt tự nhiên (MWth) | Mô hình bộ 2 P10 / P50 / P90 (MWth, T0 25) | Tỉ số P50 / tự nhiên | Bộ 1 P50 (MWth) | Tỉ số bộ 1 P50 / tự nhiên |', '| --- | --- | --- | --- | --- | --- | --- | --- |']
W1 = sorted(R25[1][0]); W2 = sorted(R25[2][0])
for lps in (40, 50):
    for T0 in (15, 25):
        w = IAPWS97(T=105 + 273.15, x=0); m = lps / 1000.0 / w.v      # kg/s
        flux = m * (w.h - hs(T0)[0]) / 1e3                           # MW
        out.append('| %d | 105 | %d | %.1f | %.1f / %.1f / %.1f | %.1f | %.1f | %.1f |' % (lps, T0, flux, pct(W2, .1), pct(W2, .5), pct(W2, .9), pct(W2, .5) / flux, pct(W1, .5), pct(W1, .5) / flux))
out += ['', 'Quỳnh Phụ – Hưng Hà: nước nóng lấy từ giếng, không có suối tự nhiên đo được; (e) theo định nghĩa không áp dụng. Đối chiếu gần nhất là mức sử dụng thực tế khoảng 0,53 MWt (sưởi ao cá ở Thái Bình, nước vào 41 °C, ra 27 °C; Tran & Nguyen 2020): P50 của mô hình 9,1 MWth ở T0 = 23,4 °C lớn gấp khoảng 17 lần. Đây là so với mức dùng, không phải lưu lượng tự nhiên.', '']
# ---------------- F ----------------
out += ['## F. Tầng chứa sâu của bồn sông Hồng: không có A và h; tính ngược thể tích cần có', '',
        'Không có nguồn cho diện tích hay chiều dày (Tran Trong Thang et al. 2020, tr. 10: cần thăm dò). Vì vậy **không có kết quả cho tầng này**. Bảng dưới chỉ trả lời câu hỏi ngược: thể tích tầng chứa (ρc = 2,7 J/(cm³·°C)) cần có để công suất điện chỉ thị đạt 13,1 MWe, con số của bản thông tin luận án, với hiệu suất ν·ε theo IAPWS (T0 = 23,4 °C, F = 0,95, 30 năm). T_R lấy 140 và 148 °C (khoảng nêu cho tầng sâu ở Thái Bình, Tran & Nguyen 2020); đây là điều kiện đầu vào giả định, không phải đo.', '',
        '| T_R (°C) | ε (T0 = 23,4) | ν·ε | Rg | Thể tích cần (km³) | Diện tích cần nếu h = 200 m (km²) | nếu h = 500 m | nếu h = 1000 m |', '| --- | --- | --- | --- | --- | --- | --- | --- |']
G234 = Grid(23.4)
for TR in (140, 148):
    e = G234(TR)
    for rg in (0.05, 0.20):
        Vm3 = 13.1e6 * F5 * T30 * GN / (rg * 2.7e6 * (TR - 23.4) * NU * e)
        out.append('| %d | %.4f | %.4f | %.2f | %.1f | %.1f | %.1f | %.1f |' % (TR, e, NU * e, rg, Vm3 / 1e9, Vm3 / 200 / 1e6, Vm3 / 500 / 1e6, Vm3 / 1000 / 1e6))
out += ['', 'Ghi chú: các diện tích trong bảng là diện tích cần để cho đúng 13,1 MWe, không phải ước lượng diện tích thật. Để so, vùng nước 37–50 °C của tầng nông rộng 25 km² (WGC 2020+1, tr. 1, 9).']
open(os.path.join(HERE, 'ket-qua-r7.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
