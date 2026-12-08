# R5. Nhiệt lượng tích trữ ở Bang (bản 2)

Trạng thái: agent đã làm (bản 2). Một agent khác đã kiểm bản 2 (`kiem-tra.md`): số, phép tính và nguồn đúng; các điểm câu chữ nêu trong đó đã sửa, chưa kiểm lại. Bản 1 đã kiểm riêng (`kiem-tra-ban1.md`). Chưa có người kiểm (Thành phụ trách mô hình thể tích kiểm).

## Thay đổi so với bản 1

- Tìm thấy các đánh giá thể tích đã công bố riêng cho Bang trong cơ sở dữ liệu IGA (Stanford): Nguyen Tien Hung et al. 2008 (diện tích 0,76–2,28 km², chiều dày 600–800 m, nhiệt độ 138,1–214,0 °C, độ rỗng 3–7%, hệ số thu hồi 10–25%, nhiệt độ loại 25 °C), Nguyen Thac Cuong và Nguyen Tuan Anh 2008 (20–30 km², 800–1000 m, 22–63 MWe) và bài tổng quan 2020 (23,7 MWe). Hai đánh giá nêu chiều dày dùng 0,6–1,0 km, nhỏ hơn chiều dày 3–5 km của bản 1 từ 3,0 đến 8,3 lần (hai bài còn lại không nêu chiều dày). Bản 1 suy chiều dày bằng hiệu đáy và đỉnh tầng chứa trong bài Bang 2017; chiều dày đó phóng đại kết quả.
- Thêm **bộ đầu vào thứ hai** lấy nguyên từ Hung et al. 2008. Kết quả bản 2 chạy cả hai bộ và so với các số đã công bố.
- Thay T0 = 27,8 °C (số đọc bằng mắt từ Hình 8, trùng một số trong ví dụ Nevada của Garg & Combs) bằng T0 = 25 °C có nguồn (Hung et al. 2008: nhiệt độ môi trường trung bình năm ở Bang).
- Thêm công suất điện chỉ thị theo công thức E = Q·Rf·nc/(F·L) của Cuong & Anh 2008 với nc = 10% và F = 95%. Hiệu suất 10% là hằng số đơn giản, không phụ thuộc nhiệt độ; đây không phải tính từ exergy.

## Đầu vào và cách làm

- `input/thong-so.csv`: mỗi đầu vào có nguồn, trang và ghi chú; cột `loai` ghi rõ loại.
- `tinh.py`: Python 3 chuẩn, chạy bằng `python3 -I tinh.py`; sinh `ket-qua.md` và `ket-qua-monte-carlo.csv`. Hạt giống 20261114, 100000 lần.
- Phương trình: USGS Circular 790, phương trình 1 (trang PDF 26, tr. 20 của tạp chí).
- Nguồn đã tải về `data/` (xem `data/NGUON-TAI.md`); các bài của Hung et al. và Cuong & Anh nằm ở `results/nguon-tinh-the-tich/tai-ve/iga-vn/` (chưa chép vào `data/`).

## Chưa xác minh và giả định

- Chưa có người kiểm. Các điểm câu chữ do agent kiểm nêu đã sửa, chưa kiểm lại.
- Các tham số của Hung et al. (2008) do chính bài mô tả là tính từ địa chất, cấu trúc, địa hình và so sánh; không có số đo sâu ở Bang. Phép tính diện tích in trong bài ghi sai đơn vị và có lỗi gõ ở cận lớn nhất; các số 0,76, 1,14, 2,28 khớp khi hiểu là m².
- Bộ 2 bỏ nhiệt trong nước (chưa có entanpi nước có nguồn). Bộ 1 dùng ρc của Hoa Kỳ.
- Công suất điện chỉ thị không tái lập 4,129–13,678 MWe của Hung (bài tính theo phân bố xác suất và hệ số sử dụng 0,4, nhóm không có).
- Bốn đánh giá đã công bố cho Bang chênh nhau khoảng 21 lần (3 đến 63 MWe), tức khoảng 1,3 bậc độ lớn. Hung và Cuong & Anh khác nhau chủ yếu ở diện tích (0,76–2,28 km² so với 20–30 km²); nhiệt độ cơ sở 120 °C của Cuong & Anh làm kết quả của họ thấp đi theo chiều ngược lại.
- Công suất điện chỉ thị (nc = 10%) chủ dự án chưa xác nhận giữ.
- Một điểm (Bang), không phải tiềm năng của đới đứt gãy Trung Bộ. Kết quả chỉ là ước lượng nhiệt tích trữ và nhiệt thu hồi có điều kiện, không phải tiềm năng khai thác và không phải cận trên chặt.
