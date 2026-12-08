# Kịch bản bỏ mẫu gắn cờ và quy tắc chọn nhiệt kế (sinh bởi kich_ban.py)

Trạng thái: agent đã làm, một agent khác đã kiểm (kiem-tra.md, đạt); chưa có người kiểm (Quý phải kiểm).

Đầu vào: kết quả của `tinh2` (bảng tính v3 không chính thức). Phân loại Na–K–Mg dựa trên hệ số 0,08 chưa đối chiếu với tài liệu gốc; mới được một agent đối chiếu bằng mắt với Hình 3 của báo cáo, chưa có người trong nhóm kiểm.

Mẫu có ít nhất một nhiệt kế hợp lệ theo quy tắc: 18 trên 24.
Mẫu không còn nhiệt kế hợp lệ (loại, không phụ thuộc cân bằng điện tích): 6 (M01, M03, M04, M05, M06, M08).
Trong đó chưa trưởng thành và không có silica: M01, M03, M04, M05, M06, M08.

## Số mẫu còn lại theo cách tính cân bằng điện tích và kịch bản

| Cách tính CB | Kịch bản | Mẫu giữ lại (trong 24) | Còn nhiệt kế hợp lệ | Chỉ silic | Silic + cation | Chỉ cation (không silica) |
| --- | --- | --- | --- | --- | --- | --- |
| tác giả (Bảng 3) | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | 5 | 4 | 2 | 2 | 0 |
| tác giả (Bảng 3) | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | 20 | 15 | 9 | 6 | 0 |
| bảng tính, có CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | 4 | 3 | 0 | 3 | 0 |
| bảng tính, có CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | 11 | 10 | 4 | 6 | 0 |
| bảng tính, để trống CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | 11 | 10 | 6 | 3 | 1 |
| bảng tính, để trống CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | 22 | 17 | 10 | 6 | 1 |

## Khoảng nhiệt độ của các nhiệt kế hợp lệ (°C) theo kịch bản

Mỗi dòng gộp mọi giá trị hợp lệ của các mẫu giữ lại, theo từng nhiệt kế. Không gộp các nhiệt kế thành một số cho mỗi mẫu.

| Cách tính CB | Kịch bản | Nhiệt kế | n | nhỏ nhất | trung vị | lớn nhất |
| --- | --- | --- | --- | --- | --- | --- |
| tác giả (Bảng 3) | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | quartz | 4 | 133.9 | 139.0 | 148.5 |
| tác giả (Bảng 3) | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | chalcedony | 4 | 106.6 | 112.4 | 122.8 |
| tác giả (Bảng 3) | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | Na-K Arnórsson | 2 | 111.2 | 113.9 | 116.6 |
| tác giả (Bảng 3) | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | K-Mg Giggenbach | 2 | 96.4 | 112.5 | 128.6 |
| tác giả (Bảng 3) | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | quartz | 15 | 119.8 | 133.9 | 155.4 |
| tác giả (Bảng 3) | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | chalcedony | 15 | 91.1 | 106.6 | 130.6 |
| tác giả (Bảng 3) | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | Na-K Arnórsson | 6 | 96.6 | 113.9 | 163.6 |
| tác giả (Bảng 3) | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | K-Mg Giggenbach | 6 | 94.1 | 110.7 | 132.2 |
| bảng tính, có CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | quartz | 3 | 123.3 | 148.5 | 154.4 |
| bảng tính, có CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | chalcedony | 3 | 95.0 | 122.8 | 129.4 |
| bảng tính, có CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | Na-K Arnórsson | 3 | 96.6 | 111.2 | 141.0 |
| bảng tính, có CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | K-Mg Giggenbach | 3 | 95.1 | 125.1 | 128.6 |
| bảng tính, có CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | quartz | 10 | 123.3 | 141.5 | 155.4 |
| bảng tính, có CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | chalcedony | 10 | 95.0 | 115.1 | 130.6 |
| bảng tính, có CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | Na-K Arnórsson | 6 | 96.6 | 113.9 | 163.6 |
| bảng tính, có CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | K-Mg Giggenbach | 6 | 94.1 | 110.7 | 132.2 |
| bảng tính, để trống CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | quartz | 9 | 119.8 | 139.1 | 154.4 |
| bảng tính, để trống CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | chalcedony | 9 | 91.1 | 112.4 | 129.4 |
| bảng tính, để trống CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | Na-K Arnórsson | 4 | 96.6 | 110.1 | 141.0 |
| bảng tính, để trống CO3 | bỏ mẫu gắn cờ (chỉ giữ mẫu "dùng") | K-Mg Giggenbach | 4 | 87.2 | 110.1 | 128.6 |
| bảng tính, để trống CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | quartz | 16 | 119.8 | 135.0 | 155.4 |
| bảng tính, để trống CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | chalcedony | 16 | 91.1 | 107.9 | 130.6 |
| bảng tính, để trống CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | Na-K Arnórsson | 7 | 96.6 | 111.2 | 163.6 |
| bảng tính, để trống CO3 | giữ mẫu gắn cờ ("dùng" + "giữ, gắn cờ") | K-Mg Giggenbach | 7 | 87.2 | 96.4 | 132.2 |

## Mẫu sát ngưỡng (trong 0,5 điểm % của 5% hoặc 15%)

Kết quả đếm đổi nếu sai số làm tròn đổi nhóm các mẫu này.

- tác giả (Bảng 3): M06 (15.13%), M08 (-14.55%), M22 (14.94%)
- bảng tính, có CO3: M11 (-14.96%), M16 (-14.97%), M24 (-14.98%), M31 (-5.25%)
- bảng tính, để trống CO3: M06 (4.70%), M10 (-5.23%)

## Từng mẫu

Cột Na–K–Mg là phân loại theo bảng tính v3 với hệ số 0,08 chưa đối chiếu, không phải kết luận chắc. Theo lời văn của tác giả (tr. 406) phân loại này lệch ở 16 mẫu (xem tinh2); 6 mẫu bị loại ở đây phụ thuộc vào phân loại này.

| Mẫu | Na–K–Mg (theo bảng tính) | Có silica | Nhiệt kế hợp lệ | CB tác giả | CB bảng tính có CO3 | CB bảng tính trống CO3 |
| --- | --- | --- | --- | --- | --- | --- |
| M01 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | dùng | loại | loại |
| M03 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | giữ, gắn cờ | loại | giữ, gắn cờ |
| M04 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | giữ, gắn cờ | loại | giữ, gắn cờ |
| M05 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | giữ, gắn cờ | loại | giữ, gắn cờ |
| M06 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | loại | dùng | dùng |
| M07 | chưa trưởng thành | có | quartz 128.6, chalcedony 100.9 | giữ, gắn cờ | loại | dùng |
| M08 | chưa trưởng thành | không | không còn nhiệt kế hợp lệ | giữ, gắn cờ | loại | giữ, gắn cờ |
| M09 | chưa trưởng thành | có | quartz 125.9, chalcedony 97.8 | giữ, gắn cờ | loại | dùng |
| M10 | chưa trưởng thành | có | quartz 133.9, chalcedony 106.6 | dùng | loại | giữ, gắn cờ |
| M11 | chưa trưởng thành | có | quartz 139.1, chalcedony 112.4 | giữ, gắn cờ | giữ, gắn cờ | dùng |
| M12 | một phần | không | Na-K Arnórsson 109.1, K-Mg Giggenbach 87.2 | loại | loại | dùng |
| M13 | một phần | có | quartz 155.4, chalcedony 130.6, Na-K Arnórsson 163.6, K-Mg Giggenbach 132.2 | giữ, gắn cờ | giữ, gắn cờ | giữ, gắn cờ |
| M14 | một phần | có | quartz 154.4, chalcedony 129.4, Na-K Arnórsson 141.0, K-Mg Giggenbach 125.1 | giữ, gắn cờ | dùng | dùng |
| M16 | chưa trưởng thành | có | quartz 141.9, chalcedony 115.5 | dùng | giữ, gắn cờ | dùng |
| M17 | chưa trưởng thành | có | quartz 125.9, chalcedony 97.9 | loại | loại | loại |
| M18 | chưa trưởng thành | có | quartz 133.3, chalcedony 106.1 | giữ, gắn cờ | loại | giữ, gắn cờ |
| M19 | chưa trưởng thành | có | quartz 133.3, chalcedony 106.1 | giữ, gắn cờ | loại | giữ, gắn cờ |
| M20 | một phần | có | quartz 123.3, chalcedony 95.0, Na-K Arnórsson 96.6, K-Mg Giggenbach 95.1 | giữ, gắn cờ | dùng | dùng |
| M22 | chưa trưởng thành | có | quartz 119.8, chalcedony 91.1 | giữ, gắn cờ | loại | dùng |
| M24 | chưa trưởng thành | có | quartz 141.1, chalcedony 114.7 | giữ, gắn cờ | giữ, gắn cờ | dùng |
| M31 | chưa trưởng thành | có | quartz 154.5, chalcedony 129.6 | loại | giữ, gắn cờ | giữ, gắn cờ |
| M33 | một phần | có | quartz 148.5, chalcedony 122.8, Na-K Arnórsson 111.2, K-Mg Giggenbach 128.6 | dùng | dùng | dùng |
| M36 | một phần | có | quartz 136.2, chalcedony 109.2, Na-K Arnórsson 116.6, K-Mg Giggenbach 96.4 | dùng | giữ, gắn cờ | giữ, gắn cờ |
| M53 | một phần | có | quartz 124.3, chalcedony 96.1, Na-K Arnórsson 109.4, K-Mg Giggenbach 94.1 | giữ, gắn cờ | giữ, gắn cờ | giữ, gắn cờ |
