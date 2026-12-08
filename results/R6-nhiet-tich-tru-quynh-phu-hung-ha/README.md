# R6. Nhiệt lượng tích trữ ở tầng nước nóng nông Quỳnh Phụ – Hưng Hà (bồn sông Hồng)

Trạng thái: agent đã làm (bản 2). Bản 1 đã được một agent khác kiểm (`kiem-tra-ban1.md`, đạt, kèm điều kiện sửa chiều dày). Một agent khác đã kiểm bản 2 (`kiem-tra.md`, đạt, kèm điều kiện sửa nhẹ); các điểm đó đã sửa, chưa kiểm lại. Chưa có người kiểm (Thành kiểm). Phiên bản Python ghi trong `ket-qua.md`.

## Thay đổi so với bản 1

- Chiều dày h: bỏ cận trên 100 m (Hình 3 không ghi số, và mâu thuẫn với phần còn lại của bài); dùng 50 m (bài dùng để tính thể tích nước) đến 55 m (tầng qp dày nhất trên toàn đồng bằng, tr. 4).
- T0: thay hai giá trị giả định 20 và 25 °C bằng giá trị có nguồn: 15 °C (USGS Circular 790, giá trị của Hoa Kỳ), 23,4 °C (nhiệt độ trung bình năm vùng bồn Hà Nội, Doan et al. 2010) và 27 °C (nhiệt độ nước xả khi sưởi ao cá ở Thái Bình, Tran & Nguyen 2020).
- Kết quả ghi là ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện, không phải tiềm năng khai thác; ghi rõ số có nguồn và số của Hoa Kỳ.

Mở rộng của R5 sang vùng thứ hai của đề tài. Chỉ cho **sử dụng nhiệt trực tiếp**: nước 37–50 °C trong tầng Pleistocen, dưới ngưỡng 100 °C. Không tính điện.

## Điều tìm được và không tìm được cho bồn sông Hồng

- **Có nguồn cho tầng nước nóng nông** (Tran Trong Thang et al. 2020, WGC 2020+1, bài 11091): vùng nước 37–50 °C khoảng 25 km² (tr. 1, 9); tầng Pleistocen dày khoảng 50 m, độ rỗng khoảng 30%, thể tích nước nóng khoảng 375.000.000 m³ (tr. 9). Mã kiểm lại phép nhân: 25 km² × 50 m × 0,30 = 3,75 × 10⁸ m³, khớp.
- **Không có A và h cho tầng chứa sâu 140–148 °C** mà luận án nêu cho phát điện. Bài viết (tr. 10): độ sâu và thể tích của tầng chứa sâu "cần được đầu tư thăm dò"; mô hình khái niệm chỉ cho độ sâu có thể khoảng 2,5–3 km. Vì vậy không có cơ sở để tính công suất điện, và con số 13,1 MWe của bản thông tin luận án không truy được về một phép tính có A, h trong các tài liệu đã mở.
- **Số liệu cấp bồn** (Tran Trong Thang et al. 2018, 12th Asian Geothermal Symposium): khu nghiên cứu 2.800 km² (bồn sông Hồng trong đất liền), 19 giếng sâu tới 1.200 m (dự án than), độ dày trầm tích 4,7–5,4 km tại các giếng (Bảng 1), gradient 35,9 K/km, dòng nhiệt 118 mW/m², dẫn nhiệt 3,37 W/(m·K); tiềm năng EGS ở 3–7 km được nêu là 133.600 MWe. **Không dùng con số 133.600 MWe**: đây là tài nguyên EGS (đá nóng khô) ở 3–7 km, khác loại với thủy nhiệt nhiệt độ thấp của đề tài, và bài không tự nhất quán: trung bình cột "MWe/km³" của Bảng 2 là khoảng 50,2, không phải khoảng 47,7 (= 133.600 / 2.800; "47" có thể là cắt cụt của số này, vì 47 × 2.800 = 131.600); bài có 19 giếng ở Bảng 1 mà Bảng 2 chỉ có 18 hàng.

## Đầu vào và cách làm

- `input/thong-so.csv`: mỗi đầu vào có nguồn, trang và ghi chú.
- `tinh.py`: Python 3 chuẩn, chạy bằng `python3 -I tinh.py`; sinh `ket-qua.md` và `ket-qua-monte-carlo.csv`. Hạt giống 20261114.
- Phương pháp và hằng số như R5: USGS Circular 790 phương trình 1; ρc = 2,7 J/(cm³·°C), T0 = 15 °C (Circular 790, tr. 20).
- Nguồn đã tải về `data/` (xem `data/NGUON-TAI.md`, mục "Nguồn bổ sung cho bồn sông Hồng").

## Chưa xác minh và giả định

- Chưa có người kiểm. Các điểm câu chữ do agent kiểm nêu đã sửa, chưa kiểm lại.
- T0: ba kịch bản (15; 23,4; 27 °C), mỗi kịch bản có nguồn nhưng ý nghĩa khác nhau; chưa có nhiệt độ bề mặt đất đo trực tiếp cho đồng bằng sông Hồng. Với nước chỉ 37–50 °C, kết quả nhạy với T0.
- Tên các số trong ngoặc kép của bài WGC là bản dịch của nhóm, không phải câu gốc.
- Hệ số thu hồi 0,05–0,20 lấy từ đánh giá điện địa nhiệt; dùng cho nhiệt trực tiếp là mở rộng của nhóm.
- ρc của Hoa Kỳ (độ rỗng 15%); tầng qp có độ rỗng khoảng 30%.
- h = 50–55 m: khoảng hẹp; bất định thực của h có thể lớn hơn.
- Nước nóng được nạp liên tục từ đới nứt sâu, nên nhiệt "tích trữ" trong tầng nông không phải toàn bộ tiềm năng nhiệt dùng trực tiếp.
- Một vùng nhỏ (Quỳnh Phụ – Hưng Hà), không phải toàn bồn sông Hồng.
