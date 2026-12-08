#!/usr/bin/env python3
"""R4 – Kiểm tra vật lý tại Bang (Tran Anh Vu et al. 2017).

Đọc input/thong-so.csv, tính:
  k = q / G           (hệ số dẫn nhiệt suy ra)
  z = (TR - Ts) / G   (độ sâu tuần hoàn, chỉ với Ts lấy từ chính bài)
Ghi ket-qua.csv và ket-qua.md cạnh tệp này.
Chỉ dùng thư viện chuẩn. Không tính Q_HIP, Pe, MW.
"""
import csv
import platform
from pathlib import Path

GOC = Path(__file__).resolve().parent
VAO = GOC / "input" / "thong-so.csv"

# Số tính tay trong kế hoạch (CLAUDE.md, mục R4) để so
KE_HOACH_K = 2.0          # W/(m·K)
KE_HOACH_Z = (3.5, 4.3)   # km


def doc_thong_so(duong_dan):
    with open(duong_dan, encoding="utf-8", newline="") as f:
        return {r["ten"]: r for r in csv.DictReader(f)}


def gia_tri(ts, ten):
    return float(ts[ten]["gia_tri"])


def nguon(ts, ten):
    r = ts[ten]
    vt = r['vi_tri'].split('. Đọc')[0] or r['vi_tri']
    return f"thong-so.csv:{ten} (tr. {r['trang']}, {vt})"


def main():
    ts = doc_thong_so(VAO)
    hang = []   # (ten, gia_tri, don_vi, cach_tinh, nguon)

    # ---- Đổi đơn vị ----
    q_mW = gia_tri(ts, "q")                     # mW/m2
    q_tt_mW = gia_tri(ts, "q_tom_tat")          # mW/m2
    G_100 = gia_tri(ts, "G")                    # °C/100 m
    q = q_mW / 1000.0                           # W/m2
    q_tt = q_tt_mW / 1000.0                     # W/m2
    G = G_100 / 100.0                           # °C/m = K/m (hiệu nhiệt độ)
    k_bai = gia_tri(ts, "k_bai")                # W/(m·K)

    # ---- 1. k = q/G ----
    k = q / G
    k_tt = q_tt / G
    lech_bai = (k - k_bai) / k_bai * 100
    q_tu_k_bai = k_bai * G * 1000               # mW/m2
    hang += [
        ("k_suy_ra", f"{k:.2f}", "W/(m·K)",
         f"q/G = {q:.4f} W/m2 / {G:.3f} K/m", nguon(ts, "q") + "; " + nguon(ts, "G")),
        ("k_suy_ra_q_tom_tat", f"{k_tt:.2f}", "W/(m·K)",
         f"q/G = {q_tt:.4f} W/m2 / {G:.3f} K/m", nguon(ts, "q_tom_tat") + "; " + nguon(ts, "G_tom_tat")),
        ("k_bai", f"{k_bai:.2f}", "W/(m·K)", "chép từ bài", nguon(ts, "k_bai")),
        ("lech_k_suy_ra_so_k_bai", f"{lech_bai:.1f}", "%",
         "(k_suy_ra - k_bai)/k_bai*100", "tính"),
        ("q_tu_k_bai_nhan_G", f"{q_tu_k_bai:.1f}", "mW/m2",
         "k_bai*G (kiểm ngược)", nguon(ts, "k_bai") + "; " + nguon(ts, "G")),
    ]

    # ---- Kiểm gradient từ số đọc Hình 8, tách theo từng log ----
    # Log 09/05/2015 (dấu cộng xám): 10–80 m, 80–240 m, 10–240 m
    # Log 24/11/2014 (thoi đen): 0–80 m, 80–200 m (chuỗi này chỉ tới 200 m)
    T80 = gia_tri(ts, "T_log2015_80m")
    T240 = gia_tri(ts, "T_log2015_240m")
    G_h8 = (T240 - T80) / (240 - 80) * 100      # °C/100 m
    T10 = gia_tri(ts, "T_log2015_10m")
    G_h8_ca = (T240 - T10) / (240 - 10) * 100
    hang += [
        ("G_doc_hinh8_80_240m", f"{G_h8:.2f}", "°C/100 m",
         "(T240-T80)/160 m, đường 09/05/2015", nguon(ts, "T_log2015_80m") + "; " + nguon(ts, "T_log2015_240m")),
        ("G_doc_hinh8_10_240m", f"{G_h8_ca:.2f}", "°C/100 m",
         "(T240-T10)/230 m, đường 09/05/2015", nguon(ts, "T_log2015_10m") + "; " + nguon(ts, "T_log2015_240m")),
    ]
    G15_tren = (T80 - T10) / (80 - 10) * 100
    T14_0 = gia_tri(ts, "T_log2014_0m")
    T14_80 = gia_tri(ts, "T_log2014_80m")
    T14_200 = gia_tri(ts, "T_log2014_200m")
    G14_tren = (T14_80 - T14_0) / 80 * 100
    G14_duoi = (T14_200 - T14_80) / (200 - 80) * 100
    hang += [
        ("G_doc_hinh8_log2015_10_80m", f"{G15_tren:.2f}", "°C/100 m",
         "(T80-T10)/70 m, đường 09/05/2015", nguon(ts, "T_log2015_10m") + "; " + nguon(ts, "T_log2015_80m")),
        ("G_doc_hinh8_log2014_0_80m", f"{G14_tren:.2f}", "°C/100 m",
         "(T80-T0)/80 m, đường 24/11/2014", nguon(ts, "T_log2014_0m") + "; " + nguon(ts, "T_log2014_80m")),
        ("G_doc_hinh8_log2014_80_200m", f"{G14_duoi:.2f}", "°C/100 m",
         "(T200-T80)/120 m, đường 24/11/2014", nguon(ts, "T_log2014_80m") + "; " + nguon(ts, "T_log2014_200m")),
    ]

    # ---- 2. z = (TR - Ts)/G, Ts lấy từ chính bài (Hình 8) ----
    TR = (gia_tri(ts, "TR_min"), gia_tri(ts, "TR_max"))
    phuong_an_Ts = [
        ("T_log2014_0m", "chính: đầu giếng, đường 24/11/2014"),
        ("T_log2015_10m", "độ nhạy: ~10 m, đường 09/05/2015"),
        ("T_nuoc_M1_LK1", "độ nhạy: nhiệt độ mẫu nước giếng LK1 (Bảng 2)"),
    ]
    z_tat_ca = []
    z_chinh = None
    for ten_Ts, mo_ta in phuong_an_Ts:
        Ts = gia_tri(ts, ten_Ts)
        zs = [(t - Ts) / G / 1000 for t in TR]   # km
        z_tat_ca += zs
        if z_chinh is None:
            z_chinh = (Ts, zs)
        for t, z in zip(TR, zs):
            hang.append((f"z_TR{int(t)}_Ts_{ten_Ts}", f"{z:.2f}", "km",
                         f"({t:.1f} - {Ts:.1f}) °C / {G:.3f} K/m; Ts {mo_ta}",
                         nguon(ts, "TR_min" if t == TR[0] else "TR_max") + "; " + nguon(ts, ten_Ts) + "; " + nguon(ts, "G")))
    z_min, z_max = min(z_tat_ca), max(z_tat_ca)

    # ---- 3. So với kế hoạch ----
    lech_k_kh = (k - KE_HOACH_K) / KE_HOACH_K * 100
    lech_z = (z_chinh[1][0] - KE_HOACH_Z[0], z_chinh[1][1] - KE_HOACH_Z[1])
    hang += [
        ("lech_k_so_ke_hoach", f"{lech_k_kh:.1f}", "%", f"(k - {KE_HOACH_K})/{KE_HOACH_K}*100", "CLAUDE.md mục R4"),
        ("lech_z_min_so_ke_hoach", f"{lech_z[0]:.2f}", "km", f"z(167, Ts chính) - {KE_HOACH_Z[0]}", "CLAUDE.md mục R4"),
        ("lech_z_max_so_ke_hoach", f"{lech_z[1]:.2f}", "km", f"z(200, Ts chính) - {KE_HOACH_Z[1]}", "CLAUDE.md mục R4"),
    ]

    # ---- 4. Nhất quán với độ sâu bài nêu ----
    d_tr = gia_tri(ts, "do_sau_tang_chua_min")      # km, "TR ... at the depth >2 km"
    d_mh200 = gia_tri(ts, "do_sau_mo_hinh_200C")     # km, mô hình nhiệt độ của bài (bài gọi "1D"; Hình 9 là mặt cắt 2D B–B′)
    d_gieng = gia_tri(ts, "do_sau_gieng_LK1") / 1000  # km
    # Ts mà số z của kế hoạch ngầm dùng (tính ngược, cùng G)
    Ts_ngam = (TR[0] - KE_HOACH_Z[0] * 1000 * G, TR[1] - KE_HOACH_Z[1] * 1000 * G)
    G_mo_hinh = (TR[1] - z_chinh[0]) / (d_mh200 * 1000) * 100   # °C/100 m
    hang += [
        ("Ts_ngam_trong_z_ke_hoach_min", f"{Ts_ngam[0]:.1f}", "°C", "TR_min - 3.5 km*G (tính ngược)", "CLAUDE.md mục R4; tính"),
        ("Ts_ngam_trong_z_ke_hoach_max", f"{Ts_ngam[1]:.1f}", "°C", "TR_max - 4.3 km*G (tính ngược)", "CLAUDE.md mục R4; tính"),
        ("G_trung_binh_ngam_mo_hinh_bai", f"{G_mo_hinh:.2f}", "°C/100 m", "(200 - Ts chính)/3 km", nguon(ts, "do_sau_mo_hinh_200C")),
    ]
    he_so_ngoai_suy = (z_chinh[1][0] / d_gieng, z_chinh[1][1] / d_gieng)

    with open(GOC / "ket-qua.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ten", "gia_tri", "don_vi", "cach_tinh", "nguon"])
        w.writerows(hang)

    v = lambda x, n=2: f"{x:.{n}f}".replace(".", ",")
    Ts0, (z167, z200) = z_chinh
    md = f"""# R4 – Kết quả tính (sinh tự động bởi tinh.py)

Python {platform.python_version()}. Đầu vào: `input/thong-so.csv`. Số đầy đủ: `ket-qua.csv`.

## 1. Hệ số dẫn nhiệt k = q/G

Đổi đơn vị: q = {v(q_mW,1)} mW/m² = {v(q,4)} W/m²; G = {v(G_100,1)} °C/100 m = {v(G,3)} K/m (hiệu 1 °C = 1 K).

| Đại lượng | Giá trị | Nguồn |
|---|---|---|
| k suy ra (q thân bài 83,6) | **{v(k)} W/(m·K)** | tr. 296 |
| k suy ra (q tóm tắt 83,4) | {v(k_tt)} W/(m·K) | tr. 289 |
| k bài nêu (đo mẫu lõi) | {v(k_bai)} W/(m·K) | tr. 296 |
| Lệch k suy ra so với k bài | {v(lech_bai,1)} % | tính |
| q kiểm ngược = k_bài × G | {v(q_tu_k_bai,1)} mW/m² | tính |

k suy ra thấp hơn k bài khoảng {v(abs(lech_bai),0)} %. Nếu nhân 2,1 × 4,1 thì được {v(q_tu_k_bai,1)} mW/m², không phải 83,6. Lệch nhỏ, có thể do làm tròn G (bài ghi "about 4.1") hoặc do k khác nhau theo đoạn sâu. Bài không nói rõ.

Gradient đọc từ Hình 8, tách theo từng log (số đọc bằng mắt, ±0,2 °C):

| Log | Đoạn | Gradient (°C/100 m) |
|---|---|---|
| 09/05/2015 (dấu cộng xám; bài nói G tính từ log lặp lại này) | 10–80 m | {v(G15_tren)} |
| 09/05/2015 | 80–240 m | {v(G_h8)} |
| 09/05/2015 | 10–240 m | {v(G_h8_ca)} |
| 24/11/2014 (thoi đen, đo ngay sau khoan) | 0–80 m | {v(G14_tren)} |
| 24/11/2014 | 80–200 m (chuỗi chỉ tới 200 m) | {v(G14_duoi)} |

Số 4,1 của bài khớp với đoạn 80–240 m của log 2015. Ở log 2015, đoạn 10–80 m dốc ít hơn (khoảng {v(G15_tren,1)} °C/100 m). Ở log 2014, đoạn 0–80 m gần như không có gradient.
Hình 8 còn một chuỗi thứ ba (thoi tím nối đường đỏ, tới 240 m) không có trong chú giải. Bài không nói đó là gì. R4 không dùng chuỗi này.

## 2. Độ sâu tuần hoàn z = (TR − Ts)/G

**Đây là phương án dùng Ts lấy từ bài Tran Anh Vu, KHÁC với kế hoạch** (kế hoạch lấy Ts từ Bách khoa thư; tệp đó không có trong `data/` nên không dùng).
Ts chính = {v(Ts0,1)} °C: nhiệt độ đầu giếng LK1 (0 m) đọc bằng mắt trên Hình 8, tr. 298, chuỗi thoi đen (log 24/11/2014). Bài không ghi số này bằng chữ. Log này đo ngay sau khi khoan xong (tr. 296), nên có thể còn nhiễu nhiệt do khoan.
Dùng một nhiệt độ nông ở đầu giếng làm Ts (nhiệt độ trung bình mặt đất) là **giả định**.

| TR (tr. 289) | z, Ts = {v(Ts0,1)} °C |
|---|---|
| {int(TR[0])} °C | **{v(z167)} km** |
| {int(TR[1])} °C | **{v(z200)} km** |

Độ nhạy theo Ts (cùng G): với các Ts khác lấy từ bài (26,7 °C ở ~10 m, Hình 8; 27,1 °C mẫu nước LK1, Bảng 2), z nằm trong {v(z_min)}–{v(z_max)} km. Ts đổi ±1 °C thì z đổi khoảng ±{v(1/G/1000,3)} km.

## 3. So với số tính tay trong kế hoạch

- k: kế hoạch ≈ {v(KE_HOACH_K,1)} W/(m·K); mã cho {v(k)}. **Khớp** (lệch {v(lech_k_kh,1)} %).
- z: kế hoạch ≈ {v(KE_HOACH_Z[0],1)}–{v(KE_HOACH_Z[1],1)} km; mã cho {v(z167)}–{v(z200)} km. **Gần khớp, lệch thấp hơn** {v(abs(lech_z[0]))} km ở đầu dưới và {v(abs(lech_z[1]))} km ở đầu trên. Tính ngược với cùng G, số z của kế hoạch ứng với Ts ≈ {v(Ts_ngam[0],1)}–{v(Ts_ngam[1],1)} °C. Ts lấy từ bài ({v(Ts0,1)} °C) cao hơn khoảng {v(Ts0-Ts_ngam[0],0)} °C, nên z thấp hơn khoảng 0,1 km. Nguồn Ts của kế hoạch không có trong `data/`, nên chưa kiểm được Ts nào đúng hơn.

## 4. Kiểm nhất quán

- Bài nêu TR 167–200 °C "at the depth >2 km" (tr. 289). z = {v(z167)}–{v(z200)} km **lớn hơn** 2 km. Không mâu thuẫn với "> 2 km".
- Mô hình nhiệt độ của bài cho khoảng 200 °C ở độ sâu khoảng {v(d_mh200,0)} km (tr. 296–297; bài in "2000°C", nhiều khả năng lỗi in). Về tên gọi: tr. 296 bài viết "1D temperature modeling techniques"; tr. 291 bài nói dùng phần mềm "TOUTH2" dọc mặt cắt MT. Hình 9 (tr. 298) là mặt cắt 2D dọc tuyến B–B′, không phải đồ thị 1D. "1D" là cách gọi của bài. Ngoại suy tuyến tính cho 200 °C ở {v(z200)} km, **sâu hơn** mô hình của bài khoảng {v(z200-d_mh200)} km. Muốn đạt 200 °C ở 3 km thì gradient trung bình phải khoảng {v(G_mo_hinh)} °C/100 m, lớn hơn 4,1 của giếng nông. Bài không giải thích điểm này.
- Lớp chắn sét 2–3 km, đáy tầng chứa tới 6–7 km (tr. 295). z rơi vào khoảng tầng chứa theo MT.
- z ngoại suy gradient của giếng nông {v(d_gieng*1000,0)} m (đồ thị chỉ tới 240 m) xuống {v(z167)}–{v(z200)} km, tức gấp {v(he_so_ngoai_suy[0],0)}–{v(he_so_ngoai_suy[1],0)} lần độ sâu giếng. Phép tính dựa trên giả định truyền nhiệt dẫn, G và k không đổi theo độ sâu, không có đối lưu nước nóng. Gần nguồn lộ 100 °C và đứt gãy, giả định này có thể sai.

## Không tính

Không tính Q_HIP, Pe, MW.
"""
    (GOC / "ket-qua.md").write_text(md, encoding="utf-8")
    print(f"k = {k:.2f} W/(m·K) (q 83.6); {k_tt:.2f} (q 83.4); k bài {k_bai:.2f}")
    print(f"z (Ts={Ts0}) = {z167:.2f} – {z200:.2f} km; độ nhạy Ts: {z_min:.2f} – {z_max:.2f} km")
    print("Đã ghi ket-qua.csv, ket-qua.md")


if __name__ == "__main__":
    main()
