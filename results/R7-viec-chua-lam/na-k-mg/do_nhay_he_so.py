"""Độ nhạy của phân loại Na-K-Mg theo hệ số 'immature' f (bảng tính v3 đặt f = 0,08 ở Ref!AQ30).
Đường cân bằng hoàn toàn đã đối chiếu với Giggenbach 1988 (phương trình 12, 13): trùng đến 4 chữ số ở 18 điểm 40-420 °C.
Đường 'immature' là đường cân bằng với Na, K nhân f; công thức không có trong Giggenbach 1988.
Với mẫu có sqrt(Mg) tại đường cân bằng hoàn toàn c_full và của mẫu c_s: đường immature c_f = c_full/(f*(1-c_full)+c_full);
mẫu 'chưa trưởng thành' nếu c_s > c_f; 'cân bằng một phần' nếu c_full <= c_s <= c_f; 'cân bằng hoàn toàn' nếu c_s < c_full."""
import csv
R = list(csv.DictReader(open('../../R3/tinh2/ket-qua/na-k-mg.csv', encoding='utf-8')))
def cls(r, f):
    cf = float(r['sqrtMg_tai_duong_can_bang_hoan_toan']); cs = float(r['sqrtMg_cua_mau'])
    c_f = cf / (f * (1 - cf) + cf)
    return 'chưa trưởng thành' if cs > c_f else ('cân bằng một phần' if cs >= cf else 'cân bằng hoàn toàn')
base = {r['mau']: cls(r, 0.08) for r in R}
spread = {r['mau']: float(r['sqrtMg_cua_mau']) for r in R}
out = ['# Độ nhạy của phân loại Na–K–Mg theo hệ số f (sinh bởi do_nhay_he_so.py)', '',
       'Hệ số f = 0,08 là giá trị của bảng tính v3 không chính thức (`Ref!AQ30`); Giggenbach 1988 không nêu đường này. Bảng đếm số mẫu (24) theo f.', '',
       '| f | chưa trưởng thành | cân bằng một phần | cân bằng hoàn toàn | mẫu đổi so với f = 0,08 |', '| --- | --- | --- | --- | --- |']
for f in (0.02, 0.04, 0.06, 0.07, 0.08, 0.09, 0.10, 0.12, 0.16, 0.25):
    c = {r['mau']: cls(r, f) for r in R}
    n = lambda k: sum(1 for v in c.values() if v == k)
    ch = [m for m in c if c[m] != base[m]]
    out.append('| %.2f | %d | %d | %d | %s |' % (f, n('chưa trưởng thành'), n('cân bằng một phần'), n('cân bằng hoàn toàn'), ', '.join(ch) or '-'))
# khoảng f mà phân loại của từng mẫu không đổi
out += ['', 'Với mỗi mẫu, f biên là giá trị f mà dưới đó mẫu không còn "chưa trưởng thành" (mẫu chưa trưởng thành khi f lớn hơn f biên):', '', '| Mẫu | sqrt(Mg) mẫu | đường hoàn toàn | f biên (chưa trưởng thành khi f > f biên) |', '| --- | --- | --- | --- |']
for r in R:
    cf = float(r['sqrtMg_tai_duong_can_bang_hoan_toan']); cs = float(r['sqrtMg_cua_mau'])
    # cs = cf/(f(1-cf)+cf)  => f = (cf/cs - cf)/(1-cf)
    fb = (cf / cs - cf) / (1 - cf) if cs > 0 else float('inf')
    out.append('| %s | %.4f | %.4f | %.3f |' % (r['mau'], cs, cf, fb))
open('do-nhay-he-so.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out[:20]))
