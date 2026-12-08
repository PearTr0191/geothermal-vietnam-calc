"""So hai lần nhập độc lập nhap-A và nhap-B (Bảng 2, 3, 5 của UNU-GTP 1996-17), theo vị trí ô. Ghi ra so-nhap.md."""
import csv
out = ['# So hai lần nhập Bảng 2, 3, 5 (sinh bởi so-nhap.py)', '']
tong_lech = 0
for t in ['bang2', 'bang3', 'bang5']:
    A = list(csv.reader(open(f'nhap-A/{t}.csv', encoding='utf-8')))
    B = list(csv.reader(open(f'nhap-B/{t}.csv', encoding='utf-8')))
    hdr = A[0]
    lech = []
    n = 0
    if len(A) != len(B):
        lech.append(('-', 'so_hang', len(A), len(B)))
    for i, (ra, rb) in enumerate(zip(A[1:], B[1:]), start=1):
        if len(ra) != len(rb):
            lech.append((i, 'so_cot', len(ra), len(rb)))
            continue
        for j, (a, b) in enumerate(zip(ra, rb)):
            if hdr[j] == 'dau_vao_chu_y':
                continue
            n += 1
            if a.strip() != b.strip():
                lech.append((ra[1], hdr[j], a, b))
    tong_lech += len(lech)
    out += [f'## {t}', '', f'Số ô so (không tính cột dau_vao_chu_y): {n}. Số ô lệch: {len(lech)}.', '']
    if lech:
        out += ['| mẫu | cột | A | B |', '| --- | --- | --- | --- |'] + [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in lech] + ['']
    ghi = [(r[1], r[-1]) for r in A[1:] if r[-1]] + [('B:' + r[1], r[-1]) for r in B[1:] if r[-1]]
    if ghi:
        out += ['Ô người nhập đánh dấu "?": ' + '; '.join(f'{s} {g}' for s, g in ghi), '']
out.append(f'Tổng số ô lệch: {tong_lech}.')
open('so-nhap.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
