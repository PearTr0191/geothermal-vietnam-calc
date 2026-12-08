"""R6 (bản 2): nhiệt lượng tích trữ ở tầng nước nóng nông (Pleistocen, 37-50 °C) ở Quỳnh Phụ - Hưng Hà.
Chỉ cho sử dụng nhiệt trực tiếp (nhiệt độ dưới 100 °C), không tính điện. Cùng phương pháp với R5:
  q_R = rho_c * A * h * (T_R - T0);  nhiệt thu hồi = Rg * q_R;  công suất nhiệt trung bình = Rg * q_R / (t * số giây một năm)
Đầu vào: input/thong-so.csv. Ba giá trị T0 đều có nguồn. Hai phần: các tổ hợp cận và Monte Carlo (phân bố đều giữa hai cận, hạt giống cố định;
A và rho_c cố định, h, T_R, Rg lấy đều giữa hai cận)."""
import csv, random, sys
SEED, N = 20261114, 100000
GIAY_NAM = 365.25 * 86400
P = {r['nhan']: (float(r['min']), float(r['max'])) for r in csv.DictReader(open('input/thong-so.csv', encoding='utf-8'))}
rho = P['rho_c'][0] * 1e6
A = P['A'][0] * 1e6
def q_r(h_m, TR, T0): return rho * A * h_m * (TR - T0)
def mw(q, rg, t): return rg * q / (t * GIAY_NAM) / 1e6
t = P['t_khai_thac'][0]
hmin, hmax = P['h']; Tmin, Tmax = P['T_R']; gmin, gmax = P['Rg']
V = P['A'][0] * 1e6 * P['h'][0] * P['phi'][0]
KB = [('A', P['T0_kb_a'][0], 'T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ)'),
      ('B', P['T0_kb_b'][0], 'T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010)'),
      ('C', P['T0_kb_c'][0], 'T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020)')]
out = ['# R6 (bản 2): nhiệt lượng tích trữ ở tầng nước nóng nông Quỳnh Phụ – Hưng Hà (sinh bởi tinh.py)', '',
       'Trạng thái: agent đã làm (bản 2). Một agent khác đã kiểm bản 2 (`kiem-tra.md`, đạt, kèm điều kiện sửa nhẹ): các điểm đó đã sửa ở bản này, chưa kiểm lại. Bản 1 đã kiểm riêng (`kiem-tra-ban1.md`). Chưa có người kiểm.', '',
       'Kết quả chỉ là **ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện** của tầng nước nóng nông, dùng cho nhiệt trực tiếp; chỉ đúng trong khoảng đầu vào đã chọn, không phải tiềm năng khai thác và không phải cận trên chặt (chiều dày 100 m bị bỏ, ρc là giá trị cho độ rỗng 15%%, tầng này khoảng 30%%). Nước 37–50 °C, dưới ngưỡng 100 °C của đề tài. **Không tính công suất điện.** Đây không phải tầng chứa sâu mà luận án Trần Trọng Thắng nêu cho phát điện: bài WGC 2020+1 (tr. 10) viết, theo bản dịch của nhóm, rằng độ sâu và thể tích của tầng chứa sâu cần được thăm dò, tức chưa có diện tích hay chiều dày cho tầng đó. Bài nêu nhiệt độ tầng chứa sâu khoảng 140 °C (tr. 10); bản thông tin luận án nêu 148 °C.', '',
       'Phiên bản Python: %s. Không có yếu tố ngẫu nhiên ngoài hạt giống cố định.' % sys.version.split()[0], '',
       '## Kiểm lại thể tích nước nóng bài nêu', '',
       'A × h × độ rỗng = %.0f km² × %.0f m × %.2f = %.3e m³; bài nêu %.3e m³. %s' % (P['A'][0], P['h'][0], P['phi'][0], V, P['V_nuoc_bai'][0], 'Khớp.' if abs(V - P['V_nuoc_bai'][0]) < 1 else 'KHÔNG KHỚP.'), '',
       '## Đầu vào', '',
       '| Đại lượng | Nhỏ nhất | Lớn nhất | Nguồn | Loại |', '| --- | --- | --- | --- | --- |',
       '| Diện tích A (km²) | %g | %g | WGC 2020+1 bài 11091, tr. 1 và 9 | có nguồn |' % P['A'],
       '| Chiều dày h (m) | %g | %g | tr. 9 (50 m); tr. 4 (tầng qp toàn đồng bằng dày 0,6–55 m) | có nguồn; 55 m là tối đa của cả đồng bằng, không phải của khu nghiên cứu |' % P['h'],
       '| Nhiệt độ T_R (°C) | %g | %g | tr. 9 | có nguồn |' % P['T_R'],
       '| ρc (J/(cm³·°C)) | %g | %g | USGS Circular 790 tr. 20 | giá trị của Hoa Kỳ (độ rỗng 15%%); tầng qp có độ rỗng khoảng 30%% |' % P['rho_c'],
       '| T0 (°C) | 15; 23,4; 27 | | Circular 790; Doan et al. 2010; Tran & Nguyen 2020 | ba kịch bản đều có nguồn, ba nghĩa khác nhau (xem trên) |',
       '| Rg | %g | %g | quyết định đã chốt | lựa chọn của nhóm, mở rộng từ đánh giá điện địa nhiệt |' % P['Rg'], '',
       '## Các tổ hợp cận', '',
       '"Nhỏ nhất" dùng h, T_R, Rg đều nhỏ nhất; "lớn nhất" dùng đều lớn nhất. Hai cột chỉ cho biết bề rộng khoảng đầu vào, không phải khoảng tin cậy hay cận thực của đại lượng vật lý.', '',
       '| Kịch bản T0 | Đại lượng | Nhỏ nhất | Lớn nhất |', '| --- | --- | --- | --- |']
for k, T0, ten in KB:
    qa, qb = q_r(hmin, Tmin, T0), q_r(hmax, Tmax, T0)
    out += ['| %s | q_R, nhiệt lượng tích trữ (J) | %.3e | %.3e |' % (ten, qa, qb),
            '| %s | Nhiệt thu hồi trong %d năm (J) | %.3e | %.3e |' % (ten, t, gmin*qa, gmax*qb),
            '| %s | Công suất nhiệt trung bình (MWth) | %.1f | %.1f |' % (ten, mw(qa, gmin, t), mw(qb, gmax, t))]
out += ['', '## Monte Carlo (phân bố đều giữa hai cận, các đại lượng độc lập)', '',
        'Hạt giống %d, %d lần chạy, mô-đun `random` của Python. A và ρc cố định; h (50–55 m), T_R và Rg lấy đều giữa hai cận. Phân bố đều là lựa chọn đơn giản vì bài chỉ nêu hai số, không nêu giá trị thường gặp.' % (SEED, N), '',
        '| Kịch bản T0 | Đại lượng | P10 | P50 | P90 |', '| --- | --- | --- | --- | --- |']
mc = [['kich_ban', 'dai_luong', 'P10', 'P50', 'P90']]
for k, T0, ten in KB:
    rnd = random.Random(SEED); Q, R, W = [], [], []
    for _ in range(N):
        h = rnd.uniform(hmin, hmax); TR = rnd.uniform(Tmin, Tmax); rg = rnd.uniform(gmin, gmax)
        q = q_r(h, TR, T0); Q.append(q); R.append(rg*q); W.append(mw(q, rg, t))
    for nm, xs, fmt in (('q_R (J)', Q, '%.3e'), ('Nhiệt thu hồi trong %d năm (J)' % t, R, '%.3e'), ('Công suất nhiệt trung bình (MWth)', W, '%.1f')):
        xs.sort(); a, b, c = xs[int(.10*N)], xs[int(.50*N)], xs[int(.90*N)]
        out.append('| %s | %s | %s | %s | %s |' % (ten, nm, fmt % a, fmt % b, fmt % c)); mc.append([k, nm, a, b, c])
out += ['', '## Giới hạn', '',
        '- Chỉ cho tầng nước nóng nông (Pleistocen) dùng trực tiếp. Tầng chứa sâu chưa có diện tích hay chiều dày; vì vậy không có cơ sở tính công suất điện hay xác nhận con số 13,1 MWe trong bản thông tin luận án.',
        '- A = 25 km² là vùng nước 37–50 °C suy từ các giếng dân dụng. Chiều dày 50–55 m: 50 m là số bài dùng cho thể tích nước nóng; 55 m là tối đa của tầng qp trên toàn đồng bằng. Hình 3 của bài (tr. 4) không ghi số chiều dày; đoạn bài viết qp dày tới 100 m (tr. 8) mâu thuẫn với phần còn lại nên không dùng. Khoảng 50–55 m rất hẹp, nên bất định của h thực có thể lớn hơn nhiều so với khoảng này.',
        '- ρc 2,7 J/(cm³·°C) là giá trị của Hoa Kỳ (độ rỗng 15%); tầng qp có độ rỗng khoảng 30%.',
        '- T0 có ba kịch bản vì chưa có nhiệt độ bề mặt trung bình đo trực tiếp cho đồng bằng sông Hồng: 15 °C là giá trị của Hoa Kỳ; 23,4 °C là nhiệt độ trung bình năm của vùng bồn Hà Nội; 27 °C là nhiệt độ nước xả khi sưởi ao cá. Kết quả giảm khi T0 tăng vì nước chỉ nóng hơn nền vài chục độ.',
        '- Hệ số thu hồi 0,05–0,20 lấy từ đánh giá điện địa nhiệt; dùng cho nhiệt trực tiếp ở tầng nước nóng nông là mở rộng của nhóm, chưa có nguồn riêng. Nước nóng được nạp liên tục từ đới nứt sâu qua đứt gãy Vĩnh Ninh (tr. 9–10), nên nhiệt "tích trữ" trong tầng nông không phải toàn bộ nhiệt dùng trực tiếp được.',
        '- Một vùng nhỏ (Quỳnh Phụ – Hưng Hà), không phải toàn bồn sông Hồng.']
h100 = [mw(q_r(100, Tmax, T0), gmax, t) for _, T0, _ in KB]
h55 = [mw(q_r(hmax, Tmax, T0), gmax, t) for _, T0, _ in KB]
out += ['', '## Hệ quả của chiều dày 100 m (không dùng)', '', 'Nếu dùng h = 100 m (bài có nêu ở tr. 8), công suất nhiệt trung bình ở tổ hợp cận lớn nhất tăng từ %s MWth lên %s MWth (theo ba T0: 15; 23,4; 27 °C), tức gần gấp đôi.' % (' / '.join('%.1f' % x for x in h55), ' / '.join('%.1f' % x for x in h100)), '',
        '## Lưu ý về con số 13,1', '', 'Một số trong bảng trên có chữ số trùng 13,1 (ví dụ P50 của công suất nhiệt trung bình ở T0 = 15 °C). Số này là nhiệt (MWth) của tầng nước nóng nông, tính bằng phương pháp thể tích; 13,1 MWe trong bản thông tin luận án là công suất điện của tầng chứa sâu. Hai đại lượng khác loại, và trùng chữ số chỉ là ngẫu nhiên.']
open('ket-qua.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
csv.writer(open('ket-qua-monte-carlo.csv', 'w', encoding='utf-8', newline='')).writerows(mc)
print('\n'.join(l for l in out if l.startswith('| T0') and 'MWth' in l))
