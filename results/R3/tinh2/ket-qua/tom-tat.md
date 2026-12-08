# R3 bước 2-5 (lần 2, dùng bảng tính Powell & Cumming): tóm tắt (do tinh.py sinh)

Trạng thái: agent đã làm, chưa có agent kiểm, chưa có người kiểm (Quý phải kiểm).

**Cảnh báo.** Mọi phương trình lấy từ bảng tính Powell & Cumming theo bản v3 không chính thức (nguồn Scribd; người lưu cuối khác tác giả). Chưa đối chiếu với bản chính thức.

## Môi trường và đầu vào

- Python 3.13.18; openpyxl 3.1.5; LibreOffice 24.2.7.2 420(Build:2).
- Không có yếu tố ngẫu nhiên. Bản chạy khác nhau cho cùng CSV (trừ hai tệp xlsx trong kiem-cheo-lo/, có dấu thời gian).
- input/bang2.csv: SHA-256 b7a332112b3e2d6c96875a43746a607a70fe3928f472a82929cc7df7235eae2a
- input/bang3.csv: SHA-256 8f53c8dceded45d3a1561e414e1466a86f68f842b5bf62caf9e9ddc14d64de46
- input/bang5.csv: SHA-256 078ffdf63cb74694652d6b4678cb03f316da0461ea5c8e04ec00b57b9a9da552
- Bảng tính (data/): SHA-256 cef456cdcf4781fabeac0e2882cbeebc42c6cebda732399dada7a64a0a000119 (khớp ghi chú ở data/NGUON-TAI.md).
- Đã kiểm 27 ô công thức nguồn có đủ hằng số mà hàm Python dùng.

## Bước 2: cân bằng điện tích theo bảng tính (Input!BM:BO)

| Nhóm | Theo bảng tính | Theo cột tác giả (Bảng 3) | Lần trước (tự chọn, phương án A) | Độ nhạy: bảng tính, để trống cột CO3 |
| --- | --- | --- | --- | --- |
| dùng | 4: M06, M14, M20, M33 | 5: M01, M10, M16, M33, M36 | 11: M06, M07, M09, M11, M12, M14, M16, M20, M22, M24, M33 | 11: M06, M07, M09, M11, M12, M14, M16, M20, M22, M24, M33 |
| giữ, gắn cờ | 7: M11, M13, M16, M24, M31, M36, M53 | 15: M03, M04, M05, M07, M08, M09, M11, M13, M14, M18, M19, M20, M22, M24, M53 | 11: M03, M04, M05, M08, M10, M13, M18, M19, M31, M36, M53 | 11: M03, M04, M05, M08, M10, M13, M18, M19, M31, M36, M53 |
| loại | 13: M01, M03, M04, M05, M07, M08, M09, M10, M12, M17, M18, M19, M22 | 4: M06, M12, M17, M31 | 2: M01, M17 | 2: M01, M17 |

Mẫu khác nhóm so với cột tác giả (17): M01 (loại / dùng); M03 (loại / giữ, gắn cờ); M04 (loại / giữ, gắn cờ); M05 (loại / giữ, gắn cờ); M06 (dùng / loại); M07 (loại / giữ, gắn cờ); M08 (loại / giữ, gắn cờ); M09 (loại / giữ, gắn cờ); M10 (loại / dùng); M14 (dùng / giữ, gắn cờ); M16 (giữ, gắn cờ / dùng); M18 (loại / giữ, gắn cờ); M19 (loại / giữ, gắn cờ); M20 (dùng / giữ, gắn cờ); M22 (loại / giữ, gắn cờ); M31 (giữ, gắn cờ / loại); M36 (giữ, gắn cờ / dùng).

Mẫu đổi nhóm so với lần trước (14): M03 (giữ, gắn cờ -> loại); M04 (giữ, gắn cờ -> loại); M05 (giữ, gắn cờ -> loại); M07 (dùng -> loại); M08 (giữ, gắn cờ -> loại); M09 (dùng -> loại); M10 (giữ, gắn cờ -> loại); M11 (dùng -> giữ, gắn cờ); M12 (dùng -> loại); M16 (dùng -> giữ, gắn cờ); M18 (giữ, gắn cờ -> loại); M19 (giữ, gắn cờ -> loại); M22 (dùng -> loại); M24 (dùng -> giữ, gắn cờ).

Thử tái lập cột 'ionic balance' của tác giả (|chênh| tính bằng điểm phần trăm, 24 mẫu, cùng cách đo với lần trước):

| Cách tính | |chênh| trung bình | |chênh| lớn nhất (mẫu) | số mẫu < 0.5 | số mẫu < 1 | số mẫu < 5 | hệ số tương quan |
| --- | --- | --- | --- | --- | --- | --- |
| Bảng tính (Input!BO x 100) | 19.25 | 38.85 (M22) | 0 | 0 | 4 | 0.285 |
| Lần trước (phương án A) | 8.02 | 20.94 (M01) | 3 | 3 | 11 | 0.715 |
| Độ nhạy: bảng tính, để trống cột CO3 | 7.98 | 20.76 (M01) | 2 | 3 | 11 | 0.714 |
| Bảng tính, đổi dấu | 18.72 | 45.19 (M17) | 0 | 0 | 1 | |

Độ nhạy: nếu dùng hệ số Fe của hàng 6 (0.03581) cho mọi hàng thay vì 0.05372 ở hàng 28..31, mẫu đổi nhóm: không có. Chênh CB lớn nhất vì việc này: 0.0161 điểm phần trăm.

## Bước 3: phân loại Na-K-Mg bằng hai đường trong trang ẩn Ref (theo bản v3 không chính thức)

- Tgrid chỉ có lưới. Ref có đường cân bằng hoàn toàn (Ref!AK31:AO50) và đường 'immature waters' (Ref!AP31:AT50, hệ số Ref!AQ30 = 0.08). Chi tiết ở input/phuong-trinh-bang-tinh.md mục 6.
- Thuật toán: mẫu có tọa độ (Na, K, sqrt(Mg)) chuẩn hoá. Tia từ đỉnh sqrt(Mg) qua mẫu giữ tỉ lệ K/(Na+K) không đổi. Tìm giao điểm của tia với mỗi đường (nội suy tuyến tính giữa hai điểm đã tính của bảng tính) rồi so phần sqrt(Mg): <= đường cân bằng hoàn toàn: cân bằng hoàn toàn; giữa hai đường: cân bằng một phần; > đường chưa trưởng thành: chưa trưởng thành.

- chưa trưởng thành (ngoài đường nước chưa trưởng thành, phía góc sqrt(Mg)): 17 mẫu (M01, M03, M04, M05, M06, M07, M08, M09, M10, M11, M16, M17, M18, M19, M22, M24, M31)
- cân bằng một phần: 7 mẫu (M12, M13, M14, M20, M33, M36, M53)

So với lời văn của tác giả (tr. 406: 'All waters' ở vùng cân bằng một phần; tr. 414 loại M06): mẫu lệch = M01, M03, M04, M05, M07, M08, M09, M10, M11, M16, M17, M18, M19, M22, M24, M31. Theo Hình 3 (agent kiểm đối chiếu bằng mắt) các điểm gần khớp với phân loại của bảng tính, nên số mẫu lệch này chỉ đúng với lời văn, không phải với hình.
Tọa độ phần trăm khớp với lần trước (chênh lớn nhất 4.91e-05 điểm phần trăm).

## Bước 4: nhiệt độ

Bảng đầy đủ: ket-qua/nhiet-do.csv. Mẫu không có SiO2 (M01, M03, M04, M05, M06, M08, M12) ghi 'không có silica'. Mẫu loại theo cân bằng điện tích (M01, M03, M04, M05, M07, M08, M09, M10, M12, M17, M18, M19, M22) vẫn có số, gắn trạng thái 'loại theo cân bằng điện tích'. Chưa chọn nhiệt kế nào theo phân loại Na-K-Mg.

| Mẫu | Nhóm CB | Quartz cond. | Chalcedony | Na/K Arnórsson 1983 | Na/K Giggenbach 1988 | K/Mg Giggenbach 1986 | Na-K-Ca hc. Mg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M01 | loại theo cân bằng điện tích | không có silica | không có silica | 123.5 | 173.9 | 68.9 | 52.7 |
| M03 | loại theo cân bằng điện tích | không có silica | không có silica | 106.0 | 158.8 | 71.9 | 81.2 |
| M04 | loại theo cân bằng điện tích | không có silica | không có silica | 129.9 | 179.4 | 80.4 | 95.5 |
| M05 | loại theo cân bằng điện tích | không có silica | không có silica | 109.5 | 161.9 | 56.4 | 53.1 |
| M06 | dùng | không có silica | không có silica | 129.5 | 179.0 | 67.7 | 53.5 |
| M07 | loại theo cân bằng điện tích | 128.6 | 100.9 | 115.5 | 167.0 | 68.6 | 78.6 |
| M08 | loại theo cân bằng điện tích | không có silica | không có silica | 109.4 | 161.7 | 66.9 | 79.4 |
| M09 | loại theo cân bằng điện tích | 125.9 | 97.8 | 147.8 | 194.3 | 77.0 | 71.0 |
| M10 | loại theo cân bằng điện tích | 133.9 | 106.6 | 152.6 | 198.2 | 92.9 | 130.3 |
| M11 | giữ, gắn cờ | 139.1 | 112.4 | 125.3 | 175.5 | 87.4 | 103.6 |
| M12 | loại theo cân bằng điện tích | không có silica | không có silica | 109.1 | 161.5 | 87.2 | 116.9 |
| M13 | giữ, gắn cờ | 155.4 | 130.6 | 163.6 | 207.3 | 132.2 | 172.1 |
| M14 | dùng | 154.4 | 129.4 | 141.0 | 188.7 | 125.1 | 159.2 |
| M16 | giữ, gắn cờ | 141.9 | 115.5 | 119.8 | 170.7 | 90.2 | 124.6 |
| M17 | loại theo cân bằng điện tích | 125.9 | 97.9 | 117.1 | 168.4 | 63.8 | 75.1 |
| M18 | loại theo cân bằng điện tích | 133.3 | 106.1 | 128.2 | 177.9 | 78.0 | 72.5 |
| M19 | loại theo cân bằng điện tích | 133.3 | 106.1 | 120.7 | 171.6 | 74.0 | 69.8 |
| M20 | dùng | 123.3 | 95.0 | 96.6 | 150.6 | 95.1 | 75.5 |
| M22 | loại theo cân bằng điện tích | 119.8 | 91.1 | 90.3 | 145.0 | 66.2 | 61.2 |
| M24 | giữ, gắn cờ | 141.1 | 114.7 | 114.3 | 166.1 | 80.6 | 106.8 |
| M31 | giữ, gắn cờ | 154.5 | 129.6 | 131.6 | 180.8 | 84.3 | 121.6 |
| M33 | dùng | 148.5 | 122.8 | 111.2 | 163.4 | 128.6 | 139.4 |
| M36 | giữ, gắn cờ | 136.2 | 109.2 | 116.6 | 168.0 | 96.4 | 139.0 |
| M53 | giữ, gắn cờ | 124.3 | 96.1 | 109.4 | 161.8 | 94.1 | 135.6 |

## Bước 5: so với Bảng 3 và Bảng 5

Chênh = bảng tính trừ bài. Nhóm chênh: dưới 1 °C, 1-5 °C, trên 5 °C (theo giá trị tuyệt đối). 'Khớp làm tròn' là số ô chênh <= 0.1 °C (bài làm tròn đến 0.1). Cột đầy đủ: ket-qua/tai-lap-theo-nhiet-ke.csv.

### Bảng 3 (cả 24 mẫu có số)

| Cột của bài | Nhiệt kế bảng tính | n | chênh TB có dấu | |chênh| TB | |chênh| lớn nhất (mẫu) | khớp làm tròn | <1 | 1-5 | >5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quartz_C | Quartz conductive (Report!F) | 17 | 0.99 | 0.99 | 2.62 (M31) | 1 | 8 | 9 | 0 |
| quartz_C | Quartz adiabatic (Report!G) | 17 | -3.56 | 3.56 | 7.66 (M13) | 0 | 0 | 14 | 3 |
| chalc_C | Chalcedony conductive (Report!E) | 17 | 1.10 | 1.10 | 2.88 (M31) | 1 | 8 | 9 | 0 |
| Na_K_C | Na/K Fournier 1979 (Report!P) | 24 | 32.52 | 32.52 | 47.33 (M08) | 0 | 0 | 0 | 24 |
| Na_K_C | Na/K Truesdell 1976 (Report!Q) | 24 | -9.76 | 10.03 | 11.97 (M09) | 0 | 0 | 1 | 23 |
| Na_K_C | Na/K Giggenbach 1988 (Report!R) | 24 | 51.43 | 51.43 | 66.75 (M08) | 0 | 0 | 0 | 24 |
| Na_K_C | Na/K Tonani 1980 (Report!S) | 24 | 16.82 | 16.82 | 28.50 (M08) | 0 | 0 | 0 | 24 |
| Na_K_C | Na/K Nieva & Nieva 1987 (Report!T) | 24 | 20.75 | 20.75 | 35.81 (M08) | 0 | 0 | 0 | 24 |
| Na_K_C | Na/K Arnorsson 1983 (Report!U) | 24 | 0.89 | 1.65 | 14.36 (M08) | 0 | 12 | 11 | 1 |

### Bảng 5 (cả 24 mẫu có số)

| Cột của bài | Nhiệt kế bảng tính | n | chênh TB có dấu | |chênh| TB | |chênh| lớn nhất (mẫu) | khớp làm tròn | <1 | 1-5 | >5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NaKMg_Na_K_C | Na/K Fournier 1979 (Report!P) | 3 | -37.58 | 37.77 | 67.95 (M12) | 0 | 1 | 0 | 2 |
| NaKMg_Na_K_C | Na/K Truesdell 1976 (Report!Q) | 3 | -79.58 | 79.58 | 112.02 (M12) | 0 | 0 | 0 | 3 |
| NaKMg_Na_K_C | Na/K Giggenbach 1988 (Report!R) | 3 | -18.74 | 30.28 | 48.52 (M12) | 0 | 0 | 0 | 3 |
| NaKMg_Na_K_C | Na/K Tonani 1980 (Report!S) | 3 | -52.98 | 52.98 | 86.85 (M12) | 0 | 0 | 1 | 2 |
| NaKMg_Na_K_C | Na/K Nieva & Nieva 1987 (Report!T) | 3 | -49.33 | 49.33 | 79.47 (M12) | 0 | 0 | 0 | 3 |
| NaKMg_Na_K_C | Na/K Arnorsson 1983 (Report!U) | 3 | -69.01 | 69.01 | 100.95 (M12) | 0 | 0 | 0 | 3 |
| NaKMg_K_Mg_C | K/Mg Giggenbach 1986 (Report!V) | 24 | 17.58 | 19.59 | 50.41 (M04) | 0 | 1 | 4 | 19 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Fournier 1979) | 24 | 18.55 | 18.55 | 47.33 (M08) | 0 | 0 | 0 | 24 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Truesdell 1976) | 24 | -3.91 | 4.47 | 11.01 (M04) | 0 | 1 | 17 | 6 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Giggenbach 1988) | 24 | 28.57 | 28.57 | 66.75 (M08) | 0 | 0 | 0 | 24 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Tonani 1980) | 24 | 10.01 | 10.01 | 28.50 (M08) | 0 | 0 | 1 | 23 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Nieva & Nieva 1987) | 24 | 12.36 | 12.36 | 35.81 (M08) | 0 | 0 | 0 | 24 |
| average_geothermometer_C | trung bình(Quartz conductive, Chalcedony conductive, Na/K Arnorsson 1983) | 24 | 1.74 | 1.79 | 14.36 (M08) | 1 | 13 | 9 | 2 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Fournier 1979) | 24 | 17.48 | 17.48 | 47.33 (M08) | 0 | 0 | 0 | 24 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Truesdell 1976) | 24 | -4.99 | 5.28 | 11.01 (M04) | 0 | 2 | 15 | 7 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Giggenbach 1988) | 24 | 27.50 | 27.50 | 66.75 (M08) | 0 | 0 | 0 | 24 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Tonani 1980) | 24 | 8.93 | 8.93 | 28.50 (M08) | 0 | 0 | 12 | 12 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Nieva & Nieva 1987) | 24 | 11.28 | 11.28 | 35.81 (M08) | 0 | 0 | 2 | 22 |
| average_geothermometer_C | trung bình(Quartz adiabatic, Chalcedony conductive, Na/K Arnorsson 1983) | 24 | 0.67 | 1.46 | 14.36 (M08) | 2 | 14 | 9 | 1 |
| average_geothermometer_C | tham chiếu: trung bình các số in ở Bảng 3 (số của bài) | 24 | 0.44 | 0.45 | 6.63 (M13) | 21 | 22 | 1 | 1 |

Cột bài in khoảng (ví dụ '160-200'): số ô có nhiệt kế nằm trong khoảng.

| Cột của bài | Nhiệt kế bảng tính | số ô khoảng | trong khoảng |
| --- | --- | --- | --- |
| NaKMg_Na_K_C | Na/K Fournier 1979 (Report!P) | 21 | 6 |
| NaKMg_Na_K_C | Na/K Truesdell 1976 (Report!Q) | 21 | 0 |
| NaKMg_Na_K_C | Na/K Giggenbach 1988 (Report!R) | 21 | 19 |
| NaKMg_Na_K_C | Na/K Tonani 1980 (Report!S) | 21 | 2 |
| NaKMg_Na_K_C | Na/K Nieva & Nieva 1987 (Report!T) | 21 | 2 |
| NaKMg_Na_K_C | Na/K Arnorsson 1983 (Report!U) | 21 | 0 |

## Kiểm chéo LibreOffice

- Bản sao có dữ liệu Bảng 2: kiem-cheo-lo/ban-sao-co-du-lieu-bang2.xlsx (mẫu i ở hàng 8+i của Input). Đã tính lại: kiem-cheo-lo/da-tinh-lo/ban-sao-co-du-lieu-bang2.xlsx.
- So 920 ô: 920 khớp, 0 lệch. Chênh tuyệt đối lớn nhất giữa hai bản: 5.68e-13.

Từng ô: ket-qua/kiem-cheo-libreoffice.csv.

