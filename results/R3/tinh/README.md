# R3 bước 2–5: tính lại từ Bảng 2 và so với Bảng 3, Bảng 5

Trạng thái: agent đã làm; một agent khác đã kiểm và kết luận đạt (xem `kiem-tra.md`); chưa có người kiểm (Quý phải kiểm). Dòng trạng thái trong `ket-qua/tom-tat.md` do mã sinh nên giữ nguyên, đã cũ.

Kết quả chính nằm trong `ket-qua/tom-tat.md`. Tệp đó do script sinh ra.

## Tóm tắt nhanh

- Bước 2 (cân bằng điện tích) làm được. Theo CB tự tính có 11 mẫu "dùng", 11 mẫu "giữ, gắn cờ", 2 mẫu "loại" (M01, M17). Theo cột của tác giả: 5 / 15 / 4. Hai cách xếp lệch nhau ở 13 mẫu. Không tái lập được số của tác giả.
- Bước 3 làm được một phần. Đã tính tọa độ tam giác theo eq. (5)–(8). Chưa phân loại được, vì báo cáo không in định nghĩa ranh giới.
- Bước 4 chưa làm được. Báo cáo không in phương trình nhiệt kế nào.
- Bước 5: không có ô nhiệt kế nào so được. Chỉ kiểm được cột "trung bình" của Bảng 5 so với Bảng 3.

## Cách chạy

```
cd results/R3/tinh
python3 -I tinh.py
```

- Đã chạy bằng Python 3.13.18. Chỉ dùng thư viện chuẩn.
- Không có yếu tố ngẫu nhiên. Chạy hai lần cho cùng SHA-256 ở cả năm tệp kết quả.
- Script đọc `input/`. Nếu có `../../../data/ciaaw-atomic-weights.html`, script kiểm lại trích CIAAW với tệp gốc (lần chạy này: khớp).

## Tệp

| Tệp | Nội dung |
| --- | --- |
| `input/bang2.csv`, `bang3.csv`, `bang5.csv` | Chép nguyên từ `../nhap-A/` bằng `cp -p`. SHA-256 trùng bản gốc (ghi trong `ket-qua/tom-tat.md`). Không sửa ô nào. |
| `input/ciaaw-trich.csv` | 10 hàng (H, Li, C, O, Na, Mg, S, Cl, K, Ca) trích từ `data/ciaaw-atomic-weights.html`, bảng "Standard Atomic Weights 2024". Chuỗi giá trị chép đúng như trang in (khoảng trắng hẹp đổi thành dấu cách). |
| `input/phuong-trinh.md` | Phương trình (5)–(12) chép nguyên văn, kèm trang và tài liệu báo cáo dẫn; ghi rõ báo cáo không in phương trình nhiệt kế. |
| `tinh.py` | Toàn bộ phép tính bước 2–5. |
| `ket-qua/can-bang-dien-tich.csv` | meq/kg từng ion, CB% theo các phương án, nhóm theo CB tự tính và theo cột tác giả. |
| `ket-qua/na-k-mg.csv` | S, %Na, %K, %Mg theo eq. (5)–(8); nhận định của tác giả; loại nước ở Bảng 6. |
| `ket-qua/nhiet-do.csv` | Trạng thái từng nhiệt kế cho từng mẫu. Không có số nhiệt độ. |
| `ket-qua/so-sanh-bang3-bang5.csv` | 192 ô (24 mẫu × 8 cột): số của tác giả, cách tác giả lấy số, chênh lệch nếu so được. |
| `ket-qua/tom-tat.md` | Tóm tắt do script sinh. |

## Nguồn từng con số

| Con số | Nguồn |
| --- | --- |
| Nồng độ ion, SiO2 (mg/kg) | Bảng 2, tr. 403 (trang PDF 5), qua `input/bang2.csv` |
| Cân bằng điện tích của tác giả | Bảng 3, cột "Ionic balance", tr. 404 (trang PDF 6) |
| Nhiệt độ thạch anh, chalcedon, Na/K của tác giả | Bảng 3, tr. 404 |
| Na/K, K/Mg (Na–K–Mg), log Q/K, mô hình trộn, trung bình | Bảng 5, tr. 413 (trang PDF 15) |
| Nguyên tử khối | CIAAW, Standard Atomic Weights 2024, qua `input/ciaaw-trich.csv` |
| Phương trình tọa độ Na–K–Mg | UNU-GTP 1996-17, eq. (5)–(8), tr. 406 (trang PDF 8); báo cáo dẫn Giggenbach (1991). Phương trình theo UNU-GTP 1996-17, chưa đối chiếu với bài gốc hay bảng tính Powell & Cumming. |
| Định nghĩa CB% | Không có nguồn in trong `data/`. Dùng định nghĩa thông dụng theo yêu cầu đề bài. |
| Ngưỡng 5% và 15% | `CLAUDE.md`, mục "Quyết định đã chốt" |
| 144 °C | Tóm tắt, tr. 399 (trang PDF 1) |
| 141 °C | Mục 5, tr. 416 (trang PDF 18) |
| 151 °C | Mục 3.2, tr. 408 (trang PDF 10) |
| Mọi số còn lại | Do `tinh.py` tính từ các số trên |

Quy ước trang: trang PDF n ứng với trang in 398 + n.

## Các bước đã làm

### Bước 2: cân bằng điện tích

- Đổi mg/kg sang meq/kg: chia cho khối lượng mol ion (tổng nguyên tử khối CIAAW) rồi nhân với điện tích.
- Ion được tính (đều là cột có trong Bảng 2): cation Na⁺, K⁺, Ca²⁺, Mg²⁺; anion Cl⁻, SO4²⁻, HCO3⁻.
- Không tính: Al, Fe, Pb, As, B (báo cáo không cho dạng ion hay điện tích), SiO2 (không phải ion trong bảng). Bảng 2 không có F.
- CO3/HCO3: phương án chính (A) chỉ dùng HCO3, không cộng cột CO3. Lý do: ở 21 mẫu có CO3, meq(CO3)/meq(HCO3) nằm trong 0,816–1,193, nên cột CO3 có vẻ chứa cùng độ kiềm với cột HCO3. Đây là suy luận, không phải chữ của báo cáo. Phương án B cộng cả CO3 (điện tích 2−) để thấy ảnh hưởng.
- Phương án C thêm Li⁺ vào A. Kết quả gần như không đổi.
- Công thức: CB% = (Σcation − Σanion)/(Σcation + Σanion) × 100. Chưa có nguồn in trong `data/`.
- Powell & Cumming (2010), `data/powell-cumming-2010-SGP-TR-188-bai.pdf`, trang PDF 3: chỉ nói bảng tính tính tổng cation, tổng anion theo meq/kg và có "charge balance". Bài không in công thức. Bản PDF này không in số trang. Đề bài ghi "tr. 409": đó là số trang của UNU-GTP, không phải của bài Powell.
- Ngưỡng nhóm: |CB| < 5 dùng; 5 ≤ |CB| ≤ 15 giữ, gắn cờ; |CB| > 15 loại. Đúng 5 hoặc đúng 15 xếp vào nhóm giữa (không mẫu nào rơi đúng ngưỡng).

So với cột tác giả: không phương án nào tái lập được. Phương án A gần nhất nhưng |chênh| trung bình vẫn 8,0 điểm phần trăm; chỉ 3 mẫu chênh dưới 0,5 (M04, M08, M17 theo `ket-qua/can-bang-dien-tich.csv`). Đổi mẫu số thành trung bình (nhân 2), cộng CO3, hay đổi dấu đều làm xa hơn. Chênh lệch không có hệ thống rõ: có mẫu tác giả gần 0 còn ta ra −21 (M01), có mẫu ngược lại (M12: ta 1,1, tác giả 16,46). Tác giả nói số tính bằng chương trình WATCH (tr. 402). WATCH không có trong `data/`, nên không biết nó dùng định nghĩa nào.

Hai phiên bản phân nhóm và chỗ khác nhau: xem bảng trong `ket-qua/tom-tat.md`. Đáng chú ý:

- M01: ta loại (−21,3%), tác giả gần 0 (−0,33). Entry-diff đã ghi TDS của M01 in 1401, lớn hơn nhiều so với tổng các thành phần (397,4). Có thể hàng M01 có vấn đề, nhưng chưa xác minh.
- M06, M12, M31: tác giả cho trên 15% (loại theo ngưỡng đã chốt), ta ra dưới 15%. Tác giả vẫn nói mọi giá trị −0,33 đến 19,3 là "acceptable" (tr. 402).
- M17 bị loại ở cả hai cách.

### Bước 3: Na–K–Mg

- Tính S, %Na, %K, %Mg theo eq. (5)–(8), C tính bằng mg/kg. Tổng ba tọa độ bằng 100 ở mọi mẫu.
- Báo cáo không in công thức cho đường cân bằng hoàn toàn hay ranh giới nước chưa trưởng thành, chỉ vẽ trên Hình 3 (tr. 406). Không in chỉ số trưởng thành. Vì vậy phân loại ghi "chưa làm được, thiếu định nghĩa ranh giới có nguồn". Không tự đặt ranh giới.
- Tác giả nói về Na–K–Mg: mọi mẫu nằm trong vùng cân bằng một phần; M13, M14, M33 gần đường cân bằng hoàn toàn, các mẫu khác gần góc √Mg (tr. 406). Ở tr. 414 tác giả nói mọi mẫu trừ M06 nằm trong vùng cân bằng một phần. Hai câu này lệch nhau ở M06.
- Câu trong tóm tắt (tr. 399) "M13 và M14 là nước trưởng thành, còn lại là nước ngoại vi" là phân loại trên biểu đồ Cl–SO4–HCO3 (tr. 405), không phải Na–K–Mg. Bảng 6 (tr. 414) còn xếp thêm M16, M20, M24, M31, M33, M36 vào "mature or close to it". Chữ "mature" ở đây không cùng nghĩa với "cân bằng hoàn toàn" trên Na–K–Mg.
- Tọa độ tự tính khớp định tính với mô tả: M33, M14, M13 có %Mg thấp nhất (46,7; 56,4; 54,9); các mẫu khác có %Mg từ 70 trở lên. Đây chỉ là so định tính, chưa đối chiếu vị trí điểm trên Hình 3.

### Bước 4: nhiệt kế

Báo cáo không in phương trình nhiệt kế nào. Tôi đã xem bằng mắt cả 20 trang. Mười hai phương trình đánh số đều là tọa độ tam giác. Bảng 3 và Bảng 5 chỉ có chú thích tên tài liệu. Vì vậy thạch anh, chalcedon, Na–K, K–Mg đều ghi "chưa làm được, thiếu phương trình có nguồn".

- Bảy mẫu không có SiO2 (M01, M03, M04, M05, M06, M08, M12) ghi "không có silica" ở cột thạch anh và chalcedon.
- M01, M17 bị loại ở bước 2 (theo CB tự tính) nên ghi "loại ở bước 2".
- Quy tắc "mẫu chưa trưởng thành chỉ dùng silic" chưa áp dụng được vì bước 3 chưa phân loại.

### Bước 5: so với Bảng 3 và Bảng 5

Cách tác giả lấy số, theo chữ của báo cáo:

| Cột | Cách lấy | Trang |
| --- | --- | --- |
| Bảng 3: thạch anh, chalcedon, Na/K | Tính bằng chương trình WATCH | tr. 408 |
| Bảng 5: Na/K, K/Mg | Đọc trên Hình 3 | tr. 415 |
| Bảng 5: log Q/K | Đọc giao điểm đường cong trên Hình 5 (WATCH tính log Q/K) | tr. 408, 415 |
| Bảng 5: mô hình trộn | Dựng trên Hình 6, nhiệt độ lấy từ bảng hơi nước | tr. 408, 412 |
| Bảng 5: trung bình | "calculated average", không in cách tính | tr. 412 |

Chỉ ba cột của Bảng 3 là số tính. Các cột Bảng 5 (trừ trung bình) là số đọc trên biểu đồ, không so trực tiếp được với phương trình, kể cả khi sau này có phương trình.

Kết quả so: 0 ô nhiệt kế so được, vì bước 4 chưa có số. Trong 192 ô: 103 ô "chưa tính", 43 ô tác giả in khoảng (ví dụ "160-200"), 22 ô tác giả để trống, 24 ô cột trung bình đã so.

Kiểm nội bộ cột trung bình: lấy trung bình cộng các cột thạch anh, chalcedon, Na/K có số ở Bảng 3 rồi so với cột trung bình ở Bảng 5.

- 22 ô chênh dưới 1 °C. Trong đó 21 ô chênh không quá 0,1 °C (sai khác làm tròn) và M11 chênh 0,3 °C.
- M10: Bảng 5 in 127.2, trung bình Bảng 3 là 130.57 (chênh 3,4 °C).
- M13: Bảng 5 in 144.1, trung bình Bảng 3 là 150.73 (chênh 6,6 °C).
- Không tìm được tổ hợp cột nào cho ra 127.2 ở M10 hay 144.1 ở M13. Chưa giải thích được.

### 144 °C và 141 °C

- 144 °C (tóm tắt, tr. 399, mẫu M13): có trong Bảng 5, cột trung bình của M13 là 144.1 (tr. 413).
- 141 °C (kết luận, tr. 416, mẫu M13): không có ô nào của M13 trong Bảng 3 hay Bảng 5 làm tròn ra 141. Số gần 141 chỉ có ở M14 (Na/K Bảng 3: 141.4; trung bình Bảng 5: 140.9) và M24 (thạch anh: 140.8).
- Báo cáo còn một số thứ ba: 151 °C cho M13 (tr. 408). Số này không có trong bảng nào, nhưng khớp với trung bình cộng ba cột Bảng 3 của M13 (150.73).
- Kết luận: số khớp bảng là 144 °C. Số 141 °C gắn với M13 không có trong bảng; có thể tác giả lẫn với M14, nhưng đó là phỏng đoán.

## Chỗ lệch kế hoạch

1. Kế hoạch (`CLAUDE.md`, R3 bước 4) yêu cầu phương trình từ bảng tính Powell & Cumming hoặc bài gốc. Cả hai chưa có trong `data/`. Đề bài cho phép dùng phương trình in trong UNU-GTP 1996-17, nhưng báo cáo không in phương trình nhiệt kế. Bước 4 chưa làm được.
2. Bước 3 không phân loại được, vì báo cáo không in ranh giới vùng.
3. Bước 5 không có ô nhiệt kế nào so được. Phép kiểm (a) của đề cương chưa thực hiện được. Phần đã làm thêm (kiểm cột trung bình) không thay được phép kiểm (a).
4. Đề bài nói "eq. 5–8 nếu đúng là các phương trình đó": đúng, (5)–(8) là tọa độ Na–K–Mg. (9)–(12) là tọa độ Cl–Li–B, không phải nhiệt kế.
5. Đề bài ghi bài Powell "tr. 409": trong bản PDF có ở `data/`, đoạn nói về meq/kg nằm ở trang PDF 3, bài không in số trang.

## Giả định

- C trong eq. (5)–(8) tính bằng mg/kg (suy từ câu "calculated similarly" và chỗ ghi mg/kg ở eq. (1), tr. 405).
- Cột CO3 của Bảng 2 không cộng vào tổng anion ở phương án chính (xem lý do ở bước 2).
- Điện tích ion: Na⁺, K⁺, Li⁺, Ca²⁺, Mg²⁺, Cl⁻, SO4²⁻, HCO3⁻, CO3²⁻.
- Nguyên tố CIAAW cho dạng khoảng (H, Li, C, O, Mg, S, Cl) lấy trung điểm.
- "M!8" ở Bảng 2 là M18; "M56" ở Bảng 3 là M53 (cùng hàng 24 trong cả ba bảng). Ánh xạ nằm trong `tinh.py` (`MAP_BANG2`, `MAP_BANG3`).
- Dấu phẩy thập phân của M31 được đổi thành dấu chấm khi đọc, không sửa CSV.
- Ngưỡng 5 và 15 tính cả hai đầu vào nhóm "giữ, gắn cờ".

## Chưa xác minh

- Định nghĩa CB% chưa có nguồn in.
- Cách chương trình WATCH tính "ionic balance" (tr. 402) chưa biết.
- Ý nghĩa cột CO3 trong Bảng 2.
- Phương trình (5)–(8) chưa đối chiếu với Giggenbach (1991) hay bảng tính Powell & Cumming.
- Vì sao cột trung bình Bảng 5 của M10 và M13 không khớp trung bình Bảng 3.
- Vì sao kết luận ghi 141 °C cho M13.
- Hàng M01 của Bảng 2 (TDS 1401 và CB −21%).
- Toàn bộ kết quả chưa có agent kiểm và người kiểm.

## Không làm

Không tính và không viết Q_HIP, Pe hay công suất. Không điền số thiếu. Không làm tròn số đầu vào.

## Bổ sung sau khi kiểm

- **Kịch bản bỏ mẫu gắn cờ chưa làm.** Quyết định đã chốt yêu cầu: mẫu có cân bằng điện tích 5–15% được giữ, gắn cờ, và chạy thêm một kịch bản bỏ các mẫu này. Bước 2 mới phân nhóm; kịch bản bỏ mẫu thuộc phần tính tiềm năng và Monte Carlo, chưa có. Theo cách tính chính (phương án A) có 11 mẫu gắn cờ; danh sách ở `ket-qua/can-bang-dien-tich.csv`, cột `nhom_theo_CB_A`.
- **Mẫu sát ngưỡng.** M17 (−15,68%) sát ngưỡng loại 15%; M10 (−5,39%) và M18 (−5,92%) sát ngưỡng 5%. Kết quả phụ thuộc vào việc chọn nguyên tử khối (trung điểm khoảng CIAAW) và vào việc có cộng CO3 hay không. Nếu cộng CO3 (phương án B), phần lớn mẫu đổi nhóm (xem cột `nhom_theo_CB_B`). Không dùng nhóm của các mẫu này như kết luận chắc.
- **Mâu thuẫn trong chính báo cáo.** PDF 17 (tr. 415) viết mô hình trộn "slightly higher than geothermometers except M18 whose temperature is 100 °C", nhưng Bảng 5 ghi M18 = 224,0. Chưa giải thích được.
