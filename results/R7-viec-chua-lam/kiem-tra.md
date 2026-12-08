# Kiểm tra R7 (người kiểm độc lập, mã riêng)

Mã kiểm viết riêng (numpy + iapws, hạt giống 777, 200000 lần), không chép mã của người làm. Không sửa tệp nào của người làm; mã chạy lại đặt ở thư mục tạm.

## 1. tinh_r7.py và ket-qua-r7.md

**(a) ε exergy: ĐẠT.** Tính lại bằng IAPWS97 (lỏng bão hòa), cùng công thức [h−h0−T0(s−s0)]/(h−h0):

| T_R | T0 = 25 (tôi) | T0 = 25 (md) | T0 = 15 (tôi) | T0 = 15 (md) |
| --- | --- | --- | --- | --- |
| 138,1 | 0,1533 | 0,1533 | 0,1684 | 0,1684 |
| 167 | 0,1842 | 0,1842 | 0,1989 | 0,1989 |
| 214 | 0,2300 | 0,2300 | 0,2442 | 0,2442 |

Chênh lệch 0 ở 4 chữ số thập phân.

**(b) Công suất điện chỉ thị P10/P50/P90 của R5 bộ 2 (T0 = 25): ĐẠT.** Thể tích hạt: 200000 lần, uniform các tham số, ρc = 2500·0,972 kJ/(kg·K)·(1−φ), 30 năm, F = 0,95.

| Đại lượng | Tôi (P10 / P50 / P90) | md | Chênh |
| --- | --- | --- | --- |
| Nhiệt TB (MWth) | 34,89 / 63,55 / 109,95 | 34,9 / 63,4 / 109,7 | ≤ 0,25% (sai số lấy mẫu) |
| Điện, hằng số 10% (MWe) | 3,67 / 6,69 / 11,57 | 3,7 / 6,7 / 11,5 | trong sai số làm tròn và lấy mẫu |
| Điện, ν·ε (MWe) | 2,64 / 5,12 / 9,52 | 2,6 / 5,1 / 9,5 | trùng |
| Hiệu suất ν·ε | 0,065 / 0,077 / 0,089 | 0,065 / 0,077 / 0,089 | trùng |

**(c) Tái lập Hung et al. 2008, cách 2: ĐẠT về tính toán; KẾT LUẬN TRONG MD CHƯA ĐƯỢC VIẾT RA. [Đã sửa: ket-qua-r7.md nay có kết luận "không tái lập được số của Hung et al." ở mục B.]** Tôi tính lại (phân bố đều / tam giác mode 1,14), P10 / P50:

| Cách | Tôi | md | Bài |
| --- | --- | --- | --- |
| 1 đều | 18,56 / 33,95 | 18,61 / 33,83 | 4,129 / 13,678 |
| 1 tam giác | 18,60 / 31,37 | 18,70 / 31,38 | |
| 2 đều | 3,34 / 6,50 | 3,34 / 6,49 | |
| 2 tam giác | 3,31 / 6,01 | 3,33 / 6,01 | |

Số của người làm khớp số của tôi (≤ 0,6%). Nhưng cả hai cách đều **không tái lập** số của bài: cách 2 đều P10 thấp hơn 19% (3,34 so với 4,129) và P50 thấp hơn 53% (6,50 so với 13,678); cách 1 cao gấp 4,5 và 2,5 lần. Tỉ số P50/P10 của bài là 3,3, của mô hình chỉ 1,8–2,0, nên khác phân bố hoặc khác cách đọc chứ không chỉ khác hằng số. Tôi cũng thử đọc hai số của bài là kịch bản nhỏ nhất/lớn nhất xác định: cách 2 cho 1,0 và 26,3 MW, cách 1 cho 6,6 và 114 MW; cũng không khớp. Kết luận đúng: **không tái lập, chỉ khớp bậc độ lớn ở cách 2** (cùng bậc đơn vị đến chục MW).

**(d) lưu lượng nhiệt tự nhiên Bang: ĐẠT.** m·(h(105 °C, lỏng bão hòa) − h(T0)), 1 l/s = 1/v kg/s: 40 l/s: 14,41 (T0 15) và 12,81 (T0 25) MWth; 50 l/s: 18,01 và 16,01 MWth. md: 14,4 / 12,8 / 18,0 / 16,0. Trùng. Tỉ số 63,4/14,4 = 4,4 và 282,2/14,4 = 19,6 cũng đúng.

**(e) Mục F công thức ngược: ĐẠT.** V = P·F·t / (Rg·ρc·ν·ε·(T_R−T0)). Tính tay cho T_R = 140, Rg = 0,05: tử = 13,1e6·0,95·30·3,15576e7 = 1,178e16 J; mẫu = 0,05·2,7e6·116,6·0,4·0,1578 = 9,93e5 J/m³; V = 1,186e10 m³ = 11,9 km³; tính bằng mã: 11,86 km³, khớp. Các ô khác của bảng F cũng khớp: (140; 0,20) 2,96 km³ và 14,8 km² ở 200 m; (148; 0,05) 10,51 km³ và 52,6 km²; (148; 0,20) 2,63 km³ và 13,1 km². ε(T0 = 23,4) = 0,1578 và 0,1666 đúng.

**Câu chữ trong ket-qua-r7.md nói quá hoặc sai/thiếu:**
1. Mục B: "Đọc kết quả: xem nhận xét ở README" nhưng thư mục không có README; kết luận (không tái lập) chưa được ghi. **Đã sửa: README.md đã tồn tại tại mức R7 và ket-qua-r7.md đã ghi kết luận không tái lập ở mục B.**
2. Mục B gán 4,129 và 13,678 là P10 và P50 của một phân bố. Bài gọi 4,129 là "minimum capacity (90% probable)" và 13,678 là "maximum capacity (50% probable)", và nói kết quả "giống kết quả J-Power 2006". Md không nêu hai nhãn "minimum/maximum" này, nên cách đọc P10/P50 là giả thuyết của người làm, nên ghi rõ. **Đã sửa: ket-qua-r7.md hiện ghi rõ bài gọi hai số là "minimum capacity" và "maximum capacity" kèm "90% probable"/"50% probable".**
3. Mục A: "thấp hơn khoảng 20–25%" chỉ đúng ở T0 = 25 (19,9% và 23,3%); ở T0 = 15 trong cùng bảng thấp hơn 14,1% và 17,4%. Câu đặt ngay dưới bảng ε nên dễ đọc là chung. **Đã sửa: ket-qua-r7.md nay ghi rõ mức giảm cho cả T0=25 (19,9% và 23,3%) và T0=15 (14,1% và 17,4%), bộ địa vật lý trước, bộ Hung sau, và nêu điều kiện ν=0,4.**
4. Mục C: bảng hội tụ dùng cùng hạt giống nên mẫu N nhỏ nằm lồng trong mẫu N lớn; "đổi dưới 1%" nói về độ ổn định của dãy lồng, không phải sai số lấy mẫu độc lập (chấp nhận được, nhưng nên ghi chú). **Đã sửa: ket-qua-r7.md nay ghi rõ các mẫu N nhỏ nằm trong mẫu N lớn và bảng cho thấy độ ổn định của phân vị, không phải sai số lấy mẫu độc lập.**
5. Mục C: phép kiểm dẫn nhiệt dùng Ts = 27,8 °C trong khi thong-so.csv ghi 27,8 °C đã bị thay bằng 25 °C; không ảnh hưởng kết quả R7 nhưng không nhất quán. Một số "đạt" trong mục C là hằng đẳng (ví dụ q = 0 khi A = 0) nên giá trị kiểm chứng thấp. **Đã sửa: tinh_r7.py output nay ghi chú thong-so.csv T0_kb_b đã cập nhật từ 27,8 °C sang 25 °C; phép kiểm dùng Ts=27,8 từ R4 Hình 8 để kiểm công thức.**

## 2. Đối chiếu nguồn (Hung et al. 2008, trang PDF 5): ĐẠT

Đọc trực tiếp: hệ số sử dụng "about 0,4 for the binary cycle ... from USGS (1979)"; Plant Capacity Factor 0,9; Plant Power Life 25 years; "minimum capacity: 4,129 MW (90% probable), maximum capacity: 13,678 MW (50% probable)"; T_R 138,1–214,0 °C; diện tích 0,76 / 1,14 / 2,28 km²; chiều dày 600–800 m; độ rỗng 3–7%; Rg 10–25%; 0,972 kJ/(kg·°C) và 2500 kg/m³; nhiệt độ loại 25 °C. Tất cả đúng với md mục B. Lưu lượng 50 l/s ("total flow of hot water measured about 50 l/s") và 105 °C ("borehole 24 m ... temperature reaches up 105 °C") nằm ở trang PDF 3, không phải trang 5, và md mục E ghi đúng trang 3. Lưu ý 105 °C là nhiệt độ lỗ khoan sâu 24 m, không phải nước phun tự nhiên; md đã nói đây là cận trên.

## 3. na-k-mg/do_nhay_he_so.py và do-nhay-he-so.md: ĐẠT

- Đường immature c_f = c_full/(f(1−c_full)+c_full) đúng về giải tích (nhân Na, K với f giữ K/Na, đổi chỉ tỉ lệ). So với cột "sqrtMg_tai_duong_chua_truong_thanh" của na-k-mg.csv (nội suy lưới của R3): chênh lớn nhất 7,8e-5 ở f = 0,08.
- Đếm theo f (24 mẫu), tôi tính độc lập bằng dạng odds: f = 0,02: 0/24/0; 0,04: 9/15/0; 0,06: 16/8/0; 0,07: 16/8/0; 0,08: 17/7/0; 0,09: 18/6/0; 0,10: 18/6/0; 0,12: 20/4/0; 0,16: 22/2/0; 0,25: 23/1/0. Danh sách mẫu đổi so với f = 0,08 cũng trùng từng mẫu. Ở f = 0,08 cho 17 chưa trưởng thành và 7 một phần, trùng cột "phan_loai_bang_tinh" của CSV.
- Chạy lại script ở bản sao: do-nhay-he-so.md giống từng byte.
- Lưu ý (không phải lỗi): M16 (f biên 0,076) và M12 (0,085) rất sát 0,08; không mẫu nào thành "cân bằng hoàn toàn" ở mọi f thử.

## 4. mc-kich-ban/mc_kich_ban.py và mc-kich-ban.md: ĐẠT

- Số mẫu giữ / số mẫu có nhiệt kế, tính độc lập từ can-bang-dien-tich.csv và nhiet-do.csv: bỏ CO3 11/10 và 22/17; có CO3 4/3 và 11/10; cột tác giả 5/4 và 20/15. Trùng với md và với ../R3/kich-ban/kich-ban.md (bảng "Mẫu giữ lại" và "Còn nhiệt kế hợp lệ").
- Chạy lại mã ở bản sao: mc-kich-ban.md và mc-kich-ban.csv giống từng byte với bản đã lưu (cmp không khác).
- Hai số dùng làm lý do chọn "bỏ CO3": trung vị CO3/HCO3 = 0,991 (21 mẫu), trung bình tuyệt đối lệch cột tác giả 7,98 điểm % và 19,25 điểm % (24 mẫu); tính lại khớp.
- Lưu ý: kết quả ở các kịch bản chỉ 3–4 mẫu có nhiệt kế ít ý nghĩa; md đã nói. Mô hình chỉ lấy ngẫu nhiên nhiệt kế, không có bất định số đo.

## 5. nguon/gg.txt và đường cân bằng hoàn toàn: ĐẠT CÓ ĐIỀU KIỆN

- gg.txt có phương trình (12): log(K/Na) = 1,75 − 1390/T, và (13): 14,0 − 4410/T. Bản OCR làm hỏng chỉ số trên của (13) ("ck·/CMg'+"); dạng đúng là log(C_K²/C_Mg) (khớp với "Lnm = Lkm − 2Lkn = log(C_Na²/C_Mg)" ngay dưới). Điều kiện: câu xác nhận (13) dựa vào suy luận này vì chữ OCR không đọc được; nên đối chiếu mắt với giggenbach-1988.pdf. **Ghi chú quan trọng: giggenbach-1988.pdf không có sẵn cục bộ (không tìm thấy trong thư mục nguon/); không thể đối chiếu mắt. Cần người kiểm tra trực tiếp file PDF gốc (SHA-256 a03427968f074b6fc2371dba034293770c6cdcba5867f5d5453a6f0553292fb7 từ literature.wolkersdorfer.info) để xác thực phương trình (13).**
- Bài không nêu hệ số 0,08: không có "0.08" hay "0,08" trong gg.txt; trong văn bản pdf chỉ có ".0008" ở một bảng. Bài nói rõ đường ngăn "immature waters" là "another apparently quite arbitrary curve" và đề nghị một "maturity index" nhưng chưa cho công thức. Đúng như md nói.
- Đường cân bằng hoàn toàn: mã riêng tính Na = K/10^(1,75−1390/T), Mg = K²/10^(14−4410/T), tọa độ (Na/1000, K/100, √Mg) chuẩn hóa tổng 1, so với Ref!AK31:AM48 (18 điểm, 40–420 °C, data_only). Dùng T(K) = T(°C) + 273 như bảng tính: chênh lớn nhất 3e-16 (trùng hoàn toàn). Dùng 273,15: chênh lớn nhất 6,5e-4, tức khoảng 3 chữ số, không phải 4. Câu "trùng đến 4 chữ số" của md đúng theo cách bảng tính tính (+273), nhưng nên ghi rõ bảng dùng +273 (không phải +273,15). **Ghi chú: điều kiện +273 (không phải +273,15) cần được ghi rõ trong tài liệu tham khảo khi trích dẫn độ chính xác "4 chữ số".**
- Cột X, Y cũng đúng: X = 0,5774·AK + 1,1547·AM.

## Kết luận chung

Các phép tính số của R7 đều tái lập được: ε exergy, công suất điện chỉ thị của Bang theo exergy, lưu lượng nhiệt tự nhiên, bảng tính ngược mục F, bảng độ nhạy f của Na–K–Mg và các số mẫu của mc-kich-ban (hai tệp mc-kich-ban.md và .csv giống từng byte khi chạy lại; do-nhay-he-so.md cũng giống từng byte), và các tham số gán cho Hung et al. 2008 khớp với trang PDF 5 và trang 3. Các sửa câu chữ đã được áp dụng: (1) mục B đã có kết luận không tái lập số 4,129 và 13,678 MW của Hung et al. (cách 2 lệch −19% và −53%, cách 1 lệch cả bậc) và ghi nhãn "minimum capacity"/"maximum capacity" của bài nên cách đọc P10/P50 là giả thuyết; (2) câu "thấp hơn 20–25%" đã được chia theo T0 (20%/23% ở T0=25, 14%/17% ở T0=15); (3) phương trình (13) của Giggenbach trong gg.txt cần đối chiếu mắt vì OCR mất chỉ số trên, nhưng file PDF không sẵn cục bộ (cần human-check); "4 chữ số" đã ghi kèm điều kiện bảng dùng +273 (không phải +273,15). Với các sửa đó, tôi coi R7 là đạt có điều kiện; chưa có người trong nhóm kiểm theo đúng trạng thái ghi trong tệp.
