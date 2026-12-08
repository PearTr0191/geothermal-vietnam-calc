# R5 (bản 2): nhiệt lượng tích trữ ở Bang, hai bộ đầu vào (sinh bởi tinh.py)

Trạng thái: agent đã làm (bản 2). Một agent khác đã kiểm bản 2 (`kiem-tra.md`): số, phép tính và nguồn đúng; các điểm câu chữ nêu trong đó đã sửa ở bản này, chưa kiểm lại. Chưa có người kiểm. Bản 1 đã kiểm riêng (`kiem-tra-ban1.md`).

Kết quả chỉ là **ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện** của khối các nguồn mô tả, chưa phải tiềm năng khai thác, và không phải cận trên chặt (đã nhân hệ số thu hồi; một đánh giá đã công bố cho kết quả cao hơn). Một điểm duy nhất (Bang).

Phương pháp: USGS Circular 790, phương trình 1: q_R = ρc · V · (T_R − T0). Nhiệt thu hồi = Rg · q_R. Công suất nhiệt trung bình = Rg · q_R / 30 năm. **Công suất điện chỉ thị** = công suất nhiệt trung bình × nc / F, với nc = 10% và F = 95% (công thức E = Q·Rf·nc/(F·L) của Cuong & Anh 2008). nc là hằng số đơn giản "thường lấy 10% cho hệ nước nóng", không phụ thuộc nhiệt độ và không phải hiệu suất chu trình nhị phân tính từ exergy.

## Hai bộ đầu vào

| Đại lượng | Bộ 1: địa vật lý và độ sâu (bản 1) | Bộ 2: đánh giá thể tích đã công bố (Hung et al. 2008) |
| --- | --- | --- |
| Diện tích A (km²) | 0.75 – 1.95 (1,5 km × 0,5–1,3 km) | 0.76 – 2.28 |
| Chiều dày h | 3.0 – 5.0 km (đáy − đỉnh: 6–7 trừ 2–3 km) | 600 – 800 m |
| Nhiệt độ tầng chứa T_R (°C) | 167 – 200 | 138.1 – 214 |
| Nhiệt dung | ρc = 2.7 J/(cm³·°C), đá cộng nước (Hoa Kỳ) | ρ_r·C_r = 2.43 J/(cm³·°C) của đá đặc, nhân (1 − φ), φ = 0.03–0.07; bỏ nước |
| Hệ số thu hồi Rg | 0.05 – 0.2 (quyết định của nhóm) | 0.1 – 0.25 (bài nêu) |

## Các tổ hợp cận

"Nhỏ nhất" dùng mọi đầu vào ở cận nhỏ nhất, "lớn nhất" dùng mọi đầu vào ở cận lớn nhất. Hai cột chỉ cho biết bề rộng của khoảng đầu vào, không phải khoảng tin cậy.

| Bộ | Kịch bản T0 | Đại lượng | Nhỏ nhất | Lớn nhất |
| --- | --- | --- | --- | --- |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R (J) | 9.234e+17 | 4.870e+18 |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 48.8 | 1028.8 |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất điện chỉ thị (MWe) | 5.1 | 108.3 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R (J) | 1.269e+17 | 8.556e+17 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 13.4 | 225.9 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất điện chỉ thị (MWe) | 1.4 | 23.8 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | q_R (J) | 8.626e+17 | 4.607e+18 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất nhiệt trung bình (MWth) | 45.6 | 973.2 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất điện chỉ thị (MWe) | 4.8 | 102.4 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | q_R (J) | 1.166e+17 | 8.126e+17 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất nhiệt trung bình (MWth) | 12.3 | 214.6 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất điện chỉ thị (MWe) | 1.3 | 22.6 |

## Monte Carlo (phân bố đều giữa hai cận, các đại lượng độc lập)

Hạt giống 20261114, 100000 lần chạy, mô-đun `random` của Python. Bộ 2: diện tích, chiều dày, nhiệt độ, độ rỗng, Rg đều lấy đều giữa hai cận (bài Hung cho diện tích nhỏ nhất, trung bình, lớn nhất là 0,76, 1,14, 2,28 km²; phân bố đều bỏ qua việc trung bình lệch về phía nhỏ). Bộ 1: chiều dài đới và khối lượng riêng cố định; chiều dài 1,5 km không đổi.

| Bộ | Kịch bản T0 | Đại lượng | P10 | P50 | P90 |
| --- | --- | --- | --- | --- | --- |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R (J) | 1.558e+18 | 2.427e+18 | 3.413e+18 |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Nhiệt thu hồi trong 30 năm (J) | 1.420e+17 | 2.842e+17 | 5.090e+17 |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 150.0 | 300.2 | 537.7 |
| 1 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất điện chỉ thị (MWe) | 15.8 | 31.6 | 56.6 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R (J) | 2.282e+17 | 3.853e+17 | 5.791e+17 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Nhiệt thu hồi trong 30 năm (J) | 3.539e+16 | 6.413e+16 | 1.105e+17 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 37.4 | 67.7 | 116.7 |
| 2 | T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất điện chỉ thị (MWe) | 3.9 | 7.1 | 12.3 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | q_R (J) | 1.464e+18 | 2.283e+18 | 3.213e+18 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Nhiệt thu hồi trong 30 năm (J) | 1.335e+17 | 2.672e+17 | 4.789e+17 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất nhiệt trung bình (MWth) | 141.1 | 282.2 | 505.8 |
| 1 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất điện chỉ thị (MWe) | 14.8 | 29.7 | 53.2 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | q_R (J) | 2.130e+17 | 3.606e+17 | 5.460e+17 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Nhiệt thu hồi trong 30 năm (J) | 3.303e+16 | 6.006e+16 | 1.039e+17 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất nhiệt trung bình (MWth) | 34.9 | 63.4 | 109.7 |
| 2 | T0 = 25 °C (nhiệt độ môi trường trung bình năm mà Hung et al. 2008 dùng làm nhiệt độ loại) | Công suất điện chỉ thị (MWe) | 3.7 | 6.7 | 11.5 |

## So với các đánh giá đã công bố cho Bang

Các số dưới đây là số của tác giả các bài, không phải kết quả của nhóm. Chúng khác nhau khoảng 21 lần (63 so với 3 MWe), tức khoảng 1,3 bậc độ lớn.

| Nguồn | Diện tích | Chiều dày | T_R | Công suất điện |
| --- | --- | --- | --- | --- |
| Tran Anh Vu et al. 2017 (tr. 298) | không nêu | không nêu | 167–200 °C | 3–4 MWe (đồ thị theo nhiệt độ và lưu lượng 40 l/s) |
| Nguyen Tien Hung et al. 2008 (trang PDF 1, 5) | 0,76–2,28 km² | 600–800 m | 138,1–214,0 °C | 4,129 MWe (90% xác suất) – 13,678 MWe (50% xác suất) |
| Nguyen Thac Cuong, Nguyen Tuan Anh 2008 (trang PDF 3–4) | 20–30 km² (từ địa chấn dầu khí 1985) | 800–1000 m | 140–150 °C | 22–63 MWe (nhiệt độ cơ sở 120 °C, nhiệt độ tiêm trở lại) |
| Tran Trong Thang, Nguyen Thac Cuong 2020 (WGC 2020+1, Bảng 3, trang PDF 6) | không nêu | không nêu | 214 °C | 23,7 MWe (phương pháp Muffler & Cataldi 1978) |

Tran Anh Vu et al. 2017 và Hung et al. 2008 cho 3–14 MWe; Cuong & Anh 2008 và bài tổng quan 2020 cho 22–63 MWe. Hung và Cuong & Anh khác nhau chủ yếu ở diện tích (0,76–2,28 km² so với 20–30 km²); nhiệt độ cơ sở 120 °C của Cuong & Anh (nhiệt độ tiêm trở lại) làm kết quả của họ thấp đi theo chiều ngược lại, khoảng 4–6 lần so với dùng nhiệt độ môi trường.

Đặt cạnh nhau (T0 = 25 °C, Monte Carlo). Hung et al. nêu 4,129 MWe với "90% xác suất" và 13,678 MWe với "50% xác suất"; theo cách hiểu thông thường (xác suất vượt) hai số này tương ứng P10 và P50 của nhóm. Công suất điện chỉ thị của bộ 2 có P10 = 3.7, P50 = 6.7, P90 = 11.5 MWe: P10 gần số của Hung, P50 thấp hơn số của Hung khoảng 2 lần, và khoảng này cùng bậc với 3–4 MWe của Tran Anh Vu 2017. Bộ 1 có P10–P50–P90 là 14.8 / 29.7 / 53.2 MWe, gần khoảng 22–63 MWe của Cuong & Anh 2008; sự gần này có phần do triệt tiêu ngẫu nhiên (thể tích nhỏ hơn bù cho ΔT lớn hơn của Cuong & Anh, vốn dùng nhiệt độ cơ sở 120 °C). Đây là so bậc độ lớn, không phải tái lập: nhóm không có cùng bộ giả định, cùng phân bố xác suất hay cùng hiệu suất chuyển đổi.

## Giới hạn

- Bộ 1: chiều dày 3–5 km là hiệu của đáy (6–7 km) và đỉnh (2–3 km) tầng chứa trong bài Bang 2017; bài không ghi chiều dày. Hai đánh giá thể tích đã công bố nêu chiều dày (Hung 2008: 600–800 m; Cuong & Anh 2008: 800–1000 m); chiều dày đó nhỏ hơn 3–5 km của bộ 1 từ 3,0 đến 8,3 lần. Hai bài còn lại (Tran Anh Vu 2017, bài tổng quan 2020) không nêu chiều dày. Kết quả của bộ 1 vì vậy nên coi là lỏng; bộ 2 gần với thực hành đã công bố hơn. Gán một T_R cho cả cột dày 3–5 km cũng là đơn giản hóa.
- Bộ 2: các tham số của Hung et al. (2008) được chính bài mô tả là tính từ địa chất, cấu trúc, địa hình và so sánh với các nguồn khác ở Việt Nam, vì ở Bang chưa có số liệu địa vật lý sâu hay giếng sâu; không phải số đo. Phép tính diện tích in trong bài ghi sai đơn vị và có lỗi gõ ở cận lớn nhất; các số 0,76, 1,14, 2,28 khớp khi hiểu kết quả là m².
- Bộ 2 bỏ nhiệt trong nước vì chưa có entanpi hay nhiệt dung nước có nguồn trong tài liệu của nhóm. Người kiểm ước số hạng này khoảng 5–13% số hạng đá (bằng nhiệt dung nước chưa có nguồn trong tài liệu của nhóm); bỏ nó làm kết quả thấp đi. Bộ 1 dùng ρc của Hoa Kỳ (đá 2,5 J/(cm³·°C), độ rỗng 15%).
- Bài Hung ghi hệ số sử dụng 0,4 (USGS 1979), hệ số nhà máy 0,9 và đời nhà máy 25 năm; nhóm dùng nc = 10%, F = 95% và 30 năm theo Cuong & Anh 2008 và quyết định đã chốt. Công suất điện chỉ thị vì vậy không tái lập được 4,129–13,678 MWe của Hung: bài này tính theo phân bố xác suất (90% và 50%) mà nhóm không có.
- nc = 10% là hằng số, không phụ thuộc nhiệt độ; chu trình nhị phân thực tế phụ thuộc nhiệt độ tầng chứa và nhiệt độ ngưng tụ. Công suất điện chỉ là bậc độ lớn.
- T0: 15 °C là giá trị của Hoa Kỳ (USGS Circular 790); 25 °C là nhiệt độ môi trường trung bình năm mà Hung et al. (2008) dùng làm nhiệt độ loại. Việc chọn nhiệt độ cơ sở (15, 25 hay 120 °C như Cuong & Anh) đổi kết quả nhiều hơn người đọc thường nghĩ: chênh lệch giữa T0 = 15 và 25 °C là vài phần trăm với T_R cao, còn dùng 120 °C làm giảm kết quả theo bậc độ lớn.
- Một điểm duy nhất (Bang), không phải tiềm năng của đới đứt gãy Trung Bộ.
- Công suất điện chỉ thị dùng nc = 10% theo Cuong & Anh 2008; chủ dự án chưa xác nhận việc giữ cột này (xem `CLAUDE.md`, ghi chú quyết định).
