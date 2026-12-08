# R4 – Kết quả tính (sinh tự động bởi tinh.py)

Python 3.13.18. Đầu vào: `input/thong-so.csv`. Số đầy đủ: `ket-qua.csv`.

## 1. Hệ số dẫn nhiệt k = q/G

Đổi đơn vị: q = 83,6 mW/m² = 0,0836 W/m²; G = 4,1 °C/100 m = 0,041 K/m (hiệu 1 °C = 1 K).

| Đại lượng | Giá trị | Nguồn |
|---|---|---|
| k suy ra (q thân bài 83,6) | **2,04 W/(m·K)** | tr. 296 |
| k suy ra (q tóm tắt 83,4) | 2,03 W/(m·K) | tr. 289 |
| k bài nêu (đo mẫu lõi) | 2,10 W/(m·K) | tr. 296 |
| Lệch k suy ra so với k bài | -2,9 % | tính |
| q kiểm ngược = k_bài × G | 86,1 mW/m² | tính |

k suy ra thấp hơn k bài khoảng 3 %. Nếu nhân 2,1 × 4,1 thì được 86,1 mW/m², không phải 83,6. Lệch nhỏ, có thể do làm tròn G (bài ghi "about 4.1") hoặc do k khác nhau theo đoạn sâu. Bài không nói rõ.

Gradient đọc từ Hình 8, tách theo từng log (số đọc bằng mắt, ±0,2 °C):

| Log | Đoạn | Gradient (°C/100 m) |
|---|---|---|
| 09/05/2015 (dấu cộng xám; bài nói G tính từ log lặp lại này) | 10–80 m | 1,86 |
| 09/05/2015 | 80–240 m | 4,06 |
| 09/05/2015 | 10–240 m | 3,39 |
| 24/11/2014 (thoi đen, đo ngay sau khoan) | 0–80 m | 0,62 |
| 24/11/2014 | 80–200 m (chuỗi chỉ tới 200 m) | 2,33 |

Số 4,1 của bài khớp với đoạn 80–240 m của log 2015. Ở log 2015, đoạn 10–80 m dốc ít hơn (khoảng 1,9 °C/100 m). Ở log 2014, đoạn 0–80 m gần như không có gradient.
Hình 8 còn một chuỗi thứ ba (thoi tím nối đường đỏ, tới 240 m) không có trong chú giải. Bài không nói đó là gì. R4 không dùng chuỗi này.

## 2. Độ sâu tuần hoàn z = (TR − Ts)/G

**Đây là phương án dùng Ts lấy từ bài Tran Anh Vu, KHÁC với kế hoạch** (kế hoạch lấy Ts từ Bách khoa thư; tệp đó không có trong `data/` nên không dùng).
Ts chính = 27,8 °C: nhiệt độ đầu giếng LK1 (0 m) đọc bằng mắt trên Hình 8, tr. 298, chuỗi thoi đen (log 24/11/2014). Bài không ghi số này bằng chữ. Log này đo ngay sau khi khoan xong (tr. 296), nên có thể còn nhiễu nhiệt do khoan.
Dùng một nhiệt độ nông ở đầu giếng làm Ts (nhiệt độ trung bình mặt đất) là **giả định**.

| TR (tr. 289) | z, Ts = 27,8 °C |
|---|---|
| 167 °C | **3,40 km** |
| 200 °C | **4,20 km** |

Độ nhạy theo Ts (cùng G): với các Ts khác lấy từ bài (26,7 °C ở ~10 m, Hình 8; 27,1 °C mẫu nước LK1, Bảng 2), z nằm trong 3,40–4,23 km. Ts đổi ±1 °C thì z đổi khoảng ±0,024 km.

## 3. So với số tính tay trong kế hoạch

- k: kế hoạch ≈ 2,0 W/(m·K); mã cho 2,04. **Khớp** (lệch 2,0 %).
- z: kế hoạch ≈ 3,5–4,3 km; mã cho 3,40–4,20 km. **Gần khớp, lệch thấp hơn** 0,10 km ở đầu dưới và 0,10 km ở đầu trên. Tính ngược với cùng G, số z của kế hoạch ứng với Ts ≈ 23,5–23,7 °C. Ts lấy từ bài (27,8 °C) cao hơn khoảng 4 °C, nên z thấp hơn khoảng 0,1 km. Nguồn Ts của kế hoạch không có trong `data/`, nên chưa kiểm được Ts nào đúng hơn.

## 4. Kiểm nhất quán

- Bài nêu TR 167–200 °C "at the depth >2 km" (tr. 289). z = 3,40–4,20 km **lớn hơn** 2 km. Không mâu thuẫn với "> 2 km".
- Mô hình nhiệt độ của bài cho khoảng 200 °C ở độ sâu khoảng 3 km (tr. 296–297; bài in "2000°C", nhiều khả năng lỗi in). Về tên gọi: tr. 296 bài viết "1D temperature modeling techniques"; tr. 291 bài nói dùng phần mềm "TOUTH2" dọc mặt cắt MT. Hình 9 (tr. 298) là mặt cắt 2D dọc tuyến B–B′, không phải đồ thị 1D. "1D" là cách gọi của bài. Ngoại suy tuyến tính cho 200 °C ở 4,20 km, **sâu hơn** mô hình của bài khoảng 1,20 km. Muốn đạt 200 °C ở 3 km thì gradient trung bình phải khoảng 5,74 °C/100 m, lớn hơn 4,1 của giếng nông. Bài không giải thích điểm này.
- Lớp chắn sét 2–3 km, đáy tầng chứa tới 6–7 km (tr. 295). z rơi vào khoảng tầng chứa theo MT.
- z ngoại suy gradient của giếng nông 250 m (đồ thị chỉ tới 240 m) xuống 3,40–4,20 km, tức gấp 14–17 lần độ sâu giếng. Phép tính dựa trên giả định truyền nhiệt dẫn, G và k không đổi theo độ sâu, không có đối lưu nước nóng. Gần nguồn lộ 100 °C và đứt gãy, giả định này có thể sai.

## Không tính

Không tính Q_HIP, Pe, MW.
