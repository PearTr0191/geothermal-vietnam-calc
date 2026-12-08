"""Áp quy tắc đã chốt lên kết quả của ../tinh2 (nhiệt kế theo bảng tính v3 không chính thức):
 - Mẫu chưa trưởng thành (Na–K–Mg): chỉ dùng silic. Mẫu cân bằng một phần: dùng silic, Na–K, K–Mg.
 - Mẫu không còn nhiệt kế hợp lệ thì loại, không quay lại dùng nhiệt kế đã loại.
 - Cân bằng điện tích: |CB|<5% dùng; 5–15% giữ, gắn cờ; >15% loại. Kịch bản bỏ các mẫu gắn cờ.
Ba cách tính cân bằng điện tích: (1) cột tác giả in ở Bảng 3, (2) định nghĩa bảng tính có CO3, (3) bảng tính, để trống CO3.
Nhiệt kế dùng: quartz conductive (Report!F), chalcedony conductive (Report!E), Na/K Arnórsson 1983 (Report!U), K/Mg Giggenbach 1986 (Report!V);
đây là các nhiệt kế tái lập xấp xỉ Bảng 3 (xem ../tinh2). Không gộp thành một số duy nhất cho mỗi mẫu. Không tính tiềm năng."""
import csv, statistics as st
T = '../tinh2/ket-qua/'
cb = {r['mau']: r for r in csv.DictReader(open(T+'can-bang-dien-tich.csv', encoding='utf-8'))}
nd = {r['mau']: r for r in csv.DictReader(open(T+'nhiet-do.csv', encoding='utf-8'))}
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None
mau = list(cb)
# Lưu ý: nếu một mẫu thuộc 'cân bằng hoàn toàn' thì mot_phan=False và mẫu chỉ dùng silic; quy tắc đã chốt không nói rõ ca này.
# Hiện dữ liệu không có mẫu nào như vậy nên không ảnh hưởng số.
SC = [('tác giả (Bảng 3)', 'nhom_theo_tac_gia'), ('bảng tính, có CO3', 'nhom_theo_bang_tinh'), ('bảng tính, để trống CO3', 'do_nhay_nhom_de_trong_CO3')]
rows = []
for m in mau:
    cls = nd[m]['phan_loai_Na_K_Mg']
    mot_phan = cls.startswith('cân bằng một phần'); chua_tt = cls.startswith('chưa trưởng thành')
    q, c = f(nd[m]['quartz_conductive']), f(nd[m]['chalcedony_conductive'])
    nk, km = f(nd[m]['NaK_Arnorsson1983']), f(nd[m]['KMg_Giggenbach1986'])
    ok = {}
    if q is not None: ok['quartz'] = q
    if c is not None: ok['chalcedony'] = c
    if mot_phan:
        if nk is not None: ok['Na-K Arnórsson'] = nk
        if km is not None: ok['K-Mg Giggenbach'] = km
    rows.append(dict(mau=m, nkm=('một phần' if mot_phan else 'chưa trưởng thành' if chua_tt else cls), co_silica=q is not None, hop_le=ok,
                     nhom={k: cb[m][col] for k, col in SC}))
out = ['# Kịch bản bỏ mẫu gắn cờ và quy tắc chọn nhiệt kế (sinh bởi kich_ban.py)', '',
       'Trạng thái: agent đã làm, một agent khác đã kiểm (kiem-tra.md, đạt); chưa có người kiểm (Quý phải kiểm).', '',
       'Đầu vào: kết quả của `tinh2` (bảng tính v3 không chính thức). Phân loại Na–K–Mg dựa trên hệ số 0,08 chưa đối chiếu với tài liệu gốc; mới được một agent đối chiếu bằng mắt với Hình 3 của báo cáo, chưa có người trong nhóm kiểm.', '']
nhom_hop_le = [r for r in rows if r['hop_le']]
out += ['Mẫu có ít nhất một nhiệt kế hợp lệ theo quy tắc: %d trên %d.' % (len(nhom_hop_le), len(rows)),
        'Mẫu không còn nhiệt kế hợp lệ (loại, không phụ thuộc cân bằng điện tích): %d (%s).' % (len(rows)-len(nhom_hop_le), ', '.join(r['mau'] for r in rows if not r['hop_le'])),
        'Trong đó chưa trưởng thành và không có silica: %s.' % ', '.join(r['mau'] for r in rows if not r['hop_le'] and r['nkm'] == 'chưa trưởng thành'), '',
        '## Số mẫu còn lại theo cách tính cân bằng điện tích và kịch bản', '',
        '| Cách tính CB | Kịch bản | Mẫu giữ lại (trong 24) | Còn nhiệt kế hợp lệ | Chỉ silic | Silic + cation | Chỉ cation (không silica) |', '| --- | --- | --- | --- | --- | --- | --- |']
tab = {}
for ten, _ in SC:
    for kb, giu in (('bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng")', {'dùng'}), ('giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ")', {'dùng', 'giữ, gắn cờ'})):
        keep = [r for r in rows if r['nhom'][ten] in giu]
        ok = [r for r in keep if r['hop_le']]
        chi_si = [r for r in ok if set(r['hop_le']) <= {'quartz', 'chalcedony'}]
        si_cat = [r for r in ok if r['co_silica'] and set(r['hop_le']) - {'quartz', 'chalcedony'}]
        chi_cat = [r for r in ok if not r['co_silica']]
        out.append('| %s | %s | %d | %d | %d | %d | %d |' % (ten, kb, len(keep), len(ok), len(chi_si), len(si_cat), len(chi_cat)))
        tab[(ten, kb)] = ok
out += ['', '## Khoảng nhiệt độ của các nhiệt kế hợp lệ (°C) theo kịch bản', '',
        'Mỗi dòng gộp mọi giá trị hợp lệ của các mẫu giữ lại, theo từng nhiệt kế. Không gộp các nhiệt kế thành một số cho mỗi mẫu.', '',
        '| Cách tính CB | Kịch bản | Nhiệt kế | n | nhỏ nhất | trung vị | lớn nhất |', '| --- | --- | --- | --- | --- | --- | --- |']
for (ten, kb), ok in tab.items():
    for nk in ('quartz', 'chalcedony', 'Na-K Arnórsson', 'K-Mg Giggenbach'):
        v = [r['hop_le'][nk] for r in ok if nk in r['hop_le']]
        if v: out.append('| %s | %s | %s | %d | %.1f | %.1f | %.1f |' % (ten, kb, nk, len(v), min(v), st.median(v), max(v)))
def sat(v):
    v = f(v)
    return v is not None and (abs(abs(v)-5) < 0.5 or abs(abs(v)-15) < 0.5)
COL = [('tác giả (Bảng 3)', 'CB_tac_gia_bang3_pct'), ('bảng tính, có CO3', 'CB_bang_tinh_pct'), ('bảng tính, để trống CO3', 'do_nhay_CB_neu_de_trong_CO3_pct')]
out += ['', '## Mẫu sát ngưỡng (trong 0,5 điểm % của 5% hoặc 15%)', '', 'Kết quả đếm đổi nếu sai số làm tròn đổi nhóm các mẫu này.', '']
for ten, col in COL:
    ds = ['%s (%.2f%%)' % (m, f(cb[m][col])) for m in mau if sat(cb[m][col])]
    out.append('- %s: %s' % (ten, ', '.join(ds) or 'không có'))
out += ['', '## Từng mẫu', '', 'Cột Na–K–Mg là phân loại theo bảng tính v3 với hệ số 0,08 chưa đối chiếu, không phải kết luận chắc. Theo lời văn của tác giả (tr. 406) phân loại này lệch ở 16 mẫu (xem tinh2); 6 mẫu bị loại ở đây phụ thuộc vào phân loại này.', '', '| Mẫu | Na–K–Mg (theo bảng tính) | Có silica | Nhiệt kế hợp lệ | CB tác giả | CB bảng tính có CO3 | CB bảng tính trống CO3 |', '| --- | --- | --- | --- | --- | --- | --- |']
for r in rows:
    out.append('| %s | %s | %s | %s | %s | %s | %s |' % (r['mau'], r['nkm'], 'có' if r['co_silica'] else 'không', ', '.join('%s %.1f' % kv for kv in r['hop_le'].items()) or 'không còn nhiệt kế hợp lệ', *[r['nhom'][k] for k, _ in SC]))
open('kich-ban.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out[2:16]))
