# Monte Carlo của kịch bản bỏ mẫu gắn cờ (sinh bởi mc_kich_ban.py)

Trạng thái: agent đã làm; chưa có agent kiểm; chưa có người kiểm. Nhiệt độ tầng chứa suy từ nước suối, không phải tiềm năng.

Cách làm: mỗi lần chạy, với mỗi mẫu giữ lại, rút nhiệt kế theo phân phối đều trên khoảng [lo, hi] với
lo = min(địa nhiệt kế hợp lệ của mẫu), hi = max(...) — mỗi mẫu vẽ độc lập trong khoảng của mình, không còn
chọn một nhiệt kế rời rạc. Mẫu chưa trưởng thành chỉ dùng chalcedony/quartz; mẫu cân bằng một phần dùng thêm
Na–K Arnorsson 1983 và K–Mg Giggenbach 1986, nên khoảng đã được nới để bao gồm cả giá trị cation (ví dụ M13: Na–K 163,64 °C).
M12 không silica → U(K–Mg 87,17; Na–K 109,05) tự nhiên, không cần trường hợp riêng. Rồi lấy
trung vị và cực đại trên các mẫu, như hiện tại. Hạt giống 20261114, 100000 lần.

Cách tính cân bằng điện tích chính: **bỏ cột CO3**. Lý do: ở 21 mẫu có số CO3, đương lượng CO3 gần bằng đương lượng HCO3 (trung vị 0,991), nên cộng cả hai có thể đếm độ kiềm hai lần; bỏ CO3 giữ đủ 24 mẫu và lệch cột tác giả ít hơn (7,98 điểm % so với 19,25 khi có CO3). Hai cách còn lại đưa ra để so.

| Cách tính CB | Kịch bản | Phương pháp | Mẫu giữ | Mẫu dùng | Trung vị: P10 / P50 / P90 (°C) | Cực đại: P10 / P50 / P90 (°C) |
| --- | --- | --- | --- | --- | --- | --- |
| bỏ CO3 (chính) | chỉ giữ mẫu "dùng" | cũ: chọn nhiệt kế rời rạc | 11 | 10 | 111.8 / 117.7 / 126.0 | 141.0 / 141.9 / 154.4 |
| bỏ CO3 (chính) | chỉ giữ mẫu "dùng" | mới: Uniform([lo, hi]) gồm cation | 11 | 10 | 114.7 / 119.2 / 123.9 | 134.9 / 142.5 / 151.5 |
| bỏ CO3 (chính) | chỉ giữ mẫu "dùng" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 11 | 9 | 117.2 / 122.3 / 127.8 | 136.8 / 144.3 / 151.9 |
| bỏ CO3 (chính) | giữ "dùng" và "gắn cờ" | cũ: chọn nhiệt kế rời rạc | 22 | 17 | 112.4 / 119.8 / 128.6 | 141.9 / 154.5 / 163.6 |
| bỏ CO3 (chính) | giữ "dùng" và "gắn cờ" | mới: Uniform([lo, hi]) gồm cation | 22 | 17 | 116.4 / 120.6 / 125.1 | 142.8 / 151.5 / 160.3 |
| bỏ CO3 (chính) | giữ "dùng" và "gắn cờ" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 22 | 16 | 118.8 / 123.0 / 127.2 | 142.5 / 149.7 / 153.9 |
| có CO3 (bảng tính) | chỉ giữ mẫu "dùng" | cũ: chọn nhiệt kế rời rạc | 4 | 3 | 111.2 / 123.3 / 141.0 | 125.1 / 141.0 / 154.4 |
| có CO3 (bảng tính) | chỉ giữ mẫu "dùng" | mới: Uniform([lo, hi]) gồm cation | 4 | 3 | 116.3 / 127.9 / 140.6 | 130.7 / 142.5 / 151.4 |
| có CO3 (bảng tính) | chỉ giữ mẫu "dùng" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 4 | 3 | 125.4 / 133.3 / 142.9 | 134.8 / 144.3 / 151.9 |
| có CO3 (bảng tính) | giữ "dùng" và "gắn cờ" | cũ: chọn nhiệt kế rời rạc | 11 | 10 | 116.0 / 126.5 / 134.8 | 141.9 / 155.4 / 163.6 |
| có CO3 (bảng tính) | giữ "dùng" và "gắn cờ" | mới: Uniform([lo, hi]) gồm cation | 11 | 10 | 122.4 / 128.3 / 133.7 | 142.8 / 151.5 / 160.3 |
| có CO3 (bảng tính) | giữ "dùng" và "gắn cờ" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 11 | 10 | 124.8 / 130.1 / 134.6 | 142.5 / 149.6 / 153.9 |
| cột tác giả (Bảng 3) | chỉ giữ mẫu "dùng" | cũ: chọn nhiệt kế rời rạc | 5 | 4 | 111.1 / 122.5 / 135.0 | 128.6 / 141.9 / 148.5 |
| cột tác giả (Bảng 3) | chỉ giữ mẫu "dùng" | mới: Uniform([lo, hi]) gồm cation | 5 | 4 | 116.8 / 124.0 / 131.2 | 126.8 / 135.7 / 144.7 |
| cột tác giả (Bảng 3) | chỉ giữ mẫu "dùng" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 5 | 4 | 120.6 / 126.8 / 132.7 | 130.0 / 137.9 / 145.9 |
| cột tác giả (Bảng 3) | giữ "dùng" và "gắn cờ" | cũ: chọn nhiệt kế rời rạc | 20 | 15 | 112.4 / 119.8 / 128.6 | 141.1 / 155.4 / 163.6 |
| cột tác giả (Bảng 3) | giữ "dùng" và "gắn cờ" | mới: Uniform([lo, hi]) gồm cation | 20 | 15 | 116.4 / 120.7 / 125.2 | 140.0 / 150.0 / 160.3 |
| cột tác giả (Bảng 3) | giữ "dùng" và "gắn cờ" | chỉ silica: Uniform([lo, hi]) thạch anh/chalcedony | 20 | 15 | 117.4 / 121.8 / 126.1 | 140.1 / 147.8 / 153.6 |

## So sánh trực tiếp: cũ (chọn nhiệt kế rời rạc) vs mới (Uniform[lo, hi] gồm cation) vs chỉ silica (Uniform[lo, hi] chỉ thạch anh/chalcedony)

P10/P50/P90 lấy từ các 100000 lần chạy; mỗi phương pháp dùng hạt giống 20261114 (khởi tạo lại theo kịch bản).

Dịch chuyển trung vị P50 / cực đại P50, mới − cũ (°C):
- bỏ CO3: chỉ giữ "dùng": trung vị +1,5 / cực đại +0,6; giữ cả hai: trung vị +0,8 / cực đại −3,1.
- có CO3: chỉ giữ "dùng": trung vị +4,6 / cực đại +1,4; giữ cả hai: trung vị +1,8 / cực đại −4,0.
- tác giả: chỉ giữ "dùng": trung vị +1,5 / cực đại −6,1; giữ cả hai: trung vị +0,8 / cực đại −5,5.

Chỉ silica so với mới: trung vị P50 thay đổi từ +1,1 đến +5,4 °C; cực đại P50 thay đổi từ −2,1 đến +2,2 °C. Ví dụ, cực đại P90 của tác giả / giữ cả hai giảm từ 160,3 xuống 153,6 °C.

Nguyên nhân dịch chuyển (giá trị mẫu từ ../../R3/tinh2/ket-qua/nhiet-do.csv): phương pháp cũ rút một giá trị rời rạc trong tập hợp hợp lệ của mỗi mẫu; phương pháp mới vẽ đều trên [lo, hi], nên trung vị dịch ít (E[T] = (lo+hi)/2 gần trung tâm tập cũ) còn cực đại dịch nhiều hơn vì các giá trị cực điểm rời rạc được thay bằng một khoảng liên tục.
M13: chalcedony 130,58 / quartz 155,42 / Na–K Arnorsson 1983 163,64 / K–Mg Giggenbach 1986 132,22 → [lo, hi] = [130,58; 163,64]. Na–K 163,64 °C cao hơn quartz lớn nhất trong bảng (155,42 °C). Trong phương pháp cũ M13 chỉ lấy được một trong bốn giá trị; phương pháp mới cho phép mọi giá trị giữa hai cận. Ví dụ ở bỏ CO3 / giữ cả hai, cực đại P90 chuyển từ 163,6 xuống 160,3 °C.
Chỉ silica loại M12 vì mẫu này chỉ có Na–K/K–Mg, khoảng [87,17; 109,05]. Phép nhạy cũng nâng cận dưới của các mẫu cân bằng một phần khi loại giá trị cation thấp: M14 lo 125,05 (K–Mg) → 129,42, M33 lo 111,21 (Na–K) → 122,84, M36 lo 96,37 (K–Mg) → 109,25, M53 lo 94,08 (K–Mg) → 96,06; cận trên của M13 giảm còn 155,42 (quartz). Các mẫu chưa trưởng thành chỉ có chalcedony/quartz nên không đổi giữa chạy mới và chạy chỉ silica.

Ghi chú: cách "chỉ giữ mẫu dùng" với cột CO3 và cột tác giả chỉ còn 3–4 mẫu có nhiệt kế, nên phân vị của chúng ít ý nghĩa. Các mẫu không còn nhiệt kế hợp lệ (M01, M03, M04, M05, M06, M08) không vào mọi kịch bản; trong chạy chỉ silica M12 cũng bị loại vì không có giá trị thạch anh/chalcedony.
