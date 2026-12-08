"""Monte Carlo cho kịch bản bỏ/giữ mẫu gắn cờ cân bằng điện tích (Nam Trung Bộ, 24 mẫu của UNU-GTP số 17).
Đầu vào: kết quả của ../../R3/tinh2 (bảng tính v3 không chính thức), quy tắc chọn nhiệt kế đã chốt.
Quy tắc khung đều theo mẫu: mỗi lần chạy, mỗi mẫu giữ lại rút T ~ Uniform(lo, hi) với
lo = min(địa nhiệt kế hợp lệ của mẫu), hi = max(...) — mỗi mẫu vẽ độc lập trong khoảng của mình,
không còn chọn một nhiệt kế rời rạc. Mẫu chưa trưởng thành chỉ dùng chalcedony/quartz (đúng đề cương VI.2);
mẫu cân bằng một phần dùng thêm Na–K Arnorsson 1983 và K–Mg Giggenbach 1986, nên khoảng đã được nới
để bao gồm cả giá trị cation (ví dụ M13: Na–K 163,64 °C). M12 không silica → U(K–Mg 87,2; Na–K 109,1)
tự nhiên, không cần trường hợp riêng. Rồi lấy trung vị và cực đại trên các mẫu, như hiện tại.
Không có bất định số đo nào được thêm vào (chỉ lấy mẫu nhiệt kế trong [lo, hi] của mỗi mẫu).
Hạt giống 20261114, 100000 lần. Không phải tiềm năng, chỉ là nhiệt độ tầng chứa suy từ nước suối."""
import csv, random, statistics as st

T = '../../R3/tinh2/ket-qua/'
with open(T + 'can-bang-dien-tich.csv', encoding='utf-8') as f:
    cb = {r['mau']: r for r in csv.DictReader(f)}
with open(T + 'nhiet-do.csv', encoding='utf-8') as f:
    nd = {r['mau']: r for r in csv.DictReader(f)}

def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None

SC = [('bỏ CO3 (chính)', 'do_nhay_nhom_de_trong_CO3'), ('có CO3 (bảng tính)', 'nhom_theo_bang_tinh'), ('cột tác giả (Bảng 3)', 'nhom_theo_tac_gia')]

samples = {}   # full valid set: chưa trưởng thành → chalcedony/quartz; cân bằng một phần → + Na–K, K–Mg
silica = {}    # quartz/chalcedony only
for m in cb:
    cls = nd[m]['phan_loai_Na_K_Mg']; mot_phan = cls.startswith('cân bằng một phần')
    ok = {}
    for nm, col in (('quartz', 'quartz_conductive'), ('chalcedony', 'chalcedony_conductive')):
        v = f(nd[m][col])
        if v is not None: ok[nm] = v
    if mot_phan:
        for nm, col in (('Na-K', 'NaK_Arnorsson1983'), ('K-Mg', 'KMg_Giggenbach1986')):
            v = f(nd[m][col])
            if v is not None: ok[nm] = v
    samples[m] = ok
    silica[m] = {k: v for k, v in ok.items() if k in ('quartz', 'chalcedony')}

SEED, N = 20261114, 100000

def pct(xs, p): return xs[min(len(xs)-1, int(p*len(xs)))]
def bounds(vals):
    return (min(vals), max(vals)) if vals else None

def run(use, pool, uniform):
    if not use:
        raise ValueError('Không có mẫu hợp lệ để chạy Monte Carlo')
    if uniform:
        b = {m: bounds(list(pool[m].values())) for m in use}
        assert all(pair is not None and pair[0] <= pair[1] for pair in b.values())
        use2 = [m for m in use if b.get(m) is not None]
        rnd = random.Random(SEED)
        med, mx = [], []
        for _ in range(N):
            v = [rnd.uniform(*b[m]) for m in use2]
            med.append(st.median(v)); mx.append(max(v))
    else:
        # phương pháp cũ: chọn một nhiệt kế rời rạc trong tập hợp hợp lệ của mỗi mẫu (giữ lại để so sánh tái lập)
        rnd = random.Random(SEED)
        med, mx = [], []
        for _ in range(N):
            v = [rnd.choice(list(pool[m].values())) for m in use]
            med.append(st.median(v)); mx.append(max(v))
    assert len(med) == N and len(mx) == N
    med.sort(); mx.sort()
    return (use2 if uniform else use), [pct(med, p) for p in (.1, .5, .9)], [pct(mx, p) for p in (.1, .5, .9)]

def fmt_row(ten, kb, method, keep, n_use, med, mx):
    if med is None:
        return '| %s | %s | %s | %d | 0 | không có | không có |' % (ten, kb, method, keep)
    return '| %s | %s | %s | %d | %d | %.1f / %.1f / %.1f | %.1f / %.1f / %.1f |' % ((ten, kb, method, keep, n_use) + tuple(med) + tuple(mx))

def f1(x):
    return ('%.1f' % x).replace('.', ',')

def f2(x):
    return ('%.2f' % x).replace('.', ',')

def signed(x):
    return ('%+.1f' % x).replace('.', ',').replace('-', '−')

M13 = samples['M13']
m13_desc = ' / '.join((f"chalcedony {f2(M13['chalcedony'])}", f"quartz {f2(M13['quartz'])}",
                       f"Na–K Arnorsson 1983 {f2(M13['Na-K'])}", f"K–Mg Giggenbach 1986 {f2(M13['K-Mg'])}"))
m13_lo, m13_hi = bounds(list(M13.values()))
m13_silica_hi = bounds(list(silica['M13'].values()))[1]
M12 = samples['M12']
m12_range = f"U(K–Mg {f2(M12['K-Mg'])}; Na–K {f2(M12['Na-K'])})"
comparisons = []

out = ['# Monte Carlo của kịch bản bỏ mẫu gắn cờ (sinh bởi mc_kich_ban.py)', '',
       'Trạng thái: agent đã làm; chưa có agent kiểm; chưa có người kiểm. Nhiệt độ tầng chứa suy từ nước suối, không phải tiềm năng.', '',
       'Cách làm: mỗi lần chạy, với mỗi mẫu giữ lại, rút nhiệt kế theo phân phối đều trên khoảng [lo, hi] với',
       'lo = min(địa nhiệt kế hợp lệ của mẫu), hi = max(...) — mỗi mẫu vẽ độc lập trong khoảng của mình, không còn',
       'chọn một nhiệt kế rời rạc. Mẫu chưa trưởng thành chỉ dùng chalcedony/quartz; mẫu cân bằng một phần dùng thêm',
       'Na–K Arnorsson 1983 và K–Mg Giggenbach 1986, nên khoảng đã được nới để bao gồm cả giá trị cation (ví dụ M13: Na–K %s °C).' % f2(M13['Na-K']),
       'M12 không silica → %s tự nhiên, không cần trường hợp riêng. Rồi lấy' % m12_range,
       'trung vị và cực đại trên các mẫu, như hiện tại. Hạt giống %d, %d lần.' % (SEED, N), '',
       'Cách tính cân bằng điện tích chính: **bỏ cột CO3**. Lý do: ở 21 mẫu có số CO3, đương lượng CO3 gần bằng đương lượng HCO3 (trung vị 0,991), nên cộng cả hai có thể đếm độ kiềm hai lần; bỏ CO3 giữ đủ 24 mẫu và lệch cột tác giả ít hơn (7,98 điểm % so với 19,25 khi có CO3). Hai cách còn lại đưa ra để so.', '',
       '| Cách tính CB | Kịch bản | Phương pháp | Mẫu giữ | Mẫu dùng | Trung vị: P10 / P50 / P90 (°C) | Cực đại: P10 / P50 / P90 (°C) |', '| --- | --- | --- | --- | --- | --- | --- |']
csvrows = [['cb', 'kich_ban', 'mau_giu', 'mau_co_nhiet_ke', 'med_P10', 'med_P50', 'med_P90', 'max_P10', 'max_P50', 'max_P90']]
cmprows = [['cb', 'kich_ban', 'mau_giu', 'mau_co_nhiet_ke', 'phuong_thuc', 'med_P10', 'med_P50', 'med_P90', 'max_P10', 'max_P50', 'max_P90']]

for ten, col in SC:
    for kb, giu in (('chỉ giữ mẫu "dùng"', {'dùng'}), ('giữ "dùng" và "gắn cờ"', {'dùng', 'giữ, gắn cờ'})):
        keep = [m for m in cb if cb[m][col] in giu]
        use = [m for m in keep if samples[m]]
        n_keep = len(keep)
        if not use:
            out.append(fmt_row(ten, kb, 'mới: Uniform([lo, hi]) gồm cation', n_keep, 0, None, None))
            continue
        use_sil = [m for m in use if silica[m]]
        _, med_old, mx_old = run(use, samples, False)
        _, med_new, mx_new = run(use, samples, True)
        _, med_sil, mx_sil = run(use_sil, silica, True)
        out.append(fmt_row(ten, kb, 'cũ: chọn nhiệt kế rời rạc', n_keep, len(use), med_old, mx_old))
        out.append(fmt_row(ten, kb, 'mới: Uniform([lo, hi]) gồm cation', n_keep, len(use), med_new, mx_new))
        out.append(fmt_row(ten, kb, 'chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony', n_keep, len(use_sil), med_sil, mx_sil))
        csvrows.append([ten, kb, n_keep, len(use)] + ['%.2f' % x for x in med_new + mx_new])
        for label, n_used, med, mx in (('cũ: chọn nhiệt kế rời rạc', len(use), med_old, mx_old),
                                       ('mới: Uniform([lo, hi]) gồm cation', len(use), med_new, mx_new),
                                       ('chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony', len(use_sil), med_sil, mx_sil)):
            cmprows.append([ten, kb, n_keep, n_used, label] + ['%.2f' % x for x in med + mx])
        comparisons.append({'ten': ten, 'kb': kb, 'use': use,
                            'med_old': med_old, 'mx_old': mx_old,
                            'med_new': med_new, 'mx_new': mx_new,
                            'med_sil': med_sil, 'mx_sil': mx_sil})

out += ['', '## So sánh trực tiếp: cũ (chọn nhiệt kế rời rạc) vs mới (Uniform[lo, hi] gồm cation) vs chỉ silica (Uniform[lo, hi] chỉ thạch anh/chalcedony)', '',
        'P10/P50/P90 lấy từ các %d lần chạy; mỗi phương pháp dùng hạt giống %d (khởi tạo lại theo kịch bản).' % (N, SEED), '',
        'Dịch chuyển trung vị P50 / cực đại P50, mới − cũ (°C):']
ten_short = {SC[0][0]: 'bỏ CO3', SC[1][0]: 'có CO3', SC[2][0]: 'tác giả'}
for ten, _ in SC:
    parts = []
    for c in (x for x in comparisons if x['ten'] == ten):
        kb_short = 'chỉ giữ "dùng"' if c['kb'].startswith('chỉ') else 'giữ cả hai'
        parts.append('%s: trung vị %s / cực đại %s' %
                     (kb_short, signed(c['med_new'][1] - c['med_old'][1]),
                      signed(c['mx_new'][1] - c['mx_old'][1])))
    out.append('- %s: %s.' % (ten_short[ten], '; '.join(parts)))

med_delta = [c['med_sil'][1] - c['med_new'][1] for c in comparisons]
max_delta = [c['mx_sil'][1] - c['mx_new'][1] for c in comparisons]
example = next(c for c in comparisons if c['ten'] == SC[2][0] and c['kb'].startswith('giữ'))
out += ['', 'Chỉ silica so với mới: trung vị P50 thay đổi từ %s đến %s °C; cực đại P50 thay đổi từ %s đến %s °C. Ví dụ, cực đại P90 của tác giả / giữ cả hai giảm từ %s xuống %s °C.' %
        (signed(min(med_delta)), signed(max(med_delta)), signed(min(max_delta)), signed(max(max_delta)),
         f1(example['mx_new'][2]), f1(example['mx_sil'][2])), '']

max_quartz = max(pool['quartz'] for pool in samples.values() if 'quartz' in pool)
primary_both = next(c for c in comparisons if c['ten'] == SC[0][0] and c['kb'].startswith('giữ'))
sample_shifts = []
for m in ('M14', 'M33', 'M36', 'M53'):
    lo_all = bounds(list(samples[m].values()))[0]
    lo_silica = bounds(list(silica[m].values()))[0]
    low_name = min(samples[m], key=samples[m].get).replace('Na-K', 'Na–K').replace('K-Mg', 'K–Mg')
    sample_shifts.append('%s lo %s (%s) → %s' % (m, f2(lo_all), low_name, f2(lo_silica)))
m12_lo, m12_hi = bounds(list(M12.values()))
out += ['Nguyên nhân dịch chuyển (giá trị mẫu từ ../../R3/tinh2/ket-qua/nhiet-do.csv): phương pháp cũ rút một giá trị rời rạc trong tập hợp hợp lệ của mỗi mẫu; phương pháp mới vẽ đều trên [lo, hi], nên trung vị dịch ít (E[T] = (lo+hi)/2 gần trung tâm tập cũ) còn cực đại dịch nhiều hơn vì các giá trị cực điểm rời rạc được thay bằng một khoảng liên tục.',
        'M13: %s → [lo, hi] = [%s; %s]. Na–K %s °C cao hơn quartz lớn nhất trong bảng (%s °C). Trong phương pháp cũ M13 chỉ lấy được một trong bốn giá trị; phương pháp mới cho phép mọi giá trị giữa hai cận. Ví dụ ở bỏ CO3 / giữ cả hai, cực đại P90 chuyển từ %s xuống %s °C.' %
        (m13_desc, f2(m13_lo), f2(m13_hi), f2(M13['Na-K']), f2(max_quartz),
         f1(primary_both['mx_old'][2]), f1(primary_both['mx_new'][2])),
        'Chỉ silica loại M12 vì mẫu này chỉ có Na–K/K–Mg, khoảng [%s; %s]. Phép nhạy cũng nâng cận dưới của các mẫu cân bằng một phần khi loại giá trị cation thấp: %s; cận trên của M13 giảm còn %s (quartz). Các mẫu chưa trưởng thành chỉ có chalcedony/quartz nên không đổi giữa chạy mới và chạy chỉ silica.' %
        (f2(m12_lo), f2(m12_hi), ', '.join(sample_shifts), f2(m13_silica_hi)), '']

small_counts = [len(c['use']) for c in comparisons if c['ten'] != SC[0][0] and c['kb'].startswith('chỉ')]
discarded = ', '.join(m for m in cb if not samples[m])
out += ['Ghi chú: cách "chỉ giữ mẫu dùng" với cột CO3 và cột tác giả chỉ còn %d–%d mẫu có nhiệt kế, nên phân vị của chúng ít ý nghĩa. Các mẫu không còn nhiệt kế hợp lệ (%s) không vào mọi kịch bản; trong chạy chỉ silica M12 cũng bị loại vì không có giá trị thạch anh/chalcedony.' %
        (min(small_counts), max(small_counts), discarded)]

def write_md():
    with open('mc-kich-ban.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')

def write_csv():
    with open('mc-kich-ban.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(csvrows)

def write_cmp_csv():
    with open('mc-kich-ban-so-sanh.csv', 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(cmprows)

write_md(); write_csv(); write_cmp_csv()
print('\n'.join(out))
