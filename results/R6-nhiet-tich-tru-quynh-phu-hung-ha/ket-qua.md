# R6 (bản 2): nhiệt lượng tích trữ ở tầng nước nóng nông Quỳnh Phụ – Hưng Hà (sinh bởi tinh.py)

Trạng thái: agent đã làm (bản 2). Một agent khác đã kiểm bản 2 (`kiem-tra.md`, đạt, kèm điều kiện sửa nhẹ): các điểm đó đã sửa ở bản này, chưa kiểm lại. Bản 1 đã kiểm riêng (`kiem-tra-ban1.md`). Chưa có người kiểm.

Kết quả chỉ là **ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện** của tầng nước nóng nông, dùng cho nhiệt trực tiếp; chỉ đúng trong khoảng đầu vào đã chọn, không phải tiềm năng khai thác và không phải cận trên chặt (chiều dày 100 m bị bỏ, ρc là giá trị cho độ rỗng 15%%, tầng này khoảng 30%%). Nước 37–50 °C, dưới ngưỡng 100 °C của đề tài. **Không tính công suất điện.** Đây không phải tầng chứa sâu mà luận án Trần Trọng Thắng nêu cho phát điện: bài WGC 2020+1 (tr. 10) viết, theo bản dịch của nhóm, rằng độ sâu và thể tích của tầng chứa sâu cần được thăm dò, tức chưa có diện tích hay chiều dày cho tầng đó. Bài nêu nhiệt độ tầng chứa sâu khoảng 140 °C (tr. 10); bản thông tin luận án nêu 148 °C.

Phiên bản Python: 3.11.9. Không có yếu tố ngẫu nhiên ngoài hạt giống cố định.

## Kiểm lại thể tích nước nóng bài nêu

A × h × độ rỗng = 25 km² × 50 m × 0.30 = 3.750e+08 m³; bài nêu 3.750e+08 m³. Khớp.

## Đầu vào

| Đại lượng | Nhỏ nhất | Lớn nhất | Nguồn | Loại |
| --- | --- | --- | --- | --- |
| Diện tích A (km²) | 25 | 25 | WGC 2020+1 bài 11091, tr. 1 và 9 | có nguồn |
| Chiều dày h (m) | 50 | 55 | tr. 9 (50 m); tr. 4 (tầng qp toàn đồng bằng dày 0,6–55 m) | có nguồn; 55 m là tối đa của cả đồng bằng, không phải của khu nghiên cứu |
| Nhiệt độ T_R (°C) | 37 | 50 | tr. 9 | có nguồn |
| ρc (J/(cm³·°C)) | 2.7 | 2.7 | USGS Circular 790 tr. 20 | giá trị của Hoa Kỳ (độ rỗng 15%); tầng qp có độ rỗng khoảng 30% |
| T0 (°C) | 15; 23,4; 27 | | Circular 790; Doan et al. 2010; Tran & Nguyen 2020 | ba kịch bản đều có nguồn, ba nghĩa khác nhau (xem trên) |
| Rg | 0.05 | 0.2 | quyết định đã chốt | lựa chọn của nhóm, mở rộng từ đánh giá điện địa nhiệt |

## Các tổ hợp cận

"Nhỏ nhất" dùng h, T_R, Rg đều nhỏ nhất; "lớn nhất" dùng đều lớn nhất. Hai cột chỉ cho biết bề rộng khoảng đầu vào, không phải khoảng tin cậy hay cận thực của đại lượng vật lý.

| Kịch bản T0 | Đại lượng | Nhỏ nhất | Lớn nhất |
| --- | --- | --- | --- |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R, nhiệt lượng tích trữ (J) | 7.425e+16 | 1.299e+17 |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Nhiệt thu hồi trong 30 năm (J) | 3.712e+15 | 2.599e+16 |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 3.9 | 27.4 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | q_R, nhiệt lượng tích trữ (J) | 4.590e+16 | 9.875e+16 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | Nhiệt thu hồi trong 30 năm (J) | 2.295e+15 | 1.975e+16 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | Công suất nhiệt trung bình (MWth) | 2.4 | 20.9 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | q_R, nhiệt lượng tích trữ (J) | 3.375e+16 | 8.539e+16 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | Nhiệt thu hồi trong 30 năm (J) | 1.688e+15 | 1.708e+16 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | Công suất nhiệt trung bình (MWth) | 1.8 | 18.0 |

## Monte Carlo (phân bố đều giữa hai cận, các đại lượng độc lập)

Hạt giống 20261114, 100000 lần chạy, mô-đun `random` của Python. A và ρc cố định; h (50–55 m), T_R và Rg lấy đều giữa hai cận. Phân bố đều là lựa chọn đơn giản vì bài chỉ nêu hai số, không nêu giá trị thường gặp.

| Kịch bản T0 | Đại lượng | P10 | P50 | P90 |
| --- | --- | --- | --- | --- |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | q_R (J) | 8.259e+16 | 1.009e+17 | 1.194e+17 |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Nhiệt thu hồi trong 30 năm (J) | 6.485e+15 | 1.243e+16 | 1.919e+16 |
| T0 = 15 °C (USGS Circular 790; giá trị của Hoa Kỳ) | Công suất nhiệt trung bình (MWth) | 6.9 | 13.1 | 20.3 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | q_R (J) | 5.282e+16 | 7.115e+16 | 8.961e+16 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | Nhiệt thu hồi trong 30 năm (J) | 4.480e+15 | 8.598e+15 | 1.398e+16 |
| T0 = 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) | Công suất nhiệt trung bình (MWth) | 4.7 | 9.1 | 14.8 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | q_R (J) | 4.007e+16 | 5.840e+16 | 7.688e+16 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | Nhiệt thu hồi trong 30 năm (J) | 3.573e+15 | 6.916e+15 | 1.179e+16 |
| T0 = 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020) | Công suất nhiệt trung bình (MWth) | 3.8 | 7.3 | 12.5 |

## Giới hạn

- Chỉ cho tầng nước nóng nông (Pleistocen) dùng trực tiếp. Tầng chứa sâu chưa có diện tích hay chiều dày; vì vậy không có cơ sở tính công suất điện hay xác nhận con số 13,1 MWe trong bản thông tin luận án.
- A = 25 km² là vùng nước 37–50 °C suy từ các giếng dân dụng. Chiều dày 50–55 m: 50 m là số bài dùng cho thể tích nước nóng; 55 m là tối đa của tầng qp trên toàn đồng bằng. Hình 3 của bài (tr. 4) không ghi số chiều dày; đoạn bài viết qp dày tới 100 m (tr. 8) mâu thuẫn với phần còn lại nên không dùng. Khoảng 50–55 m rất hẹp, nên bất định của h thực có thể lớn hơn nhiều so với khoảng này.
- ρc 2,7 J/(cm³·°C) là giá trị của Hoa Kỳ (độ rỗng 15%); tầng qp có độ rỗng khoảng 30%.
- T0 có ba kịch bản vì chưa có nhiệt độ bề mặt trung bình đo trực tiếp cho đồng bằng sông Hồng: 15 °C là giá trị của Hoa Kỳ; 23,4 °C là nhiệt độ trung bình năm của vùng bồn Hà Nội; 27 °C là nhiệt độ nước xả khi sưởi ao cá. Kết quả giảm khi T0 tăng vì nước chỉ nóng hơn nền vài chục độ.
- Hệ số thu hồi 0,05–0,20 lấy từ đánh giá điện địa nhiệt; dùng cho nhiệt trực tiếp ở tầng nước nóng nông là mở rộng của nhóm, chưa có nguồn riêng. Nước nóng được nạp liên tục từ đới nứt sâu qua đứt gãy Vĩnh Ninh (tr. 9–10), nên nhiệt "tích trữ" trong tầng nông không phải toàn bộ nhiệt dùng trực tiếp được.
- Một vùng nhỏ (Quỳnh Phụ – Hưng Hà), không phải toàn bồn sông Hồng.

## Hệ quả của chiều dày 100 m (không dùng)

Nếu dùng h = 100 m (bài có nêu ở tr. 8), công suất nhiệt trung bình ở tổ hợp cận lớn nhất tăng từ 27.4 / 20.9 / 18.0 MWth lên 49.9 / 37.9 / 32.8 MWth (theo ba T0: 15; 23,4; 27 °C), tức gần gấp đôi.

## Lưu ý về con số 13,1

Một số trong bảng trên có chữ số trùng 13,1 (ví dụ P50 của công suất nhiệt trung bình ở T0 = 15 °C). Số này là nhiệt (MWth) của tầng nước nóng nông, tính bằng phương pháp thể tích; 13,1 MWe trong bản thông tin luận án là công suất điện của tầng chứa sâu. Hai đại lượng khác loại, và trùng chữ số chỉ là ngẫu nhiên.
