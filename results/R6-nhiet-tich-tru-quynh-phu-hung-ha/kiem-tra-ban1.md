# Kiểm tra độc lập R6 (nhiệt tích trữ, Quỳnh Phụ – Hưng Hà)

**Kiểm bởi agent, chưa phải người kiểm.** Theo quy tắc 9 của CLAUDE.md, người trong nhóm vẫn phải tự kiểm từng con số trước khi đưa vào đề cương.

Ngày kiểm: 14/11/2026. Người kiểm không xem lý do của người làm.

## 0. Thứ tự làm việc

- Đã đọc bốn nguồn và tự tính bằng mã riêng TRƯỚC khi mở thư mục R6. Bản ghi lúc đó: `scratchpad/r6-kiem/ban-kiem.md`.
- Trước khi mở R6 chỉ liệt kê `data/` và `results/`. Không có lần mở R6 sớm nào cần khai.
- Mã riêng: `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r6-kiem/ma/doclap.py`. Đầu ra: `.../ma/doclap.out`.
- Trạng thái đọc nguồn của người kiểm: bài WGC 2020 toàn văn (10 trang, kể cả nhìn ảnh Hình 3); bài EGS 2018 toàn văn; Circular 790 chỉ trang PDF 26 (đọc cả ảnh); thông tin luận án toàn văn. Không đọc Garg & Combs 2010 và USGS OFR 2008-1296 (không nằm trong bốn nguồn giao, và `data/` không có hai tệp này).

## 1. So từng đầu vào

| Đầu vào | Giá trị của người làm | Nguồn và trang người làm ghi | Tôi tìm được | Kết luận |
|---|---|---|---|---|
| ρc | 2,7 J/(cm³·°C) | Circular 790, tr. 20 (PDF 26) | Phương trình 1, ρc = 2,7 J/cm³/°C, đá 2,5, độ rỗng 15% (PDF 26) | Khớp |
| T0 | 15 °C | Circular 790, tr. 20 | "tref ... (15°C)", giá trị trung bình năm giả định không đổi cho cả Hoa Kỳ | Khớp. Là giá trị của Hoa Kỳ |
| A | 25 km² | WGC 2020, tr. 1 và 9 | Tr. 1 tóm tắt và mục 1 "about 25 km2"; tr. 9 "about 25 km2" | Khớp |
| h dưới | 50 m | tr. 9 | Tr. 9 "The thickness of the hot water aquifer (qp) is about 50m" | Khớp |
| h trên | 100 m | tr. 8 (và "Hình 3") | Tr. 8 "Pleistocene aquifer (qp) with a thickness of up to 100m (Fig. 3)". Tr. 4: "thickness of qp is from 0.6m to 55m". Hình 3 (tr. 4) không ghi số; đọc theo thang -40/-80/-120 m thì qp tại mũi tên đỏ dày khoảng 55–60 m (đọc mắt, gần đúng) | Số 100 m có trong bài, nhưng mâu thuẫn với 55 m (tr. 4) và với Hình 3. Xem lỗi L1 |
| T_R | 37–50 °C | tr. 9 | Tr. 9 kết luận "from 37 C to 50 C"; tr. 1 "37-50 C"; tr. 4: 55/80 giếng có 40–50 °C | Khớp |
| Độ rỗng | 0,30 | tr. 9 | Tr. 9 "about 30%". Mẫu lõi lấy "in the qp aquifer in the Red River delta" (không nói là trong vùng 25 km²) | Khớp. Chỉ dùng để kiểm phép nhân |
| Thể tích nước nóng | 375.000.000 m³ | tr. 9 | Tr. 9 "about 375,000,000 m3" | Khớp |
| Phép nhân | 25 km² × 50 m × 0,30 = 3,75e8 | | Tôi tự nhân: 3,75e8 m³ | Khớp |
| Rg | 0,05–0,20 | Garg & Combs 2010; OFR 2008-1296 tr. 4 | Không kiểm được (ngoài bốn nguồn giao) | CHƯA KIỂM |
| t | 30 năm | quyết định nhóm | Có trong CLAUDE.md ("30 năm") | Khớp |

Các khẳng định về nguồn trong `README.md` và `ket-qua.md`:

| Khẳng định | Tôi tìm được | Kết luận |
|---|---|---|
| Bài WGC không có A, h của tầng sâu; viết độ sâu và thể tích tầng sâu cần được đầu tư thăm dò (tr. 10) | Tr. 10: "how are the depth and the volume of ... reservoir? Is a problem and need to be invested for geothermal exploration". Bài không nêu A, h, MWe nào | Đúng |
| Mô hình khái niệm cho độ sâu 2,5–3 km | Tr. 8 và 10 | Đúng |
| Thông tin luận án nêu 13,1 MWe, không nêu A hay h | Có 13,1 MWe (tr. 1 và tr. 4); khoảng 13 MW (tr. 2, tr. 5). Không có A, h | Đúng |
| EGS 2018: 2.800 km², 19 giếng, Bảng 2 có 18 hàng | Tr. 1; Bảng 1 có 19 giếng (tr. 3); Bảng 2 có 18 hàng, thiếu 104-SH (tr. 4) | Đúng |
| 47 × 2.800 = 131.600 ≠ 133.600; trung bình cột cuối ≈ 50,2 | 47 × 2800 = 131.600; trung bình 18 giá trị = 50,156; 50,156 × 2800 = 140.437. Câu gốc ở tr. 5 (tóm tắt tr. 1, kết luận tr. 5) | Đúng. Ghi thêm: 133.600 / 2.800 = 47,71, nên "47" có thể là làm tròn; sự không nhất quán chắc chắn là trung bình bảng (50,16) khác 47,7, và 18 hàng so với 19 giếng |
| Dải 4,7–5,4 km, 35,9 K/km, 118 mW/m², 3,37 W/(m·K) | Bảng 1 (4.700–5.400 m); tóm tắt tr. 1 | Đúng |

## 2. So cận và phân vị

Cận và ô "theo bài" (mã riêng so với `ket-qua.md`):

| Ô | Đại lượng | Của tôi | Của người làm | Khớp 4 chữ số có nghĩa |
|---|---|---|---|---|
| Nhỏ nhất | q_R (J) | 7,425e16 | 7,425e16 | Có |
| Nhỏ nhất | Nhiệt thu hồi (J) | 3,7125e15 | 3,712e15 | Có (làm tròn 3,7125) |
| Nhỏ nhất | MWth | 3,9214 | 3,9 | Khớp ở 1 chữ số thập phân (người làm chỉ in 1 chữ số) |
| Lớn nhất | q_R (J) | 2,3625e17 | 2,362e17 | Có (làm tròn 2,3625) |
| Lớn nhất | Nhiệt thu hồi (J) | 4,725e16 | 4,725e16 | Có |
| Lớn nhất | MWth | 49,909 | 49,9 | Khớp ở mức in |
| Theo bài, T_R 37 °C, Rg 0,05 | q_R, thu hồi, MWth | 7,425e16; 3,7125e15; 3,9214 | 7,425e16; 3,712e15; 3,9 | Có |
| Theo bài, T_R 50 °C, Rg 0,20 | q_R (J) | 1,18125e17 | 1,181e17 | Có |
| (tiếp) | Nhiệt thu hồi (J) | 2,3625e16 | 2,362e16 | Có |
| (tiếp) | MWth | 24,954 | 25,0 | Khớp ở mức in |

Hai chỗ lệch ở chữ số thứ tư (3,7125 và 2,3625 in thành ...12 và ...62) là lỗi làm tròn dấu phẩy động của Python (`%.3e`), không phải sai số học.

Monte Carlo (của người làm: `random.Random(20261114)`, 100.000 lần; của tôi: numpy `default_rng(20261114)`, 200.000 lần; cùng số hạt giống nhưng thuật toán khác nên hai dãy mẫu độc lập):

| Đại lượng | P10 tôi | P10 họ | P50 tôi | P50 họ | P90 tôi | P90 họ |
|---|---|---|---|---|---|---|
| q_R (J) | 1,0122e17 | 1,0125e17 | 1,4173e17 | 1,4168e17 | 1,9229e17 | 1,9198e17 |
| Nhiệt thu hồi (J) | 8,7356e15 | 8,772e15 | 1,7084e16 | 1,7075e16 | 2,8817e16 | 2,8812e16 |
| MWth | 9,227 | 9,265 | 18,045 | 18,036 | 30,438 | 30,433 |

- Lệch tương đối lớn nhất: 0,41% (P10 nhiệt thu hồi và công suất) so với bản 200.000 lần của tôi; 0,52% so với bản tham chiếu 20.000.000 lần của tôi (hạt giống 777).
- Sai số lấy mẫu: năm hạt giống khác của tôi (200.000 lần) cho P10 công suất 9,20–9,26 và P10 nhiệt thu hồi 8,71–8,76e15, tức dao động tới ±0,3%. Với 100.000 lần sai số lớn hơn khoảng 1,4 lần. Mọi lệch nằm trong sai số lấy mẫu (P10 của họ cao hơn tham chiếu khoảng 1,5 độ lệch chuẩn, chấp nhận được).
- Kết luận: phân vị khớp trong sai số lấy mẫu.
- Ghi chú: `tinh.py` lấy phân vị bằng chỉ số `int(.10*N)` trên dãy đã sắp, không nội suy. Không gây lệch đáng kể ở N này.

Độ nhạy T0 (h = 50, T_R = 43,5, Rg = 0,125):

| T0 | Của tôi (MWth) | Của người làm | Khớp |
|---|---|---|---|
| 15 | 12,700 | 12,7 | Có |
| 20 | 10,472 | 10,5 | Có |
| 25 | 8,244 | 8,2 | Có |

Hệ số theo T0 = 15: 1,000; 0,825; 0,649. ΔT: 28,5; 23,5; 18,5 K, khớp bảng của họ.

Năm 365 ngày thay cho 365,25 ngày chỉ đổi công suất 0,07% (3,9214 thành 3,9241). Không ảnh hưởng.

## 3. Chạy lại mã và so byte

Bản sao ở `scratchpad/r6-kiem/copy/`. Dùng `python3 -I`.

| Việc | Kết quả |
|---|---|
| `python3 -I tinh.py`, mã thoát 0 | `ket-qua.md` giống từng byte tệp đã lưu (SHA-256 09e36f41...aa5d4a0c); `ket-qua-monte-carlo.csv` giống từng byte (SHA-256 c95c7165...be69be0c) |
| `python3 -I kiem_bai_egs.py` với `egs.txt` tôi tự tạo bằng `pdftotext -layout` từ PDF EGS | `egs.txt` của tôi giống từng byte `../nguon-tinh-the-tich/tai-ve/egs.txt` đã lưu. Đầu ra: 18 hàng Bảng 2; trung bình 50,16 (nhỏ nhất 29,26; lớn nhất 73,95); 47 × 2800 = 131600; 50,16 × 2800 = 140437; 19 giếng Bảng 1, 4700–5400 m. Chạy lại với `egs.txt` đã lưu cho đầu ra giống hệt |
| So đầu ra `kiem_bai_egs.py` với tệp đã lưu | Không có tệp đầu ra đã lưu của `kiem_bai_egs.py`. Không so byte được. Các số in ra khớp với số tôi tự tính từ PDF và với `README.md` dòng 11 |

Đọc mã `tinh.py`:
- Đổi đơn vị đúng: ρc × 1e6 (J/cm³/°C sang J/m³/K); A × 1e6 (km² sang m²); h tính bằng m; công suất = Rg·q/(t·365,25·86400)/1e6 ra MW.
- h: `hmin..hmax` = 50..100 m; ô "theo bài" dùng cố định 50 m; Monte Carlo lấy đều 50–100 m.
- T0 = 15 °C cố định, đọc từ CSV; trong sinh bảng độ nhạy T0 được thay 15/20/25.
- A, ρc, T0 cố định trong Monte Carlo (chỉ h, T_R, Rg thay đổi). `ket-qua.md` có nói các đại lượng nào được lấy mẫu ("h lấy đều ...") nhưng không nói rõ A và ρc không đổi.
- Kiểm thể tích nước (V = A·h·φ) dùng h = 50 m, đúng.
- Không có lỗi tính số.

## 4. Kiểm câu chữ

| Khẳng định cần kiểm | Kết quả | Vị trí |
|---|---|---|
| (i) Tầng sâu 140–148 °C chưa có A, h, nên không có cơ sở cho 13,1 MWe | Đúng và nói vừa đủ ("không có cơ sở tính ... hay xác nhận", README nói "không truy được về một phép tính có A, h trong các tài liệu đã mở"). Không viết rằng 13,1 MWe là sai. Chi tiết nhỏ: "140–148 °C" gộp hai nguồn (140 °C của bài WGC, tr. 9–10; 148 °C của thông tin luận án, tr. 1) mà câu viết như thể luận án nêu cả hai. Xem L5 | ket-qua.md:5, 56; README.md:10 |
| (ii) EGS 2018 không tự nhất quán, không dẫn 133.600 MWe | Đúng và đã thận trọng. Không dùng 133.600 làm số của nhóm. Xem L6 về "47" có thể là làm tròn | README.md:11 |
| (iii) Rg 0,05–0,20 cho nhiệt trực tiếp là mở rộng | Có ghi rõ ở bốn nơi, không biến thành khẳng định | thong-so.csv dòng 9; ket-qua.md:59; README.md:24; tinh.py:58 |
| (iv) T0 = 15 °C là giá trị của Hoa Kỳ; độ nhạy | `thong-so.csv` dòng 6 và `README.md` dòng 21 nói rõ là giá trị Hoa Kỳ và nhạy. Trong `ket-qua.md` thì dòng 44 chỉ nói "chưa có giá trị có nguồn cho đồng bằng sông Hồng", không nói thẳng 15 °C là số Hoa Kỳ (dòng 18 chỉ ghi nguồn Circular 790). Xem L4 | ket-qua.md:18, 44, 52 |
| (v) Hai giá trị T0 = 20 và 25 °C là giả định minh họa chưa có nguồn | Có ghi rõ ("phép thử độ nhạy, không phải số liệu ... giả định minh họa, chưa có nguồn"), không biến thành khẳng định, không có câu nào nói T0 thực ở mức đó | ket-qua.md:44 |
| Không có số công suất điện do nhóm tính | Đúng. Chỉ có MWth. 133.600 MWe và 13,1 MWe chỉ xuất hiện như số của nguồn, kèm lời không dùng | toàn bộ |
| Không có câu ngụ ý nhóm lấy mẫu hay đo | Không tìm thấy. "Dự án than", "giếng dân dụng" đều là mô tả nguồn | toàn bộ |
| CLAUDE.md: chỉ gọi là cận trên tích trữ nhiệt, không gọi là tiềm năng khai thác | Không có chỗ nào gọi kết quả là "tiềm năng khai thác". Nhưng cũng không có chỗ nào gọi là "cận trên tích trữ nhiệt". Hai tiêu đề "Nhiệt thu hồi", "Công suất nhiệt trung bình" đọc như tài nguyên khai thác. Xem L3 | ket-qua.md:25–29 |

## 5. Danh sách lỗi và khẳng định quá mức

Không có lỗi tính số. Các điểm sau là lỗi về nguồn và câu chữ.

- **L1 (trung bình, nên sửa trước khi nộp).** Cận trên h = 100 m. `ket-qua.md` dòng 16 và 57, `README.md` dòng 26, `tinh.py` dòng 24 và 56, `thong-so.csv` dòng 4 dẫn "Hình 3" như chỗ bài nêu 100 m. Hình 3 không ghi chiều dày; đọc theo thang thì qp ở chỗ nguồn địa nhiệt dày khoảng 55–60 m. Bài còn viết qp dày 0,6–55 m (tr. 4) và "about 50m" (tr. 9). Chỉ `thong-so.csv` dòng 4 nhắc 0,6–55 m; `ket-qua.md` và `README.md` không nhắc mâu thuẫn. Cận trên 100 m làm gấp đôi cận lớn nhất (49,9 so với khoảng 25 MWth ở h = 50) và kéo P50, P90 lên. Đề nghị: ghi mâu thuẫn trong `ket-qua.md`, bỏ "(Hình 3)" khỏi chỗ dẫn 100 m, và nêu rằng nửa trên của khoảng h dựa vào một câu duy nhất của bài (tr. 8). Nên thêm một ô chạy h = 50–55 m.
- **L2 (nhỏ, nhưng sẽ sai ngay sau lần kiểm này).** `ket-qua.md` dòng 3 và `README.md` dòng 3 vẫn ghi "chưa có agent kiểm". Dòng này được sinh cứng ở `tinh.py` dòng 17, nên sửa ở đó rồi chạy lại. Người kiểm không được sửa các tệp này.
- **L3 (nhỏ, theo quyết định ghi trong CLAUDE.md).** Chưa có nhãn "cận trên tích trữ nhiệt" và chưa tách rõ "có nguồn" với "suy ra". `thong-so.csv` có cột `loai`, nhưng T0 và ρc được ghi `co_nguon` dù là giá trị của Hoa Kỳ, và A, h chưa được ghi là "suy ra" từ số của bài. `ket-qua.md` bảng đầu vào không có cột này. "Nhỏ nhất/lớn nhất" cũng không phải cận thực của đại lượng vật lý: h = 50 m không phải cận dưới thực (bài nêu qp có chỗ dày 0,6 m).
- **L4 (nhỏ).** `ket-qua.md` không nói thẳng T0 = 15 °C là giá trị của Hoa Kỳ (chỉ `README.md` dòng 21 và `thong-so.csv` nói). Mục độ nhạy chỉ đổi T0, không đổi cận T_R; hai ô cận không phản ánh T0.
- **L5 (nhỏ).** Câu "cần được đầu tư thăm dò" đặt trong dấu ngoặc kép (ket-qua.md:5; README.md:10) là bản dịch, không phải câu gốc. Câu gốc (tr. 10) là tiếng Anh và diễn đạt kém: "Is a problem and need to be invested for geothermal exploration". Nên ghi là diễn đạt lại, hoặc dẫn câu gốc. "Tầng 140–148 °C": WGC nói 140 °C (trung bình nhiệt kế K/Na 140,3 °C, từng giếng 121–162 °C); 148 °C chỉ có ở thông tin luận án (tr. 1).
- **L6 (nhỏ).** `README.md` dòng 11 nêu "47 × 2.800 = 131.600, không phải 133.600" như một mâu thuẫn. 133.600 / 2.800 = 47,71 nên có khả năng "47" là làm tròn của 47,7. Mâu thuẫn chắc chắn hơn: trung bình bảng 50,16 khác 47,7 và 18 hàng so với 19 giếng. Cũng có thể thêm: tiêu đề cột cuối của Bảng 2 ghi lẫn "We/Km2" và "MWe/km3".
- **L7 (nhỏ).** Quy tắc 2 của CLAUDE.md đòi ghi phiên bản. `README.md` dòng 16 chỉ ghi "Python 3", không ghi số phiên bản (tôi chạy được trên Python 3.13). Dãy `random` ổn định giữa các bản 3.x với hạt giống số nguyên, nhưng nên ghi phiên bản.
- **L8 (nhỏ).** A, ρc cố định trong Monte Carlo; chưa nói rõ trong `ket-qua.md`. A chỉ là "about 25 km²" suy từ giếng dân dụng, nên bất định thực của A không nằm trong P10–P90.
- **Chưa kiểm được.** Nguồn của Rg (Garg & Combs 2010; OFR 2008-1296 tr. 4) và câu "dưới ngưỡng 100 °C của đề tài" (đó là quyết định trong CLAUDE.md, không phải nguồn khoa học).

## 6. Nhận xét độc lập

- Đầu vào đáng ngờ nhất: h trên 100 m (L1). Thứ hai: T0 = 15 °C của Hoa Kỳ. Với ΔT chỉ 22–35 K, đổi T0 sang 25 °C giảm kết quả 35% ở điểm giữa. Thứ ba: Rg, vì mở rộng từ điện địa nhiệt sang tầng nông có nạp liên tục, chưa có nguồn riêng.
- ρc: với độ rỗng 30% của bài, ρc khoảng 0,7 × 2,5 + 0,3 × 4,18 ≈ 3,0 J/cm³/°C (nhiệt dung nước 4,18 là số tôi dùng để ước lượng, chưa lấy từ nguồn trong `data/`). Vậy ρc = 2,7 thấp hơn khoảng 11%. Theo hướng thận trọng, nhỏ hơn các đầu vào khác.
- Bậc độ lớn: nước riêng trong 375.000.000 m³ chứa khoảng 4,5e16 J (từ 15 đến 43,5 °C, nhiệt dung nước 4,18e6 J/m³/K, số của tôi). q_R điểm giữa (h = 50 m) là 9,6e16 J, gấp khoảng 2,2 lần vì có thêm nhiệt của đá. Hợp lý về bậc độ lớn.
- Ghi chú về Rg: P50 nhiệt thu hồi 1,7e16 J tương đương rút khoảng 0,54 lần thể tích lỗ rỗng 375.000.000 m³ trong 30 năm nếu nước nguội đi 20 K (ước tính của tôi). Chỉ khả thi nếu có nạp liên tục, điều bài có nói (tr. 9) nhưng chưa định lượng. Đây là lý do nên gọi kết quả là cận trên tích trữ nhiệt, không phải sản lượng khai thác.
- Công suất nhiệt trung bình 4–50 MWth (P10–P90: 9–30 MWth) là bậc độ lớn hợp lý cho một vùng 25 km², nhưng chưa có phép kiểm với lưu lượng giếng thực tế.

## 7. Kết luận

**ĐẠT**, kèm điều kiện: sửa L1 (và nên sửa L2, L3, L4) trước khi đưa vào đề cương.

Lý do đạt:
- Mọi đầu vào có nguồn khớp bài và trang (trừ Rg, chưa kiểm được).
- Các cận khớp 4 chữ số có nghĩa với mã riêng của tôi.
- Phân vị Monte Carlo khớp trong sai số lấy mẫu (lệch tối đa 0,5%).
- Độ nhạy T0 khớp.
- `tinh.py` chạy lại ra tệp giống từng byte.
- Không có số công suất điện của nhóm; không có câu ngụ ý lấy mẫu hay đo; các giả định (Rg, T0 = 20/25 °C) được ghi là giả định.

Điều kiện chưa đạt: nguồn của cận trên h = 100 m (L1) bị diễn đạt quá mức so với bài.

Chưa làm: kiểm nguồn của Rg; người trong nhóm kiểm từng con số (quy tắc 9).
