# Registry v2 — mã/dữ liệu §2.5 (IMPLEMENTATION-PLAN.md)

Mục đích: sinh bảng `registry.csv` (long format) trích số thực từ các tệp kết quả CSV có sẵn theo `IMPLEMENTATION-PLAN.md §2.5`. Mỗi dòng registry trỏ chính xác về một ô nguồn (tệp + hàng + cột + tọa độ kiểu ô). Cột `reviewer` và `review_date` để trống để người kiểm sau này điền; không điền thay hoặc ngụ ý đã phê duyệt. R3 và Sobol đã được tích hợp; việc liên kết mọi số trong bài báo tới registry do `paper/tools/build_numbers.py` và `numbers.json` tiếp tục thực hiện.

## Cách chạy

```powershell
python ma-tinh-so\registry\build_registry.py
python -m pytest ma-tinh-so\registry\test_build_registry.py -q
```

Chạy từ gốc workspace (`D:\Projects\FLSS-ISEF`). Mặc định ghi `ma-tinh-so\registry\registry.csv`. Tuỳ chọn `--root`, `--out`, `--no-validate`. Chỉ dùng thư viện chuẩn Python cho chương trình sinh registry.

## Cấu trúc registry.csv

| Cột | Ý nghĩa |
|---|---|
| `result_set` | Tập kết quả: R3, R4, R5, R6, R7, Sobol |
| `scenario` | Cạnh tình huống (ví dụ `mau=M13`, `bo=1;T0=A`, `R5_set1_geophysical__T0=25C_primary`) |
| `quantity` | Đại lượng (ví dụ `q_R (J)`, `CB_bang_tinh_pct`, `Rg`) |
| `statistic` | `P10`, `P50`, `P90`, `value`, hoặc chỉ số Sobol analytic/MC |
| `value` | Giá trị số (đầy đủ độ chính xác) |
| `unit` | Đơn vị khi suy được (J, MWth, MWe, °C, %, 1, …) |
| `source_file` | Đường dẫn tương đối workspace |
| `source_row` | Số bản ghi CSV (header là 1, dòng đầu tiên dữ liệu là 2) |
| `source_column` | Tên cột trong header |
| `source_cell` | Tọa độ kiểu ô (c chữ + hàng, ví dụ `E2`) |
| `raw_value` | Chuỗi gốc trong ô |
| `reviewer` | (để trống) |
| `review_date` | (để trống) |

## Nguồn được hỗ trợ

| Tập | Tệp | Số dòng registry |
|---|---|---|
| R3 nhiệt độ | `ma-tinh-so/results/R3/tinh2/ket-qua/nhiet-do.csv` | 243 |
| R3 Na–K–Mg | `ma-tinh-so/results/R3/tinh2/ket-qua/na-k-mg.csv` | 72 |
| R3 cân bằng điện tích | `ma-tinh-so/results/R3/tinh2/ket-qua/can-bang-dien-tich.csv` | 72 |
| R4 | `ma-tinh-so/results/R4/ket-qua.csv` | 22 |
| R5 | `ma-tinh-so/results/R5-nhiet-tich-tru-bang/ket-qua-monte-carlo.csv` | 48 |
| R6 | `ma-tinh-so/results/R6-nhiet-tich-tru-quynh-phu-hung-ha/ket-qua-monte-carlo.csv` | 27 |
| R7 | `ma-tinh-so/results/R7-viec-chua-lam/mc-kich-ban/mc-kich-ban.csv` | 36 |
| Sobol chi tiết | `ma-tinh-so/sobol/out/sobol_indices.csv` | 162 |
| Sobol tổng hợp | `ma-tinh-so/sobol/out/sobol_summary.csv` | 28 |

Tổng: 710 dòng (R3 387, R4 22, R5 48, R6 27, R7 36, Sobol 190). Các CSV kết quả R3–R7 cũ không bị thay đổi khi mở rộng registry.

R3 đăng ký 11 cột nhiệt độ, ba tọa độ tam giác và ba cột cân bằng điện tích cho từng mẫu. Ô silica ghi `không có silica` được bỏ qua, không tự tạo giá trị. Sobol đăng ký S1/ST giải tích và Monte Carlo, sai khác tuyệt đối, tổng chỉ số và sai khác lớn nhất theo kịch bản.

R7 chấp nhận cả hai định dạng cột phân vị: hiện tại (`med_P10`, `max_P10`, …) và cũ (chỉ `P10/P50/P90`, hoặc không có cột số mẫu). Yêu cầu: cột phương trình (cb) và cột kịch bản (kich_ban) phải có.

## Kiểm thử

- Năm kiểm thử hồi quy bao phủ tọa độ nguồn R3, cách bỏ ô silica bị thiếu và ánh xạ Sobol.
- Có ràng buộc cột bắt buộc và thất bại rõ ràng khi thiếu cột / giá trị không phải số / số vô hạn.
- Khi ghi: kiểm tra ngược từng ô nguồn (`raw_value` khớp cell thực tế) → 710/710 khớp.
- 133 dòng trước khi thêm R3 và 520 dòng trước khi thêm Sobol đều được đối chiếu không đổi theo toàn bộ cột.
- Đầu ra quyết định (sắp xếp cố định, xuống dòng LF, UTF-8 không BOM, số theo `repr`): hai lần chạy tạo byte giống hệt nhau.

## Hạn chế (v2)

- `reviewer` / `review_date` chưa được điền — chờ con người kiểm; registry không phải bằng chứng đã duyệt.
- Liên kết từ bài báo tới registry phải được kiểm bằng `numbers.json` và công cụ quét macro sau khi bài hoàn chỉnh.
- Các phép kiểm Sobol Monte Carlo là kiểm chéo số học của công thức giải tích, không phải kiểm chứng vật lý độc lập.
