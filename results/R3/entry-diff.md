# R3 bước 1: so hai lần nhập Bảng 2, 3, 5

Nguồn: `data/unu-gtp-1996-17.pdf` (UNU-GTP Reports 1996, Number 17, Tran Trong Thang). Bảng 2 ở trang PDF 5 (trang báo cáo 403), Bảng 3 ở trang PDF 6, Bảng 5 ở trang PDF 15.

## Cách làm

- Hai agent nhập độc lập từ ảnh trang render 300 dpi (chỗ khó phóng lên 600 dpi), không dùng lớp chữ OCR của bản quét. Không agent nào xem tệp của agent kia.
- `so-nhap.py` so từng ô theo vị trí và ghi ra `so-nhap.md`.

## Kết quả so

| Bảng | Số ô so | Số ô lệch |
| --- | --- | --- |
| Bảng 2 | 504 | 0 |
| Bảng 3 | 192 | 0 |
| Bảng 5 | 168 | 0 |

Không có ô lệch nên không phải phân xử ô nào. Tên cột khác nhau ở cách viết hoa, không khác về nội dung.

## Ô được đánh dấu khó đọc, đã xem lại trên ảnh trang 5

| Mẫu | Cột | Hai lần nhập | Xem lại | Giữ |
| --- | --- | --- | --- | --- |
| M17 | pH | 6.2 (cả A và B) | Có một nét gạch chạm vào đường kẻ ô bên trái. pH không thể âm, nên đây là vết của bản quét. | 6.2 |
| M17 | Surf. temp. | 61 (cả A và B) | Chữ số "1" in méo nhưng đọc được. | 61 |

## Chỗ bảng in khác thường (chép nguyên, không sửa)

- Bảng 2 có 7 mẫu không có SiO2: M01, M03, M04, M05, M06, M08, M12. Các ô này để trống, không điền thay.
- Bảng 2, hàng 16 in mã mẫu là "M!8". Bảng 3 và Bảng 5 in "M18".
- Bảng 3, hàng 24 in "M56". Bảng 2 và Bảng 5 in "M53".
- Bảng 2, mẫu M31 in dấu phẩy thập phân ở các cột Mg, Al, Li, Fe ("0,69", "0,033", "0,071", "0,05").
- Bảng 2, mẫu M53 không có nhiệt độ bề mặt, lưu lượng, Al, Pb, As, B, CO3.
- Bảng 2, mẫu M01: TDS in 1401, trong khi tổng các thành phần có số trong cùng hàng là 397,4 mg/kg (tính bằng một dòng Python trên `nhap-A/bang2.csv`). Có thể là lỗi in. Giữ nguyên 1401 trong CSV. Bước tính cân bằng điện tích không dùng TDS nên số này không ảnh hưởng bước 2.

## Trạng thái

Hai lần nhập đã khớp. Đây là kiểm của agent; Quý vẫn phải tự đối chiếu CSV với trang 403 của báo cáo.
