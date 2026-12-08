# R7: các việc còn lại của kết quả 5 và 6 (sinh bởi tinh_r7.py)

Trạng thái: agent đã làm; một agent khác đã kiểm (`kiem-tra.md`, đạt có điều kiện); chưa có người trong nhóm kiểm. Phiên bản Python 3.11.9, iapws 1.5.5.

## A. Hệ số exergy của nước (IAPWS-IF97) và công suất điện chỉ thị của Bang

ε = [h − h0 − T0·(s − s0)] / (h − h0), nước lỏng bão hòa ở T_R so với nước lỏng bão hòa ở T0 (kJ/kg và kJ/(kg·K), iapws.IAPWS97). Hiệu suất điện chỉ thị = ν·ε với ν = 0,4 (hệ số sử dụng, USGS Circular 790; cũng dùng trong Hung et al. 2008). Cột "cp hằng số" là công thức 1 − T0·ln(T_R/T0)/(T_R − T0) để so.

| T_R (°C) | ε IAPWS, T0 = 15 | ε IAPWS, T0 = 25 | ε cp hằng số, T0 = 25 | ν·ε, T0 = 25 |
| --- | --- | --- | --- | --- |
| 138.1 | 0.1684 | 0.1533 | 0.1522 | 0.0613 |
| 150.0 | 0.1813 | 0.1663 | 0.1649 | 0.0665 |
| 167.0 | 0.1989 | 0.1842 | 0.1821 | 0.0737 |
| 176.0 | 0.2080 | 0.1934 | 0.1909 | 0.0773 |
| 185.0 | 0.2168 | 0.2023 | 0.1995 | 0.0809 |
| 200.0 | 0.2311 | 0.2169 | 0.2132 | 0.0867 |
| 214.0 | 0.2442 | 0.2300 | 0.2255 | 0.0920 |

Hằng số 10% của Cuong & Anh 2008 cao hơn ν·ε ở mọi T_R trong khoảng 138–214 °C (ν·ε từ 6,1% đến 9,2% ở T0 = 25 °C). Dùng ν·ε thì công suất điện chỉ thị thấp hơn hằng số 10%; mức giảm của P50 ghi ở dòng "Giảm" của bảng dưới (19,9% và 23,3% ở T0 = 25 °C; 14,1% và 17,4% ở T0 = 15 °C; bộ địa vật lý trước, bộ Hung sau). Pe tỉ lệ tuyến tính theo ν, nên các mức giảm này có điều kiện theo giả định ν = 0,4.

### Công suất điện chỉ thị của Bang: hằng số 10% và theo exergy (Monte Carlo, hạt giống 20261114, 100000 lần, T0 = 25 °C)

Cùng bộ đầu vào và cùng chuỗi số ngẫu nhiên như `R5`; chỉ thay hiệu suất. Công thức: công suất điện = công suất nhiệt trung bình × hiệu suất / F, F = 0,95, 30 năm.

| Bộ | Đại lượng | P10 | P50 | P90 |
| --- | --- | --- | --- | --- |
| 1 (T0 = 25 °C) | Công suất nhiệt TB (MWth) | 141.1 | 282.2 | 505.8 |
| 1 (T0 = 25 °C) | Điện chỉ thị, hằng số 10% (MWe) | 14.8 | 29.7 | 53.2 |
| 1 (T0 = 25 °C) | Điện chỉ thị, theo exergy ν·ε (MWe) | 11.8 | 23.8 | 43.1 |
| 1 (T0 = 25 °C) | Hiệu suất ν·ε | 0.075 | 0.080 | 0.085 |
| 1 (T0 = 25 °C) | Giảm của P50 so với hằng số 10% | | 19.9% | |
| 2 (T0 = 25 °C) | Công suất nhiệt TB (MWth) | 34.9 | 63.4 | 109.7 |
| 2 (T0 = 25 °C) | Điện chỉ thị, hằng số 10% (MWe) | 3.7 | 6.7 | 11.5 |
| 2 (T0 = 25 °C) | Điện chỉ thị, theo exergy ν·ε (MWe) | 2.6 | 5.1 | 9.5 |
| 2 (T0 = 25 °C) | Hiệu suất ν·ε | 0.065 | 0.077 | 0.089 |
| 2 (T0 = 25 °C) | Giảm của P50 so với hằng số 10% | | 23.3% | |
| 1 (T0 = 15 °C) | Công suất nhiệt TB (MWth) | 150.0 | 300.2 | 537.7 |
| 1 (T0 = 15 °C) | Điện chỉ thị, hằng số 10% (MWe) | 15.8 | 31.6 | 56.6 |
| 1 (T0 = 15 °C) | Điện chỉ thị, theo exergy ν·ε (MWe) | 13.5 | 27.2 | 49.0 |
| 1 (T0 = 15 °C) | Hiệu suất ν·ε | 0.081 | 0.086 | 0.091 |
| 1 (T0 = 15 °C) | Giảm của P50 so với hằng số 10% | | 14.1% | |
| 2 (T0 = 15 °C) | Công suất nhiệt TB (MWth) | 37.4 | 67.7 | 116.7 |
| 2 (T0 = 15 °C) | Điện chỉ thị, hằng số 10% (MWe) | 3.9 | 7.1 | 12.3 |
| 2 (T0 = 15 °C) | Điện chỉ thị, theo exergy ν·ε (MWe) | 3.1 | 5.9 | 10.8 |
| 2 (T0 = 15 °C) | Hiệu suất ν·ε | 0.071 | 0.083 | 0.095 |
| 2 (T0 = 15 °C) | Giảm của P50 so với hằng số 10% | | 17.4% | |

Giới hạn: ε tính cho nước lỏng bão hòa ở T_R (áp suất hồ chứa chưa biết; nước nén ở áp suất hồ chứa cho ε hơi khác); mọi nhiệt được coi là lấy ở nhiệt độ T_R rồi hạ về T0, nên ε này là cận trên của một chu trình thực. ν = 0,4 giữ nguyên theo USGS và Hung et al. Công suất điện vẫn là chỉ thị, chưa phải tiềm năng khai thác.

## B. Phép kiểm (b): tái lập đại lượng năng lượng của Hung et al. 2008 (4,129 MW ở "90% probable", 13,678 MW ở "50% probable")

Định nghĩa của bài (trang PDF 5): nhiệt dung và khối lượng riêng của đá 0,972 kJ/(kg·°C) và 2500 kg/m³, độ rỗng 3–7%, T_R 138,1–214,0 °C, diện tích 0,76–2,28 km² (trung bình 1,14), chiều dày 600–800 m, Rg 10–25%, nhiệt độ loại 25 °C, hệ số sử dụng 0,4, hệ số nhà máy 0,9, đời nhà máy 25 năm. Bài không ghi phân bố, không ghi cách đổi từ nhiệt sang điện và không ghi bao nhiêu lần chạy; ta thử hai cách đổi và hai phân bố diện tích.
Cách 1: điện = Rg · q_R · ν / (0,9 · 25 năm). Cách 2: như cách 1 nhưng nhân thêm ε IAPWS (T0 = 25 °C). "90% probable" được hiểu là xác suất vượt 90% (P10 của nhóm); "50% probable" là P50.

| Cách | Phân bố diện tích | P10 (MW) | P50 (MW) | Bài: P10 / P50 |
| --- | --- | --- | --- | --- |
| 1 | đều | 18.61 | 33.83 | 4,129 / 13,678 |
| 1 | tam giác (mode 1,14) | 18.70 | 31.38 | 4,129 / 13,678 |
| 2 | đều | 3.34 | 6.49 | 4,129 / 13,678 |
| 2 | tam giác (mode 1,14) | 3.33 | 6.01 | 4,129 / 13,678 |

Hai cận xác định (mọi đầu vào ở cận nhỏ nhất, rồi ở cận lớn nhất): cách 1 cho 6.6 và 114.4 MW; cách 2 cho 1.01 và 26.33 MW.

**Kết luận: không tái lập được số của Hung et al.** Cách 2 (có exergy) cho P10 thấp hơn 4,129 MW khoảng 19% và P50 thấp hơn 13,678 MW khoảng 2 lần; cách 1 (không exergy) cho số cao hơn 2,3 đến 4,5 lần. Bài gọi 4,129 MW là "minimum capacity" và 13,678 MW là "maximum capacity", kèm "90% probable" và "50% probable", và nói kết quả giống tính toán của J-Power năm 2006; bài không ghi phân bố, số lần chạy hay cách đổi nhiệt sang điện. Việc đọc hai số này là P10 và P50 chỉ là giả thuyết của nhóm, bài không xác nhận. Phép kiểm (b) cho kết quả 5 vì vậy **không tái lập được**; phần tái lập được là công thức của Cuong & Anh 2008 (22,0 và 61,9 MWe so với 22 và 63 đã công bố, do người kiểm ở R5 tính).

## C. Phép kiểm (c)

Kiểm tra từng mục (đạt khi điều kiện đúng). Các mục thứ nguyên và giới hạn giải tích là hằng đẳng: chúng cho thấy mã không đổi nghĩa chứ không phải kiểm độc lập. Mục dẫn nhiệt dùng Ts = 27,8 °C của R4 (đọc từ Hình 8), chỉ để kiểm công thức z = (T_R − Ts)/G. Ts ở đây là nhiệt độ mặt của phép kiểm R4, không phải T0_kb_b = 25 °C dùng trong R5; hai đại lượng không thay thế nhau và lựa chọn này không ảnh hưởng kết quả R7.

| Mục | Kết quả | Chi tiết |
| --- | --- | --- |
| ρc 2,7 J/(cm³·°C) = 2,7e6 J/(m³·K) | đạt |  |
| q_R theo m và theo cm trùng nhau | đạt | 6.1560e+17 J |
| 1 MW·năm: Rg·q_R/(t·s/năm) có đơn vị W | đạt | 10.5627 MW cho Rg·q_R = 1e16 J (1 năm = 365,25 ngày) |
| Bộ 2: 2500 kg/m³ × 0,972 kJ/(kg·K) = 2,43 J/(cm³·°C) | đạt |  |
| q_R = 0 khi A = 0 | đạt |  |
| q_R = 0 khi h = 0 | đạt |  |
| q_R = 0 khi T_R = T0 | đạt |  |
| q_R tuyến tính theo A (nhân đôi A thì nhân đôi q_R) | đạt |  |
| ε = 0 khi T_R = T0 | đạt |  |
| ε tăng theo T_R | đạt |  |
| ε IAPWS gần ε cp hằng số (≤ 0,02) ở 138–214 °C | đạt | lệch lớn nhất 0.0046 |
| Dẫn nhiệt một chiều ổn định: T(z) = Ts + G·z tuyến tính; z(167) và z(200) khớp R4 (3,40 và 4,20 km) | đạt | z = 3395 m và 4200 m |
| q = k·G: 2,04 W/(m·K) × 0,041 K/m = 83,6 mW/m² | đạt |  |
| R6: 25 km² × 50 m × 0,30 = 3,75e8 m³ | đạt |  |

Hội tụ Monte Carlo (công suất nhiệt trung bình, MWth; cùng hạt giống, tăng số lần chạy). Tiêu chí của đề cương: P10, P50, P90 đổi dưới 1% khi tăng số lần chạy. Vì dùng cùng hạt giống, các mẫu của N nhỏ nằm trong mẫu của N lớn; bảng cho thấy độ ổn định của phân vị, không phải sai số lấy mẫu độc lập.

| Trường hợp | N | P10 | P50 | P90 | thay đổi lớn nhất so với N trước (%) |
| --- | --- | --- | --- | --- | --- |
| R5 bộ 1, T0 25 | 25000 | 141.86 | 282.99 | 506.62 | - |
| R5 bộ 1, T0 25 | 50000 | 141.60 | 283.32 | 507.14 | 0.18 |
| R5 bộ 1, T0 25 | 100000 | 141.06 | 282.25 | 505.82 | 0.38 |
| R5 bộ 1, T0 25 | 200000 | 141.12 | 281.81 | 506.16 | 0.16 |
| R5 bộ 2, T0 25 | 25000 | 34.65 | 63.37 | 109.99 | - |
| R5 bộ 2, T0 25 | 50000 | 34.85 | 63.63 | 109.51 | 0.58 |
| R5 bộ 2, T0 25 | 100000 | 34.89 | 63.44 | 109.72 | 0.29 |
| R5 bộ 2, T0 25 | 200000 | 34.80 | 63.52 | 109.67 | 0.26 |
| R6, T0 15 | 25000 | 6.90 | 13.13 | 20.29 | - |
| R6, T0 15 | 50000 | 6.87 | 13.14 | 20.27 | 0.41 |
| R6, T0 15 | 100000 | 6.85 | 13.13 | 20.27 | 0.25 |
| R6, T0 15 | 200000 | 6.82 | 13.10 | 20.28 | 0.42 |
| R6, T0 23,4 | 25000 | 4.76 | 9.10 | 14.79 | - |
| R6, T0 23,4 | 50000 | 4.75 | 9.08 | 14.77 | 0.40 |
| R6, T0 23,4 | 100000 | 4.73 | 9.08 | 14.77 | 0.28 |
| R6, T0 23,4 | 200000 | 4.71 | 9.07 | 14.77 | 0.41 |
| R6, T0 27 | 25000 | 3.80 | 7.32 | 12.49 | - |
| R6, T0 27 | 50000 | 3.78 | 7.31 | 12.46 | 0.39 |
| R6, T0 27 | 100000 | 3.77 | 7.31 | 12.45 | 0.22 |
| R6, T0 27 | 200000 | 3.76 | 7.30 | 12.46 | 0.36 |

Hội tụ từ N = 50000 lên 100000 và 100000 lên 200000 dưới 1%: **có**.
Tổng vùng bằng tổng cả nước: chưa áp dụng, vì đề tài chưa cộng nhiều vùng (chỉ một điểm Bang và một vùng Quỳnh Phụ – Hưng Hà).

## D. Phép kiểm (d): so với tổng cấp đã công bố

Không làm được. Đề cương yêu cầu "chỉ khi định nghĩa hoàn toàn giống nhau". Các số công bố gần nhất khác định nghĩa: 23,7 MWe của Tran & Nguyen 2020 dùng phương pháp Muffler & Cataldi 1978 và không nêu diện tích hay chiều dày; 13,1 MWe của luận án cho tầng chứa sâu ở bồn sông Hồng không truy được về phép tính; Quỳnh Phụ – Hưng Hà nông không có tổng cấp công bố cho nhiệt tích trữ. Vì vậy (d) ghi "chưa áp dụng được" cho cả kết quả 5 và 6, không ghi "đạt".

## E. Phép kiểm (e): công suất nhiệt mô hình so với lưu lượng nhiệt tự nhiên ṁ·(h(T_sp) − h(T0))

Bang: lưu lượng 50 l/s (Hung et al. 2008, trang PDF 3) hoặc 40 l/s (Tran Anh Vu et al. 2017, tr. 289); nhiệt độ lớn nhất ghi được 105 °C (lỗ khoan 24 m, Hung et al.; Võ Công Nghiệp 2011 cũng ghi 105 °C). Chưa có nhiệt độ nước phun tự nhiên ở bề mặt, nên 105 °C là cận trên của T_sp và lưu lượng nhiệt tính ra là cận trên. 1 l/s lấy bằng ρ(T_sp) kg/s theo IAPWS.

| ṁ (l/s) | T_sp (°C) | T0 (°C) | Lưu lượng nhiệt tự nhiên (MWth) | Mô hình bộ 2 P10 / P50 / P90 (MWth, T0 25) | Tỉ số P50 / tự nhiên | Bộ 1 P50 (MWth) | Tỉ số bộ 1 P50 / tự nhiên |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 40 | 105 | 15 | 14.4 | 34.9 / 63.4 / 109.7 | 4.4 | 282.2 | 19.6 |
| 40 | 105 | 25 | 12.8 | 34.9 / 63.4 / 109.7 | 5.0 | 282.2 | 22.0 |
| 50 | 105 | 15 | 18.0 | 34.9 / 63.4 / 109.7 | 3.5 | 282.2 | 15.7 |
| 50 | 105 | 25 | 16.0 | 34.9 / 63.4 / 109.7 | 4.0 | 282.2 | 17.6 |

Quỳnh Phụ – Hưng Hà: nước nóng lấy từ giếng, không có suối tự nhiên đo được; (e) theo định nghĩa không áp dụng. Đối chiếu gần nhất là mức sử dụng thực tế khoảng 0,53 MWt (sưởi ao cá ở Thái Bình, nước vào 41 °C, ra 27 °C; Tran & Nguyen 2020): P50 của mô hình 9,1 MWth ở T0 = 23,4 °C lớn gấp khoảng 17 lần. Đây là so với mức dùng, không phải lưu lượng tự nhiên.

## F. Tầng chứa sâu của bồn sông Hồng: không có A và h; tính ngược thể tích cần có

Không có nguồn cho diện tích hay chiều dày (Tran Trong Thang et al. 2020, tr. 10: cần thăm dò). Vì vậy **không có kết quả cho tầng này**. Bảng dưới chỉ trả lời câu hỏi ngược: thể tích tầng chứa (ρc = 2,7 J/(cm³·°C)) cần có để công suất điện chỉ thị đạt 13,1 MWe, con số của bản thông tin luận án, với hiệu suất ν·ε theo IAPWS (T0 = 23,4 °C, F = 0,95, 30 năm). T_R lấy 140 và 148 °C (khoảng nêu cho tầng sâu ở Thái Bình, Tran & Nguyen 2020); đây là điều kiện đầu vào giả định, không phải đo.

| T_R (°C) | ε (T0 = 23,4) | ν·ε | Rg | Thể tích cần (km³) | Diện tích cần nếu h = 200 m (km²) | nếu h = 500 m | nếu h = 1000 m |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 140 | 0.1578 | 0.0631 | 0.05 | 11.9 | 59.3 | 23.7 | 11.9 |
| 140 | 0.1578 | 0.0631 | 0.20 | 3.0 | 14.8 | 5.9 | 3.0 |
| 148 | 0.1666 | 0.0666 | 0.05 | 10.5 | 52.6 | 21.0 | 10.5 |
| 148 | 0.1666 | 0.0666 | 0.20 | 2.6 | 13.1 | 5.3 | 2.6 |

Ghi chú: các diện tích trong bảng là diện tích cần để cho đúng 13,1 MWe, không phải ước lượng diện tích thật. Để so, vùng nước 37–50 °C của tầng nông rộng 25 km² (WGC 2020+1, tr. 1, 9).
