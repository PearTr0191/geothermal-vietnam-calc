"""Kiểm giả thuyết: cột CO3 và HCO3 của Bảng 2 (UNU-GTP số 17) là cùng một độ kiềm tính theo hai đơn vị.
Vào: ../tinh2/input/bang2.csv (chép từ nhap-A; mg/kg) và nguyên tử khối CIAAW đã dùng ở ../tinh2 (trung điểm khoảng).
Nếu CO3 và HCO3 cùng là một độ kiềm: mg CO3 / mg HCO3 = (M_CO3/2) / M_HCO3 ≈ hằng số."""
import csv, statistics as st
H, C, O = 1.007975, 12.0106, 15.9994          # ../tinh2/input/ciaaw-trich.csv (CIAAW 2024, trung điểm)
M_HCO3 = H + C + 3*O; M_CO3 = C + 3*O
ky_vong = (M_CO3/2)/M_HCO3
rows = []; bo_qua = []
for r in csv.DictReader(open('../tinh2/input/bang2.csv', encoding='utf-8')):
    r = {k.lower(): v for k, v in r.items()}
    try: co3 = float(r['co3'].replace(',', '.')); hco3 = float(r['hco3'].replace(',', '.'))
    except ValueError:
        bo_qua.append(r['sample']); continue
    rows.append((r['sample'], float(r['ph'].replace(',', '.')), co3, hco3, co3/hco3, (co3/(M_CO3/2))/(hco3/M_HCO3)))
out = ["# CO3 và HCO3 trong Bảng 2 (sinh bởi co3_ty_le.py)", "", "Trạng thái: agent đã làm, một agent khác đã kiểm (kiem-tra.md, đạt); chưa có người kiểm (Quý phải kiểm).", "",
       "Giả thuyết: hai cột là cùng một độ kiềm tính theo hai đơn vị. Khi đó mg CO3 / mg HCO3 = (M_CO3/2) / M_HCO3 = %.4f." % ky_vong, "",
       "| Mẫu | pH | CO3 (mg/kg) | HCO3 (mg/kg) | mg CO3 / mg HCO3 | meq(CO3) / meq(HCO3) |", "| --- | --- | --- | --- | --- | --- |"]
for s, ph, c, h, t, e in rows: out.append("| %s | %s | %s | %s | %.3f | %.3f |" % (s, ph, c, h, t, e))
t = [x[4] for x in rows]; e = [x[5] for x in rows]
out += ["", "Số mẫu có cả hai cột: %d. mg CO3 / mg HCO3: trung vị %.3f, nhỏ nhất %.3f, lớn nhất %.3f (kỳ vọng %.4f). meq(CO3)/meq(HCO3): trung vị %.3f, từ %.3f đến %.3f." %
        (len(rows), st.median(t), min(t), max(t), ky_vong, st.median(e), min(e), max(e)),
        "Số mẫu có tỉ lệ meq trong 0,9–1,1: %d trên %d." % (sum(0.9 <= x <= 1.1 for x in e), len(e)),
        "Khoảng pH của các mẫu này: %.1f đến %.1f." % (min(x[1] for x in rows), max(x[1] for x in rows))]
out += ["", "Mẫu bị bỏ qua vì thiếu số CO3 hoặc HCO3: %s." % (", ".join(bo_qua) or "không có"),
        "",
        "## Cách đọc và giới hạn",
        "- Đây là suy luận từ dữ liệu. Báo cáo không định nghĩa cột CO3; Bảng 1 (tr. 402) chỉ nói CO3 và HCO3 cùng được chuẩn độ trên mẫu Ru.",
        "- Ba mẫu có tỉ lệ meq ngoài 0,9–1,1 (M11, M24, M31) chưa giải thích được; có thể do sai số in, làm tròn hoặc đo.",
        "- Tỉ lệ gần hằng số chỉ cho biết hai cột tỉ lệ với nhau; không cho biết cột nào là số đo gốc hay đã có hiệu chỉnh nào.",
        "- Ba mẫu không có số CO3 (M33, M36, M53) không kiểm được."]
open('co3-ty-le.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out[-4:]))
