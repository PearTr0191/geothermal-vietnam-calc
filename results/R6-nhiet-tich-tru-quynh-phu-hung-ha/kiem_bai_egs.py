"""Kiểm số học của Tran et al. 2018 (12th Asian Geothermal Symposium): Bảng 1, Bảng 2 và câu '47 MWe x 2.800 km2 = 133.600 MWe'.
Vào: ../nguon-tinh-the-tich/tai-ve/egs.txt (pdftotext -layout của data/tran-2018-egs-red-river-AGS12-028.pdf)."""
import re, statistics as st
t = open('../nguon-tinh-the-tich/tai-ve/egs.txt', encoding='utf-8').read()
bang2 = [l for l in t.split('\n') if re.match(r'\s*\d+-SH\s', l)]
cuoi = [float(l.split()[-1]) for l in bang2]
print('số hàng Bảng 2:', len(bang2)); print('trung bình cột cuối (MWe/km3 theo bài):', round(st.mean(cuoi), 2), '| nhỏ nhất', min(cuoi), '| lớn nhất', max(cuoi))
print('47 x 2800 =', 47 * 2800, '(bài nêu 133.600); 133600 / 2800 =', round(133600 / 2800, 2), '(47 có thể là làm tròn của số này)')
print('trung bình x 2800 =', round(st.mean(cuoi) * 2800))
b1 = [int(x.replace('.', '')) for x in re.findall(r'\b\d+\.SH\s+(\d\.\d{3})', t)]
print('số giếng ở Bảng 1:', len(b1), '| chiều dày trầm tích (m): từ', min(b1), 'đến', max(b1))
