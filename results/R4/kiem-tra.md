# R4 – Kiểm tra độc lập

**Kiểm bởi agent, chưa phải người kiểm.** Người trong nhóm (Quý hoặc Thành) vẫn phải tự kiểm từng con số.

Ngày kiểm: 14/11/2026. Agent kiểm không xem lý do của agent làm. Chỉ xem PDF, `input/`, `tinh.py`, `ket-qua.*`, `README.md`.

Nguồn: `data/tran-anh-vu-2017.pdf` (SHA-256 `4871dc9c…a88c`, khớp README). Trang PDF n = trang tạp chí 288 + n (đã kiểm: chân trang PDF 1 ghi 289, PDF 14 ghi 302).

Cách làm: đọc PDF bằng `pdftotext -layout` và đọc ảnh trang (150, 300, 800 dpi) **trước** khi mở tệp R4. Bản ghi riêng lúc đó: `scratchpad/r4-kiem/ban-kiem.md` (không thuộc kho, chỉ để đối chiếu).

## 1. So từng thông số (`input/thong-so.csv`)

| Tên | R4 | Agent kiểm đọc | Trang | Câu gốc | Kết quả |
|---|---|---|---|---|---|
| q | 83,6 mW/m² | 83,6 mW/m² | 296 | nguyên văn | Đúng |
| q_tom_tat | 83,4 mW/m² | 83,4 mW/m² | 289 | nguyên văn | Đúng |
| G | 4,1 °C/100 m | 4,1 °C/100 m | 296 | nguyên văn | Đúng |
| G_tom_tat | 4,1 °C/100 m | 4,1 °C/100m | 289 | nguyên văn | Đúng |
| k_bai | 2,1 W/(m·K) | "about 2.1 W/m.K" | 296 | nguyên văn | Đúng |
| do_sau_gieng_LK1 | 250 m | 250 m (tr. 289, 291; Bảng 2 tr. 301) | 289 | nguyên văn (có "...") | Đúng |
| TR_min / TR_max | 167 / 200 °C | 167–200 °C "at the depth >2 km" | 289 | nguyên văn | Đúng |
| TR_muc_2_2_5_min | 167 °C | ">167-200°C" | 298 | nguyên văn | Đúng |
| do_sau_tang_chua_min | 2 km | ">2 km" | 289 | nguyên văn | Đúng |
| TR_NaKCa_min/max | 167 / 221 °C | 167–221 °C | 293 | nguyên văn | Đúng |
| TR_silica_enthalpy | 210 °C | 210 °C (tr. 293; Bảng 1 tr. 294) | 293 | nguyên văn | Đúng |
| T_mo_hinh_3km_nhu_in | 2000 °C | "2000°C" | 296 | nguyên văn | Đúng (số in như bài) |
| do_sau_mo_hinh_200C | 3 km | "at depth about 3 km" | 297 | nguyên văn | Đúng |
| lop_chan_set_min/max | 2 / 3 km | 2–3 km | 295 | nguyên văn | Đúng |
| day_tang_chua_max | 7 km | 6–7 km | 295 | nguyên văn | Đúng |
| khoan_tham_do_de_xuat | 2,5 km | 2,5 km | 298 | nguyên văn | Đúng |
| T_nguon_lo_Bang | 100 °C | 100 °C, 40 l/s | 290 | nguyên văn | Đúng |
| T_nguon_lo_KB2 | 97,12 °C | 97,12 °C (Bảng 1) | 294 | **diễn lại, không nguyên văn** (tiêu đề cột bài là "Temp of water at site surface, T, °C") | Số đúng; câu gốc cần ghi là diễn lại |
| T_nuoc_M1_LK1 | 27,1 °C | 27,1 °C | 301 (cũng tr. 302) | nguyên văn, có "..." | Đúng |
| T_nuoc_mua_M6 | 25,0 °C | 25,0 °C | 301 | nguyên văn, có "..." | Đúng |

Ghi chú `trich-dan.md`: các câu trích khớp `pdftotext`. Tọa độ ở Bảng 2 được dựng lại (17°4'…) vì bản text mất ký hiệu; R4 đã ghi rõ. Chấp nhận.

## 2. Số đọc bằng mắt từ Hình 8 (tr. 298)

Agent kiểm đọc lại trên ảnh 300 dpi và 800 dpi. Thang: 26 °C và 38 °C ở hai đầu trục; 0 và −240 m.

| Tên | R4 | Agent kiểm | Sai lệch | Ghi chú |
|---|---|---|---|---|
| T_log2014_0m | 27,8 | 27,8 | 0,0 | Điểm thoi đen ở 0 m. Đúng |
| T_log2014_240m | 32,6 | 32,6 (nhưng xem lỗi) | 0,0 | **Gán sai đường.** Xem dưới |
| T_log2015_0m | 37,7 | 37,7 | 0,0 | Đúng |
| T_log2015_10m | 26,7 | 26,6 | 0,1 | Trong sai số ±0,2 |
| T_log2015_80m | 28,0 | 28,0 | 0,0 | Đúng |
| T_log2015_240m | 34,5 | 34,4–34,5 | ≤0,1 | Đúng |

**Lỗi gán đường (T_log2014_240m).** Hình 8 có **ba** chuỗi điểm, không phải hai: thoi đen (24/11/2014, có trong chú giải), dấu cộng đen (09/5/2015, có trong chú giải), và **thoi tím nối đường đỏ, không có trong chú giải**. Ở ảnh 800 dpi, thoi đen chỉ thấy tới khoảng 200 m (≈ 31,1 °C). Các điểm 210–240 m chỉ là thoi tím. Vậy 32,6 °C ở 240 m là của chuỗi tím không rõ nghĩa, không chắc là của log 2014. R4 không nói tới chuỗi thứ ba. Số này **không** dùng trong `tinh.py`, nên không làm đổi k hay z.

Gradient đọc từ hình (agent kiểm): log 2015, 80→240 m ≈ 4,0–4,1 °C/100 m (khớp 4,1 của bài); 10→240 m ≈ 3,4; 10→80 m ≈ 2,0. Log 2014 gần như thẳng đứng ở 10–90 m (≈ 28,2–28,5 °C).

## 3. Chạy lại mã và tính lại độc lập

- Chép `results/R4/` vào scratchpad, chạy `python3 -I tinh.py` (Python 3.13.18). `ket-qua.csv` và `ket-qua.md` sinh ra **giống từng byte** bản đã lưu (`cmp`). SHA-256 của `tinh.py`, `ket-qua.csv`, `ket-qua.md`, `thong-so.csv`, `trich-dan.md`, ảnh cắt Hình 8 đều khớp README. Lệnh `pdftoppm` ghi trong README tạo lại đúng ảnh cắt (cùng SHA-256).
- Đổi đơn vị: 83,6 mW/m² = 0,0836 W/m²; 4,1 °C/100 m = 0,041 K/m. Đúng.

| Đại lượng | R4 | Tính lại độc lập | Kết quả |
|---|---|---|---|
| k = q/G (83,6) | 2,04 | 2,0390 | Đúng |
| k (83,4) | 2,03 | 2,0341 | Đúng |
| Lệch so k bài | −2,9 % | −2,90 % | Đúng |
| 2,1 × 0,041 | 86,1 mW/m² | 86,1 | Đúng |
| z, TR 167, Ts 27,8 | 3,40 km | 3,395 | Đúng |
| z, TR 200, Ts 27,8 | 4,20 km | 4,200 | Đúng |
| z, Ts 26,7 | 3,42–4,23 | 3,422–4,227 | Đúng |
| z, Ts 27,1 | 3,41–4,22 | 3,412–4,217 | Đúng |
| G Hình 8, 80–240 m | 4,06 | 4,0625 | Đúng |
| G Hình 8, 10–240 m | 3,39 | 3,391 | Đúng |
| Ts ngầm trong z kế hoạch | 23,5–23,7 °C | 23,50–23,70 | Đúng |
| G cần để 200 °C ở 3 km | 5,74 | 5,74 | Đúng |
| Hệ số ngoại suy | 14–17 lần | 13,6–16,8 | Đúng (làm tròn) |
| ±1 °C Ts → z | ±0,02 km | 0,024 | Đúng |

## 4. Kiểm README.md và ket-qua.md

Mọi con số trong hai tệp khớp `ket-qua.csv` và PDF. Các "bất thường trong bài":

| Khẳng định | Kết quả |
|---|---|
| q tóm tắt 83,4 (tr. 289) khác thân bài 83,6 (tr. 296) | **Đúng** |
| 2,1 × 4,1 = 86,1 ≠ 83,6 | **Đúng** |
| "2000°C" ở tr. 296; Hình 9 có đường 200 °C; nhiều khả năng lỗi in | **Đúng** (chữ "2000°C" nằm cuối tr. 296; Hình 9 tr. 298 có nhãn 100, 200, 300 °C). Đã ghi "chưa xác minh". |
| G = 4,1 khớp đoạn 80–240 m của log 2015, không khớp cả giếng | **Đúng** |
| README: "Phần trên 80 m của Hình 8 gần như không có gradient" | **Chưa chính xác.** Đúng với log 2014; log 2015 ở 10–80 m có ≈ 2 °C/100 m. `ket-qua.md` viết "dốc ít hơn" là đúng. |
| "Mô hình 1D của bài cho khoảng 200 °C ở khoảng 3 km (Hình 9)" | **Đúng một phần.** Bài viết "1D temperature modeling" (tr. 296), nhưng Hình 9 là mặt cắt 2D B–B′ có đường đẳng nhiệt, và tr. 291 nói dùng phần mềm "TOUTH2" dọc tuyến MT. Nên ghi: "bài gọi là mô hình 1D; Hình 9 là mặt cắt 2D". |
| z lớn hơn 2 km; nằm giữa lớp chắn 2–3 km và đáy 6–7 km | Đúng |
| Hình 8 dừng ở 240 m, giếng 250 m | Đúng |
| Điểm 0 m log 2015 ≈ 37,7 °C lệch hẳn, không dùng | Đúng |

## 5. Kiểm câu chữ

- Giả định truyền nhiệt dẫn: **có nêu rõ** (README giả định 1; `ket-qua.md` mục 4).
- Ngoại suy gradient giếng nông: **có nêu rõ** (giếng 250 m, ngoại suy 14–17 lần).
- Ts: **có nêu rõ** là giả định, và nói rõ khác kế hoạch (Bách khoa thư không có trong `data/`, không lấy số nào từ đó). Thiếu một ý: log 24/11/2014 đo "just after the end of drilling" (tr. 296), nên nhiệt độ đầu giếng của log này có thể bị nhiễu do khoan. Nên ghi thêm. Ảnh hưởng tới z nhỏ (±0,024 km/°C).
- Ngụ ý nhóm đo hoặc lấy mẫu: **không có.** README ghi rõ "Nhóm đề tài không đo và không lấy mẫu"; việc đo k được gán cho tác giả bài.
- Số tiềm năng MW, Q_HIP, Pe: **không có.** Chỉ có câu "Không tính Q_HIP, Pe, MW". Không trích 3–4 MWe của bài.
- Trạng thái đọc nguồn: có ghi ("toàn văn"). Trạng thái "chưa có agent kiểm, chưa có người kiểm": có ghi.

## 6. Khẳng định sai hoặc thiếu căn cứ

1. `thong-so.csv` và `trich-dan.md` mục 5 và README ("Số đọc từ Hình 8 … 32,6"): **T_log2014_240m = 32,6 °C gán cho đường 24/11/2014 là không có căn cứ.** Điểm 240 m là thoi tím của chuỗi thứ ba không có chú giải (tr. 298). Thoi đen 2014 chỉ thấy tới ≈ 200 m (≈ 31,1 °C). Không ảnh hưởng k, z.
2. README và `ket-qua.md` mục 4: gọi Hình 9 (tr. 298) là "mô hình 1D". Hình 9 là mặt cắt 2D. Cần nói đây là cách gọi của bài (tr. 296).
3. README mục "Chưa xác minh": "Phần trên 80 m … gần như không có gradient" chỉ đúng với log 2014.
4. `thong-so.csv` dòng T_nguon_lo_KB2: cột `cau_goc` không phải nguyên văn.
5. Thiếu sót (không phải sai): R4 không nhắc chuỗi điểm thứ ba trên Hình 8; không nhắc Ts từ log 2014 đo ngay sau khi khoan.

## 7. Kết luận

**ĐẠT** về phần tính: mọi thông số dùng trong `tinh.py` khớp PDF (giá trị, đơn vị, trang, câu gốc); mã chạy lại cho kết quả giống từng byte; tính tay độc lập khớp k = 2,04 W/(m·K) và z = 3,40–4,20 km; đổi đơn vị đúng; giả định được nêu; không có số tiềm năng; không có câu ngụ ý nhóm đo đạc.

Điều kiện: sửa 4 mục ở phần 6 (chủ yếu mục 1 và 2) trước khi người trong nhóm kiểm. Các lỗi này nằm ở mô tả, không làm đổi k hay z.

Kiểm bởi agent, chưa phải người kiểm.

---

## Kiểm lần 2

**Kiểm bởi agent, chưa phải người kiểm.** Kiểm bằng dữ liệu. Không dựa vào phần "Lịch sử sửa" của README.

### Cách làm
- Đọc lại `thong-so.csv`, `trich-dan.md`, `tinh.py`, `ket-qua.csv`, `ket-qua.md`, `README.md`.
- `diff` giữa `tinh.py` cũ và mới. Thay đổi: thêm 3 dòng gradient theo từng log, sửa hàm `nguon()` (rơi về `vi_tri` đầy đủ khi chuỗi rỗng), sửa câu chữ. Công thức k và z không đổi.
- Chép R4 vào scratchpad, chạy `python3 -I tinh.py` (Python 3.13.18). `ket-qua.csv` và `ket-qua.md` sinh ra **giống từng byte** bản đã lưu. SHA-256 mới của `tinh.py`, `ket-qua.*`, `thong-so.csv`, `trich-dan.md` khớp README.
- Đối chiếu mọi câu trích trong `trich-dan.md` với `pdftotext` (bản thường và bản `-layout`), sau khi bỏ khoảng trắng và gạch nối cuối dòng: tất cả khớp. Các dòng bảng KB2 (tr. 294), M1 và M6 (tr. 301) khớp `pdftotext -layout`; ở M1, M6 ký hiệu độ trong tọa độ là ký tự riêng (U+F0B0) bị mất, R4 đã ghi rõ.

### Số đọc từ Hình 8, theo từng chuỗi (agent kiểm đọc ở 800 dpi)

| Tên | Chuỗi | R4 | Agent kiểm | Sai lệch | Kết quả |
|---|---|---|---|---|---|
| T_log2014_0m | thoi đen | 27,8 | 27,8 | 0,0 | Đúng |
| T_log2014_80m (mới) | thoi đen | 28,3 | 28,3 | 0,0 | Đúng |
| T_log2014_200m (mới) | thoi đen, điểm sâu nhất | 31,1 | 31,1–31,2 | ≤0,1 | Đúng |
| T_chuoi_tim_240m (mới) | thoi tím, không chú giải | 32,6 | 32,6 | 0,0 | Đúng, gán đúng chuỗi |
| T_log2015_0m / 10m / 80m / 240m | dấu cộng | 37,7 / 26,7 / 28,0 / 34,5 | 37,7 / 26,6 / 28,0 / 34,4–34,5 | ≤0,1 | Đúng |

Mô tả ba chuỗi trong `trich-dan.md` đúng với ảnh: thoi đen 0–200 m; dấu cộng 0–240 m; thoi tím 0–240 m, gần trùng thoi đen ở khoảng 100–200 m.

### Bảng gradient theo từng log (tự tính lại từ số đọc)

| Log, đoạn | R4 | Tính lại từ số R4 | Tính từ số agent kiểm đọc | Kết quả |
|---|---|---|---|---|
| 2015, 10–80 m | 1,86 | 1,857 | 2,0 | Đúng (lệch do ±0,1 °C ở 10 m) |
| 2015, 80–240 m | 4,06 | 4,0625 | 4,0 | Đúng |
| 2015, 10–240 m | 3,39 | 3,391 | 3,4 | Đúng |
| 2014, 0–80 m | 0,62 | 0,625 | 0,6 | Đúng |
| 2014, 80–200 m | 2,33 | 2,333 | 2,3–2,4 | Đúng |

k = 2,04 W/(m·K), z = 3,40–4,20 km không đổi; tính lại khớp như lần 1.

### Bốn lỗi lần 1

| Lỗi | Trạng thái |
|---|---|
| 1. T_log2014_240m gán sai đường | **Đã sửa.** Dòng sai bị bỏ; thêm T_log2014_200m, T_log2014_80m, T_chuoi_tim_240m (không dùng). Không còn chuỗi "T_log2014_240m" trong các tệp, trừ phần lịch sử sửa. |
| 2. Gọi Hình 9 là "mô hình 1D" | **Đã sửa.** README, `ket-qua.md`, `trich-dan.md`, `thong-so.csv` ghi "1D" là chữ của bài (tr. 296), Hình 9 là mặt cắt 2D B–B′. Hai câu trích mới (TOUTH2 tr. 291; "1D temperature modeling" tr. 296) khớp PDF. |
| 3. "Phần trên 80 m gần như không có gradient" | **Đã sửa.** Tách theo log: 2014 ≈ 0,6; 2015 ≈ 1,9 °C/100 m. |
| 4. cau_goc KB2 không nguyên văn | **Đã sửa.** Ghi dòng nguyên văn pdftotext, đúng cho KB2, M1, M6. |
| Thiếu: nhiễu nhiệt do khoan cho Ts | **Đã thêm** (README giả định 5; `ket-qua.md` mục 2). Câu trích "just after the end of drilling (24 November 2014)" đúng tr. 296. Độ nhạy 0,024 km/°C đúng (1/G). |

### Lỗi mới

Không thấy lỗi về số, trang hay nội dung. Một điểm nhỏ, không chặn: trong `trich-dan.md` câu "The B-B' profile …" dùng dấu nháy thẳng; bản PDF là "B-B’" (nháy cong). Không đổi nghĩa.

Không có số MW, Q_HIP, Pe. Không có câu ngụ ý nhóm đo hay lấy mẫu.

### Kết luận lần 2

**ĐẠT.** Bốn lỗi lần 1 đã được sửa và kiểm bằng dữ liệu. Ghi chú nhiễu do khoan đã có. Mã chạy lại khớp từng byte. Số đọc mới từ Hình 8 khớp số agent kiểm đọc trong ±0,1 °C. Gradient tính lại khớp.

Việc còn lại không thuộc agent: Quý hoặc Thành tự kiểm từng con số (nhất là các số đọc từ Hình 8) trước khi đưa vào đề cương.

Kiểm bởi agent, chưa phải người kiểm.
