# R3 bước 2–5: tóm tắt (do tinh.py sinh)

Trạng thái: agent đã làm, chưa có agent kiểm, chưa có người kiểm (Quý phải kiểm).

Python 3.13.18. Không có yếu tố ngẫu nhiên.

Phương trình theo UNU-GTP 1996-17, eq. (5)–(8), tr. 406; chưa đối chiếu với bài gốc hay bảng tính Powell & Cumming. Báo cáo không in phương trình nhiệt kế nào (xem input/phuong-trinh.md).

## Đầu vào

- input/bang2.csv: SHA-256 b7a332112b3e2d6c96875a43746a607a70fe3928f472a82929cc7df7235eae2a
- input/bang3.csv: SHA-256 8f53c8dceded45d3a1561e414e1466a86f68f842b5bf62caf9e9ddc14d64de46
- input/bang5.csv: SHA-256 078ffdf63cb74694652d6b4678cb03f316da0461ea5c8e04ec00b57b9a9da552
- input/ciaaw-trich.csv: SHA-256 afd54f306cdf50d501b79677f42f5e6aba87636393743e4ca00e087872723f61
- Kiểm trích CIAAW: khớp HTML gốc (../../../data/ciaaw-atomic-weights.html, SHA-256 b48282594b1fb01eee3cbc9d469ce5e3483b628157ea1b09ede33e3476895cf2)

Nguyên tử khối dùng (CIAAW, Standard Atomic Weights 2024):

| Ký hiệu | Giá trị in | Giá trị dùng | Cách lấy |
| --- | --- | --- | --- |
| H | [1.007 84, 1.008 11] | 1.007975 | trung điểm khoảng [1.00784, 1.00811] |
| Li | [6.938, 6.997] | 6.9675 | trung điểm khoảng [6.938, 6.997] |
| C | [12.0096, 12.0116] | 12.0106 | trung điểm khoảng [12.0096, 12.0116] |
| O | [15.999 03, 15.999 77] | 15.9994 | trung điểm khoảng [15.99903, 15.99977] |
| Na | 22.989 769 28(2) | 22.98976928 | giá trị in, bỏ phần độ không đảm bảo trong ngoặc |
| Mg | [24.304, 24.307] | 24.3055 | trung điểm khoảng [24.304, 24.307] |
| S | [32.059, 32.076] | 32.0675 | trung điểm khoảng [32.059, 32.076] |
| Cl | [35.446, 35.457] | 35.4515 | trung điểm khoảng [35.446, 35.457] |
| K | 39.0983(1) | 39.0983 | giá trị in, bỏ phần độ không đảm bảo trong ngoặc |
| Ca | 40.078(4) | 40.078 | giá trị in, bỏ phần độ không đảm bảo trong ngoặc |

Khối lượng ion suy ra: Na = 22.98977, K = 39.09830, Ca = 40.07800, Mg = 24.30550, Li = 6.96750, Cl = 35.45150, SO4 = 96.06510, HCO3 = 61.01677, CO3 = 60.00880 g/mol.

## Bước 2: cân bằng điện tích

Định nghĩa dùng: CB% = (Σcation − Σanion)/(Σcation + Σanion) × 100, với Σ tính bằng meq/kg. Định nghĩa này chưa có nguồn in trong data/. Powell & Cumming (2010, trang PDF 3; bản PDF không in số trang) chỉ nói tổng cation, tổng anion tính bằng meq/kg và có tính charge balance, không in công thức.

Phương án chính (A): cation Na, K, Ca, Mg; anion Cl, SO4, HCO3; KHÔNG cộng cột CO3. Phương án B cộng thêm CO3 (điện tích 2−). Phương án C là A cộng thêm Li.

Lý do không cộng CO3 ở phương án chính: ở 21 mẫu có số CO3, tỉ số meq(CO3)/meq(HCO3) nằm trong 0.816–1.193, nghĩa là cột CO3 mang lượng đương lượng gần bằng cột HCO3. Nếu cộng cả hai thì có thể đếm hai lần cùng một độ kiềm. Đây là suy luận từ số liệu, báo cáo không giải thích cột CO3 (Bảng 1, tr. 402 chỉ ghi CO3 và HCO3 đo bằng chuẩn độ). Ba mẫu M33, M36, M53 để trống CO3; ở phương án B chúng không được cộng gì thêm.

| Nhóm | Theo CB tự tính (A) | Theo cột tác giả (Bảng 3) | Theo phương án B (có CO3) |
| --- | --- | --- | --- |
| dùng | 11: M06, M07, M09, M11, M12, M14, M16, M20, M22, M24, M33 | 5: M01, M10, M16, M33, M36 | 4: M06, M14, M20, M33 |
| giữ, gắn cờ | 11: M03, M04, M05, M08, M10, M13, M18, M19, M31, M36, M53 | 15: M03, M04, M05, M07, M08, M09, M11, M13, M14, M18, M19, M20, M22, M24, M53 | 4: M13, M31, M36, M53 |
| loại | 2: M01, M17 | 4: M06, M12, M17, M31 | 16: M01, M03, M04, M05, M07, M08, M09, M10, M11, M12, M16, M17, M18, M19, M22, M24 |

Mẫu khác nhóm giữa A và cột tác giả (13): M01 (loại / dùng), M06 (dùng / loại), M07 (dùng / giữ, gắn cờ), M09 (dùng / giữ, gắn cờ), M10 (giữ, gắn cờ / dùng), M11 (dùng / giữ, gắn cờ), M12 (dùng / loại), M14 (dùng / giữ, gắn cờ), M20 (dùng / giữ, gắn cờ), M22 (dùng / giữ, gắn cờ), M24 (dùng / giữ, gắn cờ), M31 (giữ, gắn cờ / loại), M36 (giữ, gắn cờ / dùng).

Thử tái lập số của tác giả (|chênh| tính bằng điểm phần trăm):

| Phương án | |chênh| trung bình | số mẫu |chênh| < 0,5 | số mẫu < 1 | |chênh| lớn nhất |
| --- | --- | --- | --- | --- |
| A (HCO3, không CO3), mẫu số tổng | 8.02 | 3 | 3 | 20.94 |
| A, mẫu số trung bình (x2) | 12.03 | 2 | 3 | 42.21 |
| B (HCO3 + CO3), mẫu số tổng | 19.38 | 0 | 0 | 38.99 |
| B, mẫu số trung bình (x2) | 35.52 | 0 | 0 | 77.93 |
| C (A thêm Li), mẫu số tổng | 7.99 | 3 | 3 | 20.83 |
| A, đổi dấu | 13.84 | 0 | 0 | 31.75 |

Không phương án nào tái lập được cột tác giả. Tác giả ghi số được tính bằng chương trình WATCH (tr. 402); WATCH không có trong data/ nên không kiểm được cách tính của nó.

## Bước 3: Na–K–Mg

Đã tính tọa độ tam giác %Na, %K, %Mg theo eq. (5)–(8) cho 24 mẫu (ket-qua/na-k-mg.csv). Tổng ba tọa độ = 100 ở mọi mẫu: đúng.

Phân loại: chưa làm được, thiếu định nghĩa ranh giới có nguồn. Báo cáo chỉ vẽ đường cân bằng hoàn toàn và ranh giới nước chưa trưởng thành trên Hình 3 (tr. 406), không in công thức. Báo cáo không in chỉ số trưởng thành.

Nhận định của tác giả về Na–K–Mg: tr. 406: 'All waters plot in the field of partially equilibrated waters.' Nhóm gần đường cân bằng hoàn toàn: M13, M14, M33; các mẫu còn lại gần góc √Mg. tr. 414: 'All the samples except for sample M06 which is steam-heated water, plotted in the field of partially equilibrated waters'.

Câu trong tóm tắt (tr. 399) 'M13 và M14 là nước trưởng thành, còn lại là nước ngoại vi' dựa trên biểu đồ Cl–SO4–HCO3 (tr. 405), không phải Na–K–Mg. Trên Na–K–Mg, tác giả xếp cả M13, M14 vào vùng cân bằng một phần (tr. 406).

## Bước 4: nhiệt kế

Thạch anh, chalcedon, Na–K, K–Mg: chưa làm được, thiếu phương trình có nguồn. Báo cáo chỉ ghi tên tài liệu (chú thích Bảng 3, Bảng 5), không in phương trình. Không có số nhiệt độ nào được tính.

Mẫu không có silica (7): M01, M03, M04, M05, M06, M08, M12.
Mẫu bị loại ở bước 2 nên không tính: M01, M17.

## Bước 5: so với Bảng 3 và Bảng 5

Tổng số ô: 192 (24 mẫu × 8 cột).
- chưa tính (thiếu phương trình có nguồn), không so được: 103 ô
- tác giả in khoảng; chưa tính (thiếu phương trình có nguồn): 43 ô
- tác giả để trống: 22 ô
- đã so: 24 ô

Ô nhiệt kế so được với phương trình: 0, vì bước 4 chưa tính được.

Kiểm nội bộ cột 'trung bình' của Bảng 5 so với trung bình cộng các cột thạch anh, chalcedon, Na/K của Bảng 3 (24 ô):

- < 1 °C: 22 ô
- 1–5 °C: 1 ô (M10: 127.2 so với 130.57)
- > 5 °C: 1 ô (M13: 144.1 so với 150.73)
- Trong nhóm < 1 °C, ô chênh trên 0,1 °C: M11 (124.4 so với 124.70)

## 144 °C và 141 °C

Tóm tắt (tr. 399): 'The highest temperature predicted for a single hot spring is 144°C (sample M13)'. Kết luận (tr. 416): 'The highest estimated geothermometer temperature is 141 °C (sample M13)'. Mục 3.2 (tr. 408): trung bình 'in the range 95°C (sample M08) to 151°C (sample M13)'.

Các ô trong Bảng 3 (tr. 404) và Bảng 5 (tr. 413) làm tròn ra 144, 141 hoặc 151:

| Mốc | Bảng | Trang in | Mẫu | Cột | Ô in |
| --- | --- | --- | --- | --- | --- |
| 141 | Bảng 3 | 404 | M14 | Na_K_C | 141.4 |
| 141 | Bảng 3 | 404 | M24 | quartz_C | 140.8 |
| 141 | Bảng 5 | 413 | M14 | average_geothermometer_C | 140.9 |
| 144 | Bảng 5 | 413 | M13 | average_geothermometer_C | 144.1 |

Đọc bảng trên: số 144 có trong Bảng 5 (trung bình của M13 là 144.1). Không ô nào của M13 làm tròn ra 141; các ô làm tròn ra 141 đều thuộc mẫu khác (M14, M24). Không ô nào làm tròn ra 151; số 151 ở tr. 408 khớp với trung bình cộng ba cột Bảng 3 của M13 do script tính (150.73). Các ô của M13 tìm thấy: average_geothermometer_C 144.1.

