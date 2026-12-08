# Kiểm tra độc lập R3 bước 2–5

Kiểm bởi agent. Chưa phải người kiểm. Không thay được bước kiểm của người trong nhóm.

Trang theo PDF (trang in = PDF + 398).

## Quy trình

- Tôi đọc ảnh render 300 dpi của các trang PDF 1, 4, 5, 6–18 trước khi mở bất kỳ tệp nào trong tinh/. Chưa đọc PDF 2, 3, 19, 20.
- Bản tự đọc lưu ở `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r3-kiem/ban-kiem.md`. Tôi ghi tệp đó xong rồi mới chạy `ls` và mở tinh/.
- Chưa mở tinh/ trước khi ghi. Không có ngoại lệ cần khai.

## 1. Tự đọc so với bản của người làm

Khớp:
- Báo cáo có đúng 12 phương trình đánh số. (1)–(4) Cl–SO4–HCO3, tr. PDF 7. (5)–(8) Na–K–Mg, tr. PDF 8. (9)–(12) Cl–Li–B, tr. PDF 9. Không có phương trình nhiệt kế (thạch anh, chalcedon, Na–K, K–Mg) và không có công thức cân bằng điện tích. Trùng với `input/phuong-trinh.md`.
- Chép (5)–(8) đúng. Tôi tự cộng: %Na + %K + %Mg = 100 theo (6)–(8). (11) in "100 C_Li" không có "/S". Người làm giữ nguyên và ghi chú. Đúng.
- Bảng 3 (PDF 6): do WATCH tính ("The chemical geothermometers used by this program ... listed in Table 3", PDF 10). Bảng 3 không có cột trung bình.
- Bảng 5 (PDF 15): Na/K và K/Mg đọc từ Hình 3 (PDF 17: "The temperatures read from Figure 3 are Na-K and Mg-K"). LogQ/K là khoảng đọc từ Hình 5. Mô hình trộn dựng từ Hình 6. Cột trung bình là "calculated average" (PDF 14), không in cách tính.
- Mã mẫu: Bảng 2 hàng 16 in "M!8" (PDF 5). Bảng 3 hàng 24 in "M56", còn Bảng 2, Hình 2–5, Bảng 5 in "M53". M31 ở Bảng 2 dùng dấu phẩy thập phân ở Mg, Al, Li, Fe.

Bổ sung (không phải lỗi của người làm):
- PDF 17 viết mô hình trộn "slightly higher than geothermometers except M18 whose temperature is 100 °C". Bảng 5 (PDF 15) ghi M18 = 224.0. Mâu thuẫn trong chính báo cáo. Người làm không nêu.
- PDF 17 và 18: "temperatures resulting from geothermometers calculated by WATCH may be considered as average temperatures". README nói cột trung bình "không in cách tính". Đúng ở mức công thức, nhưng câu này là manh mối nhỏ về ý tác giả.
- PDF 8 ghi Na/K "150 to 210 °C", Bảng 5 phần lớn là "160-200". Không ảnh hưởng kết quả.

## 2. Kiểm input/

- `bang2.csv`, `bang3.csv`, `bang5.csv` so với `results/R3/nhap-A/`: SHA-256 trùng cả ba. bang2 b7a33211…, bang3 8f53c8dc…, bang5 078ffdf6….
- `ciaaw-trich.csv`: tôi tự trích lại 10 nguyên tố từ `data/ciaaw-atomic-weights.html` bằng regex riêng. Cả 10 hàng (Z, ký hiệu, tên, giá trị in, ghi chú m/g) khớp từng ký tự. Trang HTML là "Standard Atomic Weights". SHA-256 HTML b4828259…, đúng như tom-tat.md.
- So mắt vài ô Bảng 2 trên PDF 5 (M01, M31, M!8, M13): khớp CSV. Tôi không kiểm lại cả 24 hàng. Đó là việc của bước nhập.

## 3. Chạy lại và tính lại độc lập

Chạy lại:
- Chép tinh/ và `data/ciaaw-atomic-weights.html` vào scratchpad, xóa ket-qua/, chạy `python3 -I tinh.py` (Python 3.13.18).
- `diff -r` và `cmp` từng tệp: giống từng byte với ket-qua/ đã lưu. Cả 5 tệp (4 CSV và tom-tat.md).

Tính lại bằng mã riêng (không dùng tinh.py). Dùng trung điểm CIAAW cho nguyên tử khối dạng khoảng. Công thức CB% = (cation − anion)/(cation + anion) × 100. Anion: Cl, SO4 (2−), HCO3, không cộng CO3.

| Mẫu | Σcation meq/kg | Σanion meq/kg | CB% (tôi) | CB% (tinh.py) | CB% có CO3 (tôi) |
| --- | --- | --- | --- | --- | --- |
| M01 | 3.2194 | 4.9589 | −21.269 | −21.2689 | −39.129 |
| M06 | 10.1282 | 9.2327 | 4.626 | 4.6255 | −0.267 |
| M10 | 5.2741 | 5.8746 | −5.386 | −5.3863 | −22.144 |
| M12 | 5.3489 | 5.2310 | 1.114 | 1.1143 | −18.521 |
| M13 | 80.8898 | 93.5413 | −7.253 | −7.2530 | −7.939 |
| M17 | 3.3110 | 4.5420 | −15.676 | −15.6762 | −29.198 |
| M18 (in "M!8") | 4.4229 | 4.9798 | −5.923 | −5.9232 | −25.680 |
| M31 | 5.2848 | 4.5599 | 7.363 | 7.3628 | −5.371 |
| M33 | 61.1864 | 59.7959 | 1.149 | 1.1493 | 1.149 |

- Chín mẫu khớp tới 4 chữ số thập phân.
- M17 = −15.68, nằm sát ngưỡng 15%. Nhóm "loại" đúng theo ngưỡng. Kết quả nhạy với chọn nguyên tử khối và có/không cộng CO3, nên cần ghi chú khi dùng.
- Đổi đơn vị đúng: mg/kg chia khối lượng mol rồi nhân điện tích. Điện tích: Na, K = 1; Ca, Mg = 2; Cl, HCO3 = 1; SO4 = 2; CO3 = 2.
- CO3/HCO3: tỉ số meq(CO3)/meq(HCO3) ở 21 mẫu từ 0.816 đến 1.193. Đúng như README. Chọn không cộng CO3 là suy luận, README ghi rõ là suy luận và có phương án B. Hợp lý. Không phải nguồn in.
- M31 dấu phẩy: CSV giữ "0,69" v.v., script đổi sang dấu chấm khi đọc. Kết quả của tôi (cùng cách đọc) khớp.
- "M!8" ánh xạ sang M18, "M56" sang M53 trong tinh.py. Ánh xạ này là giả định hợp lý (cùng hàng 24 và cùng hàng 16 ở các bảng) và README nêu rõ.

Tọa độ Na–K–Mg theo (5)–(8), mg/kg, tính riêng:

| Mẫu | S | %Na | %K | %Mg | khớp tinh.py |
| --- | --- | --- | --- | --- | --- |
| M13 | 5.1164 | 26.210 | 18.855 | 54.935 | có |
| M20 | 2.3693 | 23.074 | 6.808 | 70.118 | có |
| M31 | 0.9930 | 10.987 | 5.358 | 83.655 | có |
| M33 | 2.7079 | 38.960 | 14.328 | 46.712 | có |

Cột "trung bình" Bảng 5 so với trung bình cộng ba cột Bảng 3 (tôi tự tính từ CSV): M10 127.2 so với 130.57 (chênh 3.37); M13 144.1 so với 150.73 (chênh 6.63); M11 124.4 so với 124.70; M14 140.9 so với 140.90. Trùng ket-qua/.

## 4. Kiểm khẳng định với PDF

Đúng:
- 144 °C ở tóm tắt (PDF 1, tr. 399, M13) và Bảng 5 M13 = 144.1 (PDF 15).
- 141 °C ở PDF 18 (tr. 416): "highest estimated ... 141 °C (sample M13)". Không ô nào của M13 làm tròn ra 141. 141.4 là Na/K của M14 (Bảng 3, PDF 6), 140.9 là trung bình M14 (Bảng 5), 140.8 là thạch anh M24. README đúng. Phần "có thể tác giả lẫn M14" được gắn nhãn phỏng đoán. Hợp lý.
- 151 °C ở PDF 10 (tr. 408): "95 °C (M08) to 151 °C (M13)". Không có trong bảng nào. Bảng 5 M08 = 95.0. Ba cột Bảng 3 của M13 có trung bình 150.73, khớp 151. Người làm chỉ nói "khớp", không nói tác giả tính thế. Đúng mức.
- Câu "acceptable" ở PDF 4 (tr. 402): "gave values ranging from -0.33-19.3 (Table 3), which are acceptable for equilibrium calculations". 19.3 là CB của M31 ở Bảng 3 (PDF 6). Câu thứ hai "ionic balances ... acceptable for interpretation" ở PDF 16 (tr. 414). Cả hai có. Tác giả không nêu ngưỡng số. Cột tác giả: 5 mẫu dưới 5, 15 mẫu 5–15, 4 mẫu trên 15 (M06 15.13, M12 16.46, M17 −16.07, M31 19.3). Tôi đếm lại, khớp "5 / 15 / 4".
- M13/M14: PDF 1 và PDF 7 xếp là nước "mature". PDF 8 và PDF 16 xếp cả hai vào vùng cân bằng một phần, gần đường cân bằng hoàn toàn (cùng M33). PDF 16 loại M06 (nước đun bởi hơi) khỏi câu "partially equilibrated", PDF 8 nói "All waters". README nêu đúng cả hai chỗ lệch này. Bảng 6 (PDF 16) xếp thêm M16, M20, M24, M31, M33, M36 vào "mature or close to it". Đúng.
- M10, M13: chênh như trên. Đúng.
- Số trang trong README (402, 403, 404, 405, 406, 408, 412, 413, 414, 415, 416) khớp với đối chiếu của tôi. Quy ước PDF + 398 đúng.
- Powell & Cumming, trang PDF 3, có câu về meq/kg và charge balance, không in công thức. Khớp.
- Ngưỡng 5% và 15% khớp `CLAUDE.md`, mục "Quyết định đã chốt".
- `entry-diff.md` dòng 34 có ghi TDS M01 = 1401 so với tổng 397.4. README trích đúng.

Khẳng định sai: không tìm thấy khẳng định sai trong README.md và tom-tat.md.

Khẳng định thiếu căn cứ hoặc thiếu sót:
1. `CLAUDE.md` bước 2 yêu cầu mẫu ±5–15% "giữ nhưng gắn cờ và chạy thêm một kịch bản bỏ các mẫu này". README và tom-tat.md gắn cờ nhưng không có kịch bản bỏ mẫu, và mục "Chỗ lệch kế hoạch" không nói điều này. Cần thêm một dòng vào "Chỗ lệch kế hoạch" hoặc làm kịch bản đó.
2. Số cho mẫu sát ngưỡng chưa gắn cờ độ nhạy. M17 (−15.68) sát 15%. M10 (−5.39) và M18 (−5.92) sát 5%. Đổi cách xử lý CO3 làm các mẫu này đổi nhóm (xem bảng, cột "có CO3"). README chỉ nêu có phương án B, chưa nêu rằng nhóm "loại" của M17 phụ thuộc vào lựa chọn này. Nên thêm.
3. Bước 4 và 5 chưa làm được (không có phương trình nhiệt kế). README nói thẳng. Không phải lỗi, nhưng phép kiểm (a) của đề cương vẫn chưa có kết quả.

## 5. Câu chữ

- Không có câu nào ngụ ý nhóm đi lấy mẫu hay đo mới. Câu về lấy mẫu chỉ mô tả việc của tác giả báo cáo (tr. 402, 413, 414). Đã grep.
- Q_HIP, Pe, công suất chỉ xuất hiện ở dòng README "Không tính và không viết Q_HIP, Pe hay công suất". Không có con số nào. MW: không có.
- Ô thiếu không bị điền thay. Bảy mẫu không có silica ghi "không có silica". Ô trống của tác giả ghi "tác giả để trống". CO3 trống ở M33, M36, M53 ở phương án B không cộng gì, và README nói rõ.
- Chỗ lệch kế hoạch và giả định được nêu: không có phương trình nhiệt kế, không phân loại Na–K–Mg được, CO3 không cộng, trung điểm CIAAW, ánh xạ M!8 và M56, dấu phẩy M31, ngưỡng tính cả hai đầu. Thiếu: kịch bản bỏ mẫu gắn cờ (mục 4, điểm 1).
- Trạng thái "chưa có agent kiểm, chưa có người kiểm" ghi ở đầu README và tom-tat.md. Nay đã có agent kiểm (tệp này). Người làm nên cập nhật dòng trạng thái. Người kiểm vẫn chưa có.

## Kết luận

**Đạt**, kèm hai chỗ cần sửa nhỏ.

Lý do: input trùng SHA-256 với nhap-A. CIAAW khớp HTML. tinh.py chạy lại cho kết quả giống từng byte. CB của 9 mẫu và Na–K–Mg của 4 mẫu tính độc lập khớp. Mọi khẳng định về trang, 19.3%, "acceptable", 144/141/151 và chênh lệch M10, M13 khớp PDF. Không có câu ngụ ý đi lấy mẫu, không có con số Q_HIP/Pe/MW, không có ô thiếu bị điền.

Cần sửa:
1. Thêm kịch bản bỏ mẫu gắn cờ hoặc ghi vào "Chỗ lệch kế hoạch" rằng chưa làm.
2. Ghi độ nhạy của M17, M10, M18 với cách xử lý CO3.

Việc này vẫn cần người trong nhóm kiểm từng con số trước khi đưa vào đề cương.
