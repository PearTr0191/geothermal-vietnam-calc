"""R5 (bản 2): nhiệt lượng tích trữ, công suất nhiệt và công suất điện chỉ thị của tầng chứa ở Bang (Quảng Bình).
Hai bộ đầu vào, cùng phương pháp thể tích (USGS Circular 790, phương trình 1: q_R = rho_c * V * (T_R - T0)):
  Bộ 1: kích thước đới điện trở suất thấp (Doan 2015; Tran Anh Vu 2016) và độ sâu đỉnh, đáy tầng chứa (Tran Anh Vu 2017); h = đáy - đỉnh = 3-5 km.
  Bộ 2: tham số của đánh giá thể tích đã công bố cho Bang (Nguyen Tien Hung et al. 2008): A 0,76-2,28 km2, h 600-800 m, T_R 138,1-214,0 °C, độ rỗng 3-7%, T0 25 °C, Rg 0,10-0,25.
Nhiệt thu hồi = Rg * q_R; công suất nhiệt trung bình = Rg * q_R / (t * số giây một năm);
công suất điện chỉ thị = công suất nhiệt trung bình * nc / F  (công thức E = Q*Rf*nc/(F*L) của Cuong & Anh 2008, nc = 10%, F = 95%).
Bộ 2 chỉ tính nhiệt của đá (bỏ số hạng nhiệt trong nước vì chưa có entanpi nước có nguồn); độ rỗng 3-7% nên số hạng bị bỏ khoảng vài phần trăm đến vài chục phần trăm tùy giả định.
Đầu vào: input/thong-so.csv. Monte Carlo: phân bố đều giữa hai cận, các đại lượng độc lập, hạt giống cố định."""
import csv, random
SEED, N = 20261114, 100000
GIAY_NAM = 365.25 * 86400
P = {r['nhan']: (float(r['min']), float(r['max'])) for r in csv.DictReader(open('input/thong-so.csv', encoding='utf-8'))}
t = P['t_khai_thac'][0]; nc = P['nc_chuyen_doi'][0]; Fh = P['F_he_so_nha_may'][0]
def cs_nhiet(q, rg): return rg * q / (t * GIAY_NAM) / 1e6                  # MWth
def cs_dien(q, rg): return cs_nhiet(q, rg) * nc / Fh                       # MWe chỉ thị
# bộ 1
rho1 = P['rho_c'][0] * 1e6
def q1(A_km2, h_km, TR, T0): return rho1 * (A_km2 * 1e6) * (h_km * 1e3) * (TR - T0)
A1 = (P['A_dai'][0] * P['A_rong'][0], P['A_dai'][1] * P['A_rong'][1]); h1 = (P['h_day'][0] - P['h_dinh'][1], P['h_day'][1] - P['h_dinh'][0])
# bộ 2
rc2 = P['b2_rho_r'][0] * P['b2_Cr'][0] * 1e3                               # J/(m3.K) của đá đặc
def q2(A_km2, h_m, TR, T0, phi): return rc2 * (1 - phi) * (A_km2 * 1e6) * h_m * (TR - T0)
def mc(fn, ranges, N=N, seed=SEED):
    rnd = random.Random(seed); Q, R, W, E = [], [], [], []
    for _ in range(N):
        q, rg = fn(rnd); Q.append(q); R.append(rg * q); W.append(cs_nhiet(q, rg)); E.append(cs_dien(q, rg))
    return [sorted(x) for x in (Q, R, W, E)]
def pct(xs): return xs[int(.10*len(xs))], xs[int(.50*len(xs))], xs[int(.90*len(xs))]
def u(rnd, ab): return rnd.uniform(*ab)
SETS = []
for T0n, T0, ten in (('A', P['T0_kb_a'][0], 'T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ)'), ('B', P['T0_kb_b'][0], 'T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại)')):
    f1 = lambda rnd, T0=T0: (q1(u(rnd, P['A_dai']) * u(rnd, P['A_rong']), u(rnd, P['h_day']) - u(rnd, P['h_dinh']), u(rnd, P['T_R']), T0), u(rnd, P['Rg']))
    f2 = lambda rnd, T0=T0: (q2(u(rnd, P['b2_A']), u(rnd, P['b2_h']), u(rnd, P['b2_T_R']), T0, u(rnd, P['b2_phi'])), u(rnd, P['b2_Rg']))
    SETS.append((T0n, T0, ten, mc(f1, None), mc(f2, None)))
out = ['# R5 (bản 2): nhiệt lượng tích trữ ở Bang, hai bộ đầu vào (sinh bởi tinh.py)', '',
       'Trạng thái: agent đã làm (bản 2). Một agent khác đã kiểm bản 2 (`kiem-tra.md`): số, phép tính và nguồn đúng; các điểm câu chữ nêu trong đó đã sửa ở bản này, chưa kiểm lại. Chưa có người kiểm. Bản 1 đã kiểm riêng (`kiem-tra-ban1.md`).', '',
       'Kết quả chỉ là **ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện** của khối các nguồn mô tả, chưa phải tiềm năng khai thác, và không phải cận trên chặt (đã nhân hệ số thu hồi; một đánh giá đã công bố cho kết quả cao hơn). Một điểm duy nhất (Bang).', '',
       'Phương pháp: USGS Circular 790, phương trình 1: q_R = ρc · V · (T_R − T0). Nhiệt thu hồi = Rg · q_R. Công suất nhiệt trung bình = Rg · q_R / 30 năm. **Công suất điện chỉ thị** = công suất nhiệt trung bình × nc / F, với nc = 10% và F = 95% (công thức E = Q·Rf·nc/(F·L) của Cuong & Anh 2008). nc là hằng số đơn giản "thường lấy 10% cho hệ nước nóng", không phụ thuộc nhiệt độ và không phải hiệu suất chu trình nhị phân tính từ exergy.', '',
       '## Hai bộ đầu vào', '',
       '| Đại lượng | Bộ 1: địa vật lý và độ sâu (bản 1) | Bộ 2: đánh giá thể tích đã công bố (Hung et al. 2008) |', '| --- | --- | --- |',
       '| Diện tích A (km²) | %.2f – %.2f (1,5 km × 0,5–1,3 km) | %.2f – %.2f |' % (A1 + P['b2_A']),
       '| Chiều dày h | %.1f – %.1f km (đáy − đỉnh: 6–7 trừ 2–3 km) | %.0f – %.0f m |' % (h1 + P['b2_h']),
       '| Nhiệt độ tầng chứa T_R (°C) | %g – %g | %g – %g |' % (P['T_R'] + P['b2_T_R']),
       '| Nhiệt dung | ρc = %g J/(cm³·°C), đá cộng nước (Hoa Kỳ) | ρ_r·C_r = %.2f J/(cm³·°C) của đá đặc, nhân (1 − φ), φ = %g–%g; bỏ nước |' % (P['rho_c'][0], rc2 / 1e6, P['b2_phi'][0], P['b2_phi'][1]),
       '| Hệ số thu hồi Rg | %g – %g (quyết định của nhóm) | %g – %g (bài nêu) |' % (P['Rg'] + P['b2_Rg']), '',
       '## Các tổ hợp cận', '',
       '"Nhỏ nhất" dùng mọi đầu vào ở cận nhỏ nhất, "lớn nhất" dùng mọi đầu vào ở cận lớn nhất. Hai cột chỉ cho biết bề rộng của khoảng đầu vào, không phải khoảng tin cậy.', '',
       '| Bộ | Kịch bản T0 | Đại lượng | Nhỏ nhất | Lớn nhất |', '| --- | --- | --- | --- | --- |']
for T0n, T0, ten, r1, r2 in SETS:
    a = q1(A1[0], h1[0], P['T_R'][0], T0), q1(A1[1], h1[1], P['T_R'][1], T0)
    b = q2(P['b2_A'][0], P['b2_h'][0], P['b2_T_R'][0], T0, P['b2_phi'][1]), q2(P['b2_A'][1], P['b2_h'][1], P['b2_T_R'][1], T0, P['b2_phi'][0])
    for bo, (qa, qb), rg in ((1, a, P['Rg']), (2, b, P['b2_Rg'])):
        out += ['| %d | %s | q_R (J) | %.3e | %.3e |' % (bo, ten, qa, qb),
                '| %d | %s | Công suất nhiệt trung bình (MWth) | %.1f | %.1f |' % (bo, ten, cs_nhiet(qa, rg[0]), cs_nhiet(qb, rg[1])),
                '| %d | %s | Công suất điện chỉ thị (MWe) | %.1f | %.1f |' % (bo, ten, cs_dien(qa, rg[0]), cs_dien(qb, rg[1]))]
out += ['', '## Monte Carlo (phân bố đều giữa hai cận, các đại lượng độc lập)', '',
        'Hạt giống %d, %d lần chạy, mô-đun `random` của Python. Bộ 2: diện tích, chiều dày, nhiệt độ, độ rỗng, Rg đều lấy đều giữa hai cận (bài Hung cho diện tích nhỏ nhất, trung bình, lớn nhất là 0,76, 1,14, 2,28 km²; phân bố đều bỏ qua việc trung bình lệch về phía nhỏ). Bộ 1: chiều dài đới và khối lượng riêng cố định; chiều dài 1,5 km không đổi.' % (SEED, N), '',
        '| Bộ | Kịch bản T0 | Đại lượng | P10 | P50 | P90 |', '| --- | --- | --- | --- | --- | --- |']
mc_csv = [['bo', 'T0', 'dai_luong', 'P10', 'P50', 'P90']]
for T0n, T0, ten, r1, r2 in SETS:
    for bo, (Q, R, W, E) in ((1, r1), (2, r2)):
        for nm, xs, fmt in (('q_R (J)', Q, '%.3e'), ('Nhiệt thu hồi trong %d năm (J)' % t, R, '%.3e'), ('Công suất nhiệt trung bình (MWth)', W, '%.1f'), ('Công suất điện chỉ thị (MWe)', E, '%.1f')):
            a, b, c = pct(xs); out.append('| %d | %s | %s | %s | %s | %s |' % (bo, ten, nm, fmt % a, fmt % b, fmt % c)); mc_csv.append([bo, T0n, nm, a, b, c])
out += ['', '## So với các đánh giá đã công bố cho Bang', '',
        'Các số dưới đây là số của tác giả các bài, không phải kết quả của nhóm. Chúng khác nhau khoảng 21 lần (63 so với 3 MWe), tức khoảng 1,3 bậc độ lớn.', '',
        '| Nguồn | Diện tích | Chiều dày | T_R | Công suất điện |', '| --- | --- | --- | --- | --- |',
        '| Tran Anh Vu et al. 2017 (tr. 298) | không nêu | không nêu | 167–200 °C | 3–4 MWe (đồ thị theo nhiệt độ và lưu lượng 40 l/s) |',
        '| Nguyen Tien Hung et al. 2008 (trang PDF 1, 5) | 0,76–2,28 km² | 600–800 m | 138,1–214,0 °C | 4,129 MWe (90% xác suất) – 13,678 MWe (50% xác suất) |',
        '| Nguyen Thac Cuong, Nguyen Tuan Anh 2008 (trang PDF 3–4) | 20–30 km² (từ địa chấn dầu khí 1985) | 800–1000 m | 140–150 °C | 22–63 MWe (nhiệt độ cơ sở 120 °C, nhiệt độ tiêm trở lại) |',
        '| Tran Trong Thang, Nguyen Thac Cuong 2020 (WGC 2020+1, Bảng 3, trang PDF 6) | không nêu | không nêu | 214 °C | 23,7 MWe (phương pháp Muffler & Cataldi 1978) |', '',
        'Tran Anh Vu et al. 2017 và Hung et al. 2008 cho 3–14 MWe; Cuong & Anh 2008 và bài tổng quan 2020 cho 22–63 MWe. Hung và Cuong & Anh khác nhau chủ yếu ở diện tích (0,76–2,28 km² so với 20–30 km²); nhiệt độ cơ sở 120 °C của Cuong & Anh (nhiệt độ tiêm trở lại) làm kết quả của họ thấp đi theo chiều ngược lại, khoảng 4–6 lần so với dùng nhiệt độ môi trường.', '',
        'Đặt cạnh nhau (T0 = 25 °C, Monte Carlo). Hung et al. nêu 4,129 MWe với "90%% xác suất" và 13,678 MWe với "50%% xác suất"; theo cách hiểu thông thường (xác suất vượt) hai số này tương ứng P10 và P50 của nhóm. Công suất điện chỉ thị của bộ 2 có P10 = %.1f, P50 = %.1f, P90 = %.1f MWe: P10 gần số của Hung, P50 thấp hơn số của Hung khoảng 2 lần, và khoảng này cùng bậc với 3–4 MWe của Tran Anh Vu 2017. Bộ 1 có P10–P50–P90 là %.1f / %.1f / %.1f MWe, gần khoảng 22–63 MWe của Cuong & Anh 2008; sự gần này có phần do triệt tiêu ngẫu nhiên (thể tích nhỏ hơn bù cho ΔT lớn hơn của Cuong & Anh, vốn dùng nhiệt độ cơ sở 120 °C). Đây là so bậc độ lớn, không phải tái lập: nhóm không có cùng bộ giả định, cùng phân bố xác suất hay cùng hiệu suất chuyển đổi.' % (pct(SETS[1][4][3]) + pct(SETS[1][3][3])), '',
        '## Giới hạn', '',
        '- Bộ 1: chiều dày 3–5 km là hiệu của đáy (6–7 km) và đỉnh (2–3 km) tầng chứa trong bài Bang 2017; bài không ghi chiều dày. Hai đánh giá thể tích đã công bố nêu chiều dày (Hung 2008: 600–800 m; Cuong & Anh 2008: 800–1000 m); chiều dày đó nhỏ hơn 3–5 km của bộ 1 từ 3,0 đến 8,3 lần. Hai bài còn lại (Tran Anh Vu 2017, bài tổng quan 2020) không nêu chiều dày. Kết quả của bộ 1 vì vậy nên coi là lỏng; bộ 2 gần với thực hành đã công bố hơn. Gán một T_R cho cả cột dày 3–5 km cũng là đơn giản hóa.',
        '- Bộ 2: các tham số của Hung et al. (2008) được chính bài mô tả là tính từ địa chất, cấu trúc, địa hình và so sánh với các nguồn khác ở Việt Nam, vì ở Bang chưa có số liệu địa vật lý sâu hay giếng sâu; không phải số đo. Phép tính diện tích in trong bài ghi sai đơn vị và có lỗi gõ ở cận lớn nhất; các số 0,76, 1,14, 2,28 khớp khi hiểu kết quả là m².',
        '- Bộ 2 bỏ nhiệt trong nước vì chưa có entanpi hay nhiệt dung nước có nguồn trong tài liệu của nhóm. Người kiểm ước số hạng này khoảng 5–13% số hạng đá (bằng nhiệt dung nước chưa có nguồn trong tài liệu của nhóm); bỏ nó làm kết quả thấp đi. Bộ 1 dùng ρc của Hoa Kỳ (đá 2,5 J/(cm³·°C), độ rỗng 15%).',
        '- Bài Hung ghi hệ số sử dụng 0,4 (USGS 1979), hệ số nhà máy 0,9 và đời nhà máy 25 năm; nhóm dùng nc = 10%, F = 95% và 30 năm theo Cuong & Anh 2008 và quyết định đã chốt. Công suất điện chỉ thị vì vậy không tái lập được 4,129–13,678 MWe của Hung: bài này tính theo phân bố xác suất (90% và 50%) mà nhóm không có.',
        '- nc = 10% là hằng số, không phụ thuộc nhiệt độ; chu trình nhị phân thực tế phụ thuộc nhiệt độ tầng chứa và nhiệt độ ngưng tụ. Công suất điện chỉ là bậc độ lớn.',
        '- T0: 15 °C là giá trị của Hoa Kỳ (USGS Circular 790); 25 °C là nhiệt độ môi trường trung bình năm mà Hung et al. (2008) dùng làm nhiệt độ loại. Việc chọn nhiệt độ cơ sở (15, 25 hay 120 °C như Cuong & Anh) đổi kết quả nhiều hơn người đọc thường nghĩ: chênh lệch giữa T0 = 15 và 25 °C là vài phần trăm với T_R cao, còn dùng 120 °C làm giảm kết quả theo bậc độ lớn.',
        '- Một điểm duy nhất (Bang), không phải tiềm năng của đới đứt gãy Trung Bộ.', '- Công suất điện chỉ thị dùng nc = 10% theo Cuong & Anh 2008; chủ dự án chưa xác nhận việc giữ cột này (xem `CLAUDE.md`, ghi chú quyết định).']
open('ket-qua.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
import csv as _c; _c.writer(open('ket-qua-monte-carlo.csv', 'w', encoding='utf-8', newline='')).writerows(mc_csv)
print('\n'.join(l for l in out if l.startswith('| ') and ('MWth' in l or 'MWe' in l))[:3500])
