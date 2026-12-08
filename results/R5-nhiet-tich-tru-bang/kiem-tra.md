# Kiểm R5 bản 2 (nhiệt lượng tích trữ ở Bang, hai bộ đầu vào)

Kiểm bởi agent độc lập, chưa phải người kiểm. Chưa có người kiểm.

Quy trình: tôi đọc nguồn và tự tính (mục 1–3) trước khi mở thư mục R5. Tôi không mở thư mục R5 trước đó. Tôi không đọc `kiem-tra-ban1.md`. Ghi chép gốc: `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r5b-kiem/ban-kiem.md`; mã riêng: `.../r5b-kiem/kiem.py`.

## Kết luận

**Không đạt**, nhưng lỗi chỉ ở câu chữ và vài số trang. Phép tính và đầu vào đúng.

- Đầu vào khớp nguồn. Cận khớp 4 chữ số có nghĩa. Phân vị Monte Carlo khớp trong sai số lấy mẫu. Chạy lại `tinh.py` cho kết quả giống từng byte.
- Ba khẳng định quá mức cần sửa: (i) "mọi đánh giá thể tích", (ii) "hai bậc độ lớn, chủ yếu do diện tích", (vi) "cận trên tích trữ nhiệt".
- Một so sánh với Hung 2008 lệch hướng xác suất (mục 5).
- Hai lỗi số trang nhỏ.

## 1. Đầu vào: nguồn tôi tìm được so với của người làm

Trang PDF; trang tạp chí trong ngoặc.

| Đầu vào | Giá trị tôi đọc | Trang PDF tôi tìm | Người làm ghi | Kết quả |
| --- | --- | --- | --- | --- |
| Hung: T_R | 138,1 – 214,0 °C ("Minimum: 138,1; Maximum: 214,0") | 5 (tr. 99) | trang PDF 5 | khớp |
| Hung: A | 0,76 / 1,14 / 2,28 km² | 5 | trang PDF 5 | khớp |
| Hung: h | 600 – 800 m | 5 | trang PDF 5 | khớp |
| Hung: độ rỗng | 3 – 7% | 5 | trang PDF 5 | khớp |
| Hung: Rg | 10 – 25% (câu "0,25" nói về USGS 1979) | 5 | 0,10 – 0,25 | khớp |
| Hung: C_r, ρ_r | 0,972 kJ/kg·°C; 2500 kg/m³ | 5 | 0,972; 2500 | khớp |
| Hung: nhiệt độ loại | "average annual ambient temperature (25 °C)" | 5 | 25 °C, "ở Bang" | khớp số. Bài không nói "ở Bang" (xem 5v) |
| Hung: hệ số sử dụng, hệ số nhà máy, đời | 0,4; 0,9; 25 năm | 5 | nêu đúng ở ket-qua.md dòng 81 | khớp |
| Hung: công suất | 4,129 MW (90% probable); 13,678 MW (50% probable) | 5 (cả trang 1, tóm tắt) | trang PDF 1, 5 | khớp |
| Cuong & Anh: công thức | E = (Q·Rf·nc)/(F·L); nc 10%; F 90–95%, binary 95%; L = năm × 31,5·10⁶ s | 3 (tr. 57) | trang PDF 3 | khớp |
| Cuong & Anh: mục 5.2 | A 20–30 km²; h 800–1000 m; T 140–150 °C; Tf = 120 °C; 30 năm; 22 và 63 MWe | 4 (tr. 58) | trang PDF 3–4 | khớp |
| Tran & Nguyen 2020 | Bảng 3: Bang, 100,0 / 214 / 23,7 MWe; phương pháp Muffler & Cataldi 1978 | 6 | "trang PDF 6–7" | số khớp. Hàng Bang chỉ ở trang 6 |
| Tran Anh Vu 2017: nhiệt độ | 167–200 °C ở độ sâu >2 km | 1 (tr. 289) | tr. 289 | khớp |
| Tran Anh Vu 2017: sâu | clay cap 2–3 km; đáy tầng chứa 6–7 km | 7 (tr. 295) | tr. 295 | khớp |
| Tran Anh Vu 2017: công suất | 3–4 MWe (lưu lượng 40 l/s, thống kê thế giới) | 10 (tr. 298) | tr. 298 | khớp |
| Circular 790, phương trình 1 | ρc = 2,7 J/cm³·°C (đá 2,5; độ rỗng 15%); t_ref = 15 °C | 26 (tr. 20) | tr. 20, PDF 26 | khớp |
| Doan 2015: dài 1,5 km, rộng 0,5 km | có | 6–7; trang 54 là PDF 7 | tr. 54 | khớp |
| Tran Anh Vu 2016: rộng 1,3 km | có ("narrow lower velocity structure ... 1,3 km wide") | 14, in số **406** | tr. **405** | **sai một trang** |

Không kiểm được: Garg & Combs 2010, OFR 2008-1296 (Rg 0,05 và 0,20), vì không nằm trong danh mục nguồn giao cho tôi. Cận Rg 0,05 là quyết định của nhóm, đã ghi như vậy.

Kiểm phép tính diện tích in trong Hung:

- Cận nhỏ nhất: (70·50·600)/3 + (30·10·600)/3 = 760.000 → 0,76 km². Đúng.
- Trung bình: chia 2 → 1.140.000 → 1,14 km². Đúng.
- Cận lớn nhất in là "(70×50×60) + (0×10×600)" = 210.000, không phải 2,28. Nếu "60" là 600 và "0" là 30: 2.100.000 + 180.000 = 2.280.000 → 2,28 km². Khớp.
- Kết quả của ba dòng là 760.000, 1.140.000, 2.280.000 m². Đơn vị in "km²" cho vế trái (đúng ra m³ hoặc m²) là sai. Khớp khi hiểu m² và hiểu cận lớn nhất có lỗi gõ. Nhận xét của người làm đúng.

## 2. Bảng so cận (4 chữ số có nghĩa)

Mã riêng của tôi (ρc, A, h, T, T0, Rg, nc = 0,10, F = 0,95, 30 năm × 365,25 ngày) so với ket-qua.md.

| Bộ | T0 | Đại lượng | Tôi (min / max) | Người làm (min / max) | Khớp |
| --- | --- | --- | --- | --- | --- |
| 1 | 15 | q_R (J) | 9,234e17 / 4,870e18 | 9,234e17 / 4,870e18 | có |
| 1 | 15 | MWth | 48,77 / 1028,8 | 48,8 / 1028,8 | có |
| 1 | 15 | MWe | 5,134 / 108,30 | 5,1 / 108,3 | có |
| 1 | 25 | q_R | 8,627e17 / 4,607e18 | 8,626e17 / 4,607e18 | có (xem ghi chú) |
| 1 | 25 | MWth | 45,56 / 973,2 | 45,6 / 973,2 | có |
| 1 | 25 | MWe | 4,796 / 102,44 | 4,8 / 102,4 | có |
| 2 | 15 | q_R | 1,269e17 / 8,556e17 | 1,269e17 / 8,556e17 | có |
| 2 | 15 | MWth | 13,40 / 225,9 | 13,4 / 225,9 | có |
| 2 | 15 | MWe | 1,411 / 23,78 | 1,4 / 23,8 | có |
| 2 | 25 | q_R | 1,1655e17 / 8,126e17 | 1,166e17 / 8,126e17 | có (làm tròn) |
| 2 | 25 | MWth | 12,31 / 214,6 | 12,3 / 214,6 | có |
| 2 | 25 | MWe | 1,296 / 22,59 | 1,3 / 22,6 | có |

Ghi chú: bộ 1, T0 = 25 min, tôi có 8,6265e17, người làm in 8,626e17; khác ở chữ số làm tròn thứ tư, không đáng kể.

Ghép cận đúng: bộ 1 nhỏ nhất = A 0,75, h = 6 − 3 = 3 km, T 167, Rg 0,05; lớn nhất = A 1,95, h = 7 − 2 = 5 km, T 200, Rg 0,20. Bộ 2 nhỏ nhất dùng độ rỗng lớn nhất (0,07), lớn nhất dùng độ rỗng nhỏ nhất (0,03). Đúng.

## 3. Bảng so phân vị Monte Carlo

Tôi: 200000 lần, `numpy` hạt giống 777123, phân bố đều độc lập. Bộ 1: bề rộng U(0,5; 1,3), đỉnh U(2; 3), đáy U(6; 7), T U(167; 200), Rg U(0,05; 0,20). Bộ 2: A, h, φ, T, Rg đều. Người làm: 100000 lần, hạt giống 20261114.

| Bộ | T0 | MWe: tôi P10 / P50 / P90 | MWe: người làm P10 / P50 / P90 | Chênh lớn nhất |
| --- | --- | --- | --- | --- |
| 1 | 15 | 15,81 / 31,59 / 56,78 | 15,8 / 31,6 / 56,6 | 0,3% (P90) |
| 1 | 25 | 14,84 / 29,64 / 53,32 | 14,8 / 29,7 / 53,2 | 0,3% |
| 2 | 15 | 3,91 / 7,14 / 12,30 | 3,9 / 7,1 / 12,3 | 0,1% |
| 2 | 25 | 3,67 / 6,70 / 11,56 | 3,7 / 6,7 / 11,5 | 0,2% |

Nhiệt thu hồi trong 30 năm (J) cũng khớp (ví dụ bộ 2, T0 = 15: tôi 3,52e16 / 6,42e16 / 1,106e17; người làm 3,54e16 / 6,41e16 / 1,105e17). Phù hợp trong sai số lấy mẫu. Tôi thử thêm h ~ U(3; 5) trực tiếp thay cho đáy − đỉnh độc lập: phân vị đổi dưới 1,5%.

Kiểm chéo công thức: với số của Cuong & Anh (ρ = 2600, φ = 12%, Cr = 0,9, Tf = 120, chỉ tính nhiệt của đá, Rf = 2,5φ, nc = 0,10, F = 0,95, 30 năm), mã riêng của tôi cho 22,0 và 61,9 MWe so với 22 và 63 đã công bố. Công thức E = Q·Rf·nc/(F·L) và cách đổi đơn vị vì vậy đúng.

## 4. Chạy lại tinh.py

Sao `input/` và `tinh.py` vào `.../r5b-kiem/copy/`, chạy `python3 -I tinh.py`.

- `ket-qua.md`: giống từng byte (md5 `eab67ed83b0359bee20e38c9a0ed41dd` cả hai).
- `ket-qua-monte-carlo.csv`: giống từng byte (`cmp` không báo khác).

Đọc mã:

- Đổi đơn vị đúng: ρc 2,7 J/cm³·°C = 2,7·10⁶ J/m³·°C; km² → m² (×10⁶); km → m (×10³); C_r kJ → J (×10³): ρ_r·C_r = 2,43·10⁶ J/m³·°C; năm = 365,25 × 86400 s; MW = W/10⁶.
- Ghép cận h1 = (đáy_min − đỉnh_max, đáy_max − đỉnh_min) = 3 và 5 km. Đúng.
- Công thức điện chỉ thị đúng: `cs_nhiet × nc / F`.
- Dòng 32: `u(rnd, P['A_dai'])` gọi `uniform(1.5, 1.5)` và tiêu một số ngẫu nhiên, nên dòng số ngẫu nhiên khác thiết kế "chiều dài cố định", nhưng không đổi kết quả thống kê. Lời văn "chiều dài ... không đổi" đúng.
- Dòng 82: tệp CSV mở không đóng. Không ảnh hưởng.
- Dòng 7 (docstring): "vài phần trăm đến vài chục phần trăm" lệch với ket-qua.md dòng 80 "số hạng này nhỏ" (xem 5iv).
- Hằng số năm 365,25 ngày khác L = 31,5·10⁶ s của Cuong khoảng 0,2%. Không ghi rõ. Không quan trọng.

## 5. Kiểm câu chữ

**(i) "Mọi đánh giá thể tích đã công bố ... dùng chiều dày nhỏ hơn bộ 1 từ 3 đến 8 lần"** (ket-qua.md dòng 74; README dòng 7). Quá mức.

- Chỉ hai bài nêu chiều dày: Hung 600–800 m, Cuong & Anh 800–1000 m.
- Bài tổng quan 2020 (23,7 MWe) và Tran Anh Vu 2017 (3–4 MWe) không nêu chiều dày. Tran Anh Vu 2017 còn không phải đánh giá thể tích.
- README dòng 7 viết "Các đánh giá này dùng chiều dày 0,6–1,0 km" ngay sau khi kể cả bài 2020.
- Tỉ số tôi tính: 3000/1000 = 3,0 đến 5000/600 = 8,33. "Từ 3 đến 8" làm tròn xuống ở đầu trên. Nên viết "hai đánh giá có nêu chiều dày (Hung, Cuong & Anh) ... từ 3 đến hơn 8 lần".

**(ii) "Bốn đánh giá chênh nhau hai bậc độ lớn (3 đến 63 MWe), chủ yếu do diện tích"** (ket-qua.md dòng 63 và 72; README dòng 25). Quá mức.

- 63/3 = 21, tức khoảng 1,3 bậc, không phải hai bậc.
- "Chủ yếu do diện tích" chỉ đúng khi so Hung với Cuong & Anh (20–30 so với 0,76–2,28 km², gấp 9 đến 39 lần). Hai số còn lại (3–4 và 23,7 MWe) không nêu diện tích và không dùng cùng phương pháp.
- Nhiệt độ cơ sở cũng khác nhiều: Cuong dùng Tf = 120 °C (ΔT 20–30 °C), Hung dùng 25 °C (ΔT 113–189 °C). Với Tf = 25 °C, số của Cuong sẽ lớn gấp 4 đến 6 lần. Hai yếu tố triệt tiêu một phần.

**(iii) nc = 10% là hằng số, không phải exergy, không tái lập Hung.** Ghi rõ và đủ: ket-qua.md dòng 7 và 81–82; thong-so.csv dòng nc; README dòng 10 và 24. Đạt. Bài Hung dùng hệ số sử dụng 0,4, F = 0,9 và 25 năm, khác nhóm; người làm đã nêu.

**(iv) "Bộ 2 bỏ nhiệt trong nước, độ rỗng 3–7% nên số hạng nhỏ"** (ket-qua.md dòng 80). Chấp nhận được, hơi lỏng. Với ρw = 1000, cw = 4,18 và cùng ΔT, tôi ước số hạng nước bằng khoảng 5% đến 13% số hạng đá (độ rỗng 3% đến 7%). Nhỏ so với độ bất định đầu vào, nhưng không "nhỏ" tuyệt đối. Bỏ nó làm kết quả thấp đi, điều mà văn bản chưa nói rõ hướng. Docstring dòng 7 ("vài phần trăm đến vài chục phần trăm") và ket-qua.md dòng 80 ("nhỏ") nên thống nhất.

**(v) T0 = 25 °C có nguồn.** Có: Hung, trang PDF 5, "rejection temperature ... average annual ambient temperature (25 °C)". Hai điểm cần nói rõ:

- Bài không nói nhiệt độ này là "ở Bang". Câu "nhiệt độ môi trường trung bình năm ở Bang" (ket-qua.md dòng 31, 83; thong-so.csv) thêm ý của người làm.
- Hung dùng nó làm nhiệt độ loại của chu trình, còn Cuong dùng Tf = 120 °C làm nhiệt độ cơ sở. Chọn T0 = 15 hoặc 25 (Circular 790 dùng 15) đổi kết quả 5–8%; chọn 120 đổi gấp 4–6. Người làm chỉ nêu 15 và 25.

**(vi) "Cận trên tích trữ nhiệt"** (ket-qua.md dòng 5; README dòng 26). Quá mức.

- Kết quả đã nhân Rg và quy ra công suất, không còn là nhiệt tích trữ.
- Giá trị lớn nhất của bộ 2 (22,6 MWe) thấp hơn 63 MWe của Cuong & Anh, nên không phải cận trên của mọi số đã công bố.
- Bộ 1 chưa chắc là cận trên vì chiều dày 3–5 km là do hiệu của hai ranh giới độ sâu trong một bài, không phải số đo tầng chứa.
- Nên viết "ước lượng theo các đầu vào đã chọn; bộ 1 lỏng, có thể cao".

**Không có câu ngụ ý nhóm lấy mẫu hay đo.** Văn bản dùng "bài nêu", "nhóm chọn", "quyết định của nhóm", "số của tác giả các bài". Đạt.

**So sánh với số đã công bố đều ghi là so bậc độ lớn, không phải tái lập:** có (ket-qua.md dòng 74, 81). Đạt. Còn hai chỗ chưa chặt:

- Dòng 74 nói bộ 1 "gần với 22–63 MWe của Cuong & Anh". Sự trùng này là ngẫu nhiên. Cuong lấy V = 16–30 km³ với ΔT 20–30 °C; bộ 1 lấy V khoảng 2–10 km³ với ΔT 140–185 °C. Hai khác biệt triệt tiêu. Nên nói rõ.
- Hung ghi 4,129 MW ở "90% probable" và 13,678 MW ở "50% probable", tức xác suất vượt. 4,129 tương ứng P10 của ta, 13,678 tương ứng P50 của ta, không phải P90. Đặt P10–P90 của bộ 2 (3,7–11,6) cạnh "3–14" so hai đại lượng khác loại. Trung vị của ta (6,7 MWe) thấp hơn trung vị của Hung (13,7 MWe) khoảng 2 lần. Vẫn cùng bậc, nhưng "khớp 3–14 MWe" nói quá.

## 6. Nhận xét độc lập

Đầu vào đáng ngờ nhất: chiều dày bộ 1 (3–5 km).

- Nó là khoảng giữa đáy lớp phản ứng điện trở suất (6–7 km) và đỉnh lớp chắn (2–3 km). Đó là cấu trúc điện trở suất, không phải tầng chứa đo được.
- Gán một nhiệt độ T_R = 167–200 °C đều cho cả cột 3–5 km, trong khi bài gốc ghi nhiệt độ ở độ sâu >2 km, là điều khó đúng. Gradient nông 4,1 °C/100 m cho thấy nhiệt độ còn đổi theo độ sâu.
- Diện tích bộ 1 ghép chiều dài 1,5 km từ cấu trúc điện trở suất (Doan 2015) với bề rộng 0,5 km (cùng bài) hoặc 1,3 km (cấu trúc vận tốc, bài khác). Người làm đã tự nêu giới hạn này.

Thứ hai: bộ 2 dựa vào số do Hung suy từ so sánh địa chất, không có giếng sâu, nên "có nguồn" chỉ nghĩa là có trích dẫn. Cận Rg 0,05 là quyết định riêng.

Công suất điện chỉ thị bộ 2 (P10–P90 3,7–12,3 MWe; trung vị 6,7–7,1 MWe) hợp lý về bậc độ lớn so với 3–4 và 4,1–13,7 MWe. Lưu ý:

- Khoảng min–max thô (1,3–23,8) rộng gấp nhiều lần P10–P90, nên chỉ nên báo khoảng phân vị cùng với giả định phân bố đều độc lập.
- Sự trùng một phần một thang với Hung chưa chứng minh gì, vì phương pháp khác (hệ số sử dụng 0,4, đời 25 năm, phân bố xác suất).
- Cuong & Anh 22–63 và 23,7 của bài 2020 cao hơn bộ 2 gấp 1,6 đến 9 lần. Không có cơ sở để chọn trong hai nhóm khi chưa có giếng.

## 7. Danh sách lỗi và khẳng định quá mức (tệp, dòng)

Phải sửa:

1. `ket-qua.md` dòng 74 và `README.md` dòng 7: "mọi đánh giá thể tích" và "các đánh giá này dùng 0,6–1,0 km" (chỉ Hung và Cuong & Anh nêu chiều dày; tỉ số 3 đến 8,3).
2. `ket-qua.md` dòng 63 và 72, `README.md` dòng 25: "hai bậc độ lớn" (thực tế khoảng 1,3 bậc) và "chủ yếu do diện tích" (chỉ đúng giữa Hung và Cuong; bỏ qua Tf = 120 °C).
3. `ket-qua.md` dòng 5, `README.md` dòng 26: "cận trên tích trữ nhiệt" (kết quả đã nhân Rg; bộ 2 max thấp hơn 63 MWe của Cuong).
4. `ket-qua.md` dòng 74: so bộ 2 P10–P90 với "3–14 MWe" của Hung mà không nói 4,129 và 13,678 là xác suất vượt 90% và 50% (tương ứng P10 và P50).

Nên sửa (nhỏ):

5. `input/thong-so.csv`, dòng `A_rong`: "tr. 405" nên là tr. 406 (Tran Anh Vu 2016, PDF 14).
6. `ket-qua.md` dòng 70: "trang PDF 6–7" nên là trang PDF 6 (hàng Bang).
7. `ket-qua.md` dòng 31, 83, `thong-so.csv` dòng `T0_kb_b`: bài Hung không nói 25 °C là nhiệt độ "ở Bang".
8. `tinh.py` dòng 7 và `ket-qua.md` dòng 80: thống nhất mô tả độ lớn số hạng nước bỏ (khoảng 5–13% số hạng đá theo ước của tôi) và nói rõ bỏ nó làm kết quả thấp đi.
9. `ket-qua.md` dòng 3 và `README.md` dòng 3: trạng thái "bản 2 chưa có agent kiểm" cần cập nhật sau lần kiểm này.
10. Nên nói rõ trong ket-qua.md rằng nhiệt độ cơ sở (15, 25 hay 120 như Cuong) đổi kết quả nhiều hơn người đọc tưởng.

Không có lỗi tính toán, đổi đơn vị hay ghép cận.

## 8. Bổ sung: điều kiện của chủ dự án (CLAUDE.md, ghi chú 14/11/2026)

Điều kiện nói "không tính công suất điện khi chưa có exergy và hệ số sử dụng có nguồn". R5 bản 2 vẫn tính "công suất điện chỉ thị" bằng nc = 10% (Cuong & Anh) và F = 95%. Hệ số nc có nguồn nhưng không phải exergy. Người làm đã ghi rõ điều này, nhưng chủ dự án cần quyết định có chấp nhận ngoại lệ không, hay chỉ giữ cột công suất nhiệt. Tôi không tự phán quyết điểm này.
