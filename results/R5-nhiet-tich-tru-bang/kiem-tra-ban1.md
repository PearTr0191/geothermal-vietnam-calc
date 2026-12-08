# R5: kiểm độc lập (Bang, Quảng Bình)

**Kiểm bởi agent, chưa phải người kiểm.** Không lên mạng. Không sửa tệp nào khác trong thư mục R5.

Quy trình: tôi làm mục 2 và 3 (tìm đầu vào ở nguồn gốc, tính bằng mã riêng) và ghi vào `scratchpad/r5-kiem/ban-kiem.md` TRƯỚC khi mở thư mục R5. Không mở sớm. Trước đó tôi chỉ liệt kê thư mục `results/nguon-bang-cuoi/tai-ve/` để lấy hai nguồn Garg & Combs và OFR 2008-1296. Mã riêng: `scratchpad/r5-kiem/tinh-kiem.py` và `se.py` (không sao chép tệp nào của R5).

Đường dẫn scratchpad: `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r5-kiem/`.

## Kết luận

**ĐẠT** về phép tính và nguồn của các đầu vào số. Lý do:
- Chạy lại `tinh.py` cho kết quả giống từng byte.
- Mọi cận khớp tới 4 chữ số có nghĩa với phép tính riêng.
- Phân vị Monte Carlo khớp trong sai số lấy mẫu.
- Không có số công suất điện nào do nhóm tính.
- Tất cả giá trị đầu vào có nguồn đều khớp trang và câu gốc.

Nhưng có **4 chỗ câu chữ hoặc nguồn gốc cần sửa** (mục "Lỗi và khẳng định quá mức"). Không chỗ nào làm đổi con số. Chỗ nghiêm trọng nhất: (1) README nói đã "tìm được nguồn cho A và h" trong khi h không có nguồn; (2) nguồn của 27,8 °C ghi là "Hình 8" nhưng không xác minh được, trong khi cùng số này có trong Garg & Combs.

## 1. So từng đầu vào với nguồn

Trang theo trang tạp chí (quy ước đề bài). Cột "Người làm" lấy từ `input/thong-so.csv` và `README.md`.

| Đầu vào | Tôi tìm được | Người làm | Khớp? |
| --- | --- | --- | --- |
| ρc | 2,7 J/cm³/°C, "rock plus water"; đá 2,5, độ rỗng 15%. Circular 790 tr. 20 (PDF 26) | 2,7, "trang PDF 26" | Khớp. Người làm chỉ ghi trang PDF, không ghi tr. 20 của tạp chí |
| Phương trình | qR = pc·a·d·(t − tref), tref = 15 °C, "mean annual surface temperature ... assumed constant for the entire United States". Cũng tr. 20 | Cùng dạng; T0 = 15 °C | Khớp |
| Chiều dài | "kéo dài khoảng 1,5km theo tuyến B-B'" (Doan 2015 tr. 53) và "kéo dài 1,5km từ điểm nước nóng Bang về phía tây nam" (tr. 54) | 1,5 km, tr. 54 | Khớp |
| Bề rộng thấp | "chiều rộng 0,5km" (tr. 54); tr. 53: "theo tuyến C-C' ... chỉ khoảng 0,5 km". Đây là kích thước **thiết diện** | 0,5 km, tr. 54 | Khớp |
| Bề rộng cao | "1.3 km wide" ở Tran Anh Vu 2016 tr. 405 và tr. 406 (cấu trúc vận tốc 6,0–6,2 km/s trong đá cứng, ở nam suối Bang hơn 2 km, "may be related to ... fracture zone") | 1,3 km, tr. 405 | Khớp. Người làm đã nêu đây là cấu trúc khác với cấu trúc điện trở suất |
| Đỉnh | "clay cap detected at depth about 2-3 km" (Tran 2017 tr. 295) | 2–3 km, tr. 295 | Khớp. Bài 2015 tr. 54 ghi lớp sét "khoảng 2 km" |
| Đáy | "bottom boundary reaching the depth up to 6-7 km" (tr. 295) | 6–7 km, tr. 295 | Khớp |
| T_R | "167-200°C at the depth >2 km" (tr. 289, tóm tắt; tr. 298 ">167-200°C") | 167–200 °C, tr. 289 | Khớp. Lưu ý thân bài tr. 293 ghi Na-K-Ca 167–221 °C và trung bình 210 °C, nên 200 không phải cận trên rộng nhất của bài |
| Rg | Garg & Combs tr. 2–3: "from 0 to 0.20" và "minimum ... chosen to be 0.05, rather than 0". OFR tr. 10: "approximately 0.05 to 0.2"; tr. 4: "range for Rg from 0.05 to 0.2" (GeothermEx, California và Nevada). Đánh giá riêng của OFR dùng **0,08–0,2** (tr. 12) | 0,05–0,20; Garg & Combs, OFR tr. 4; "quyết định" | Khớp. Ghi chú trong csv đúng: 0,05 là lựa chọn |
| Phương trình OFR | OFR tr. 4, phương trình 1, qR = C·V·(TR − T0) | "tr. 4" | Khớp |
| T0 = 15 °C | Circular 790 tr. 20 | Circular 790, PDF 26 | Khớp (giá trị của Hoa Kỳ) |
| T0 = 27,8 °C | Không có trong Tran 2017. Số 27,8 °C có trong **Garg & Combs tr. 3**: "an average surface temperature of 27.8°C" (ví dụ Nevada). Hình 8 bài 2017 (tr. 298): đường 24/11/2014 bắt đầu khoảng 28 °C ở mặt, đường 09/05/2015 khoảng 26,5 °C. Trục chia 2 °C, không đọc được tới 0,1 °C | "Đọc từ Hình 8 ... 24/11/2014 ... giả định" | **Không xác minh được** nguồn gốc. Xem lỗi 2 |
| 30 năm | Không có trong nguồn Bang. Nhóm tự chọn | "quyết định" | Khớp |
| ν = 0,4 (Circular 790) | Có: "for hot-water systems a representative value of 0.4 was chosen" | README, ket-qua.md:49 | Khớp |
| 3–4 MWe | Tran 2017 tr. 298: "exploitation capacity estimated in a range of 3-4 MWe", lưu lượng 40 l/s, đồ thị Chandrasekharam 2008 | ket-qua.md:50 | Khớp |

Chỗ nguồn **không ghi**: chiều dày tầng chứa; thể tích; diện tích mặt bằng; Rg cho Bang; ρc cho Bang; nhiệt độ bề mặt trung bình ở Bang. Người làm đã nêu phần lớn (ket-qua.md:45–47), trừ nhiệt độ bề mặt trung bình ở Bang.

## 2. So cận và phân vị

Công suất dùng năm 365,25 ngày (như `tinh.py:8`). Dùng 365 ngày thì lớn hơn 0,07%.

Cận (không ngẫu nhiên):

| Đại lượng | Tôi | Người làm | Khớp (4 chữ số có nghĩa) |
| --- | --- | --- | --- |
| q_R min/max, T0 = 15 (J) | 9,234e17 / 4,870125e18 | 9.234e+17 / 4.870e+18 | Khớp |
| Nhiệt thu hồi min/max, T0 = 15 (J) | 4,617e16 / 9,74025e17 | 4.617e+16 / 9.740e+17 | Khớp |
| Công suất min/max, T0 = 15 (MWth) | 48,77 / 1028,8 | 48.8 / 1028.8 | Khớp (48,8 ở 3 chữ số có nghĩa) |
| q_R min/max, T0 = 27,8 (J) | 8,4564e17 / 4,533165e18 | 8.456e+17 / 4.533e+18 | Khớp |
| Nhiệt thu hồi min/max, T0 = 27,8 (J) | 4,2282e16 / 9,06633e17 | 4.228e+16 / 9.066e+17 | Khớp |
| Công suất min/max, T0 = 27,8 (MWth) | 44,66 / 957,65 | 44.7 / 957.6 | Khớp |

Monte Carlo. Tôi dùng hạt giống 777 (numpy, N = 200000, A = 1,5 × w, w ~ U(0,5; 1,3); h = đáy − đỉnh, đáy ~ U(6;7), đỉnh ~ U(2;3); T_R ~ U(167;200); Rg ~ U(0,05;0,2)). Tôi còn chạy 40 hạt giống (100–139) để đo sai số lấy mẫu, và một lần N = 1e7 làm chuẩn.

| T0, đại lượng | P10 / P50 / P90 tôi (hạt giống 777) | Chuẩn N = 1e7 | Người làm (hạt giống 20261114, N = 1e5) |
| --- | --- | --- | --- |
| 15, q_R (EJ) | 1,5543 / 2,4249 / 3,4105 | 1,5532 / 2,4228 / 3,4096 | 1,5578 / 2,4274 / 3,4130 |
| 15, nhiệt thu hồi (EJ) | 0,14262 / 0,28402 / 0,50870 | 0,14191 / 0,28379 / 0,50907 | 0,14204 / 0,28419 / 0,50903 |
| 15, công suất (MWth) | 150,65 / 300,00 / 537,33 | 149,89 / 299,76 / 537,72 | 150,04 / 300,18 / 537,67 |
| 27,8, q_R (EJ) | 1,4349 / 2,2397 / 3,1544 | 1,4337 / 2,2375 / 3,1539 | 1,4382 / 2,2420 / 3,1575 |
| 27,8, nhiệt thu hồi (EJ) | 0,13170 / 0,26242 / 0,47036 | 0,13100 / 0,26214 / 0,47054 | 0,13113 / 0,26250 / 0,47044 |
| 27,8, công suất (MWth) | 139,11 / 277,19 / 496,83 | 138,37 / 276,89 / 497,02 | 138,51 / 277,27 / 496,91 |

Sai số lấy mẫu giữa các hạt giống (N = 200000): khoảng 0,12–0,19% (một độ lệch chuẩn). Giá trị của người làm cách chuẩn N = 1e7 không quá 0,3%, trong sai số của N = 1e5. Kết luận: khớp.

Tôi cũng thử cách hiểu khác của "phân bố đều" (A ~ U(0,75; 1,95), h ~ U(3;5) trực tiếp). P50 công suất là 298,0 (T0 = 15) và 275,3 (T0 = 27,8) MWth, chênh dưới 1% so với cách của người làm. Kết luận không phụ thuộc cách hiểu.

## 3. Chạy lại `tinh.py`

Sao `tinh.py` và `input/` sang `scratchpad/r5-kiem/rerun/`, chạy `python3 -I tinh.py`. Thoát mã 0.
- `cmp ket-qua.md`: **giống từng byte** (md5 d2e09123d0ada5a9f81e25cffcbab297).
- `cmp ket-qua-monte-carlo.csv`: **giống từng byte** (md5 daee60b704ccafcbde06a29041f7c7b2).

Đọc mã:
- `tinh.py:10`: ρc = 2,7 × 1e6 J/(m³·K). Đúng (1 m³ = 1e6 cm³; °C và K cùng khoảng).
- `tinh.py:11`: A km² × 1e6 sang m²; h km × 1e3 sang m. Đúng.
- `tinh.py:8,12`: năm = 365,25 × 86400 s; công suất = Rg·q/(30 năm)/1e6 MW. Đúng.
- `tinh.py:15`: h_min = đáy_min − đỉnh_max = 6 − 3; h_max = đáy_max − đỉnh_min = 7 − 2. Đúng.
- `tinh.py:14,16`: ghép cận cùng phía (tất cả nhỏ nhất, tất cả lớn nhất). Đúng và được nêu rõ ở ket-qua.md:19.
- `tinh.py:49–50`: Monte Carlo lấy A = dài × rộng, h = đáy − đỉnh với hai biến đều độc lập. Chiều dài cố định (1,5, 1,5). Chấp nhận được. Hiệu hai biến đều cho h phân bố hình tam giác. Không nêu rõ trong ket-qua.md:32. Ảnh hưởng nhỏ (thử trên).
- `tinh.py:54`: phân vị lấy `xs[int(.10*N)]` trên mảng đã sắp. Đúng.
- `tinh.py:65–66`: gõ nhầm "Chiều chày" rồi sửa bằng `replace`. Chỉ là vụng, kết quả đúng.

## 4. Lỗi và khẳng định quá mức

Không có lỗi số. Chỉ có lỗi câu chữ và nguồn gốc.

1. **README.md:5** (mức: trung bình). "Quy tắc 5 ... được dỡ vì tìm được nguồn cho A và h ở Bang." Quá mức. Không bài nào ghi chiều dày; h là hiệu hai độ sâu suy ra (README.md:21 và ket-qua.md:12 tự nói vậy). A là tích của hai số từ hai bài, trong đó một số là thiết diện 2D. Nên viết: "tìm được nguồn cho các độ sâu và kích thước thiết diện; chiều dày và diện tích là suy ra".
2. **`input/thong-so.csv` dòng T0_kb_b; README.md:23; ket-qua.md:26 và 39** (mức: trung bình). Nguồn "đọc từ Hình 8" không xác minh được. Hình 8 trục chia 2 °C, chỉ đọc được "khoảng 28 °C" ở mặt (24/11/2014) và "khoảng 26,5 °C" (09/05/2015). Số 27,8 trùng đúng số trong Garg & Combs tr. 3 (ví dụ Nevada). Ngoài ra nhiệt độ ở mặt của một lỗ khoan 250 m ngay sau khi khoan không phải nhiệt độ bề mặt trung bình năm. Csv đã ghi "giả định", việc đó đúng; nhưng nên bỏ câu nói số này đọc từ Hình 8, hoặc dùng "khoảng 28 °C" và nói rõ không phải nhiệt độ trung bình năm.
3. **ket-qua.md:46; README.md:31; tinh.py:59** (mức: nhỏ đến trung bình). "Bài MT 2015 lại đề xuất lớp dẫn điện ở 1,5–3 km là tầng chứa, trái với cách hiểu của bài 2017". Chỉ đúng cho phân tích 1D sơ bộ (Doan 2015 tr. 51). Kết quả 2D cùng bài (tr. 54, mục 4.2 (i)) coi lớp dẫn điện ở "khoảng 2 km" là "lớp (mũ) sét", cùng cách hiểu với bài 2017. Câu hiện tại không ghi trang và bỏ phần sau. Nên sửa thành: bài 2015 tr. 51 (1D) đề xuất lớp dẫn là tầng chứa; tr. 54 (2D) coi là mũ sét.
4. **ket-qua.md:66 (tinh.py:71)** (mức: nhỏ). "P50 ... cao hơn nhiều lần con số đó" vừa nói không so trực tiếp vừa so. "Nhiều lần" là nói giảm: 277–300 MWth so với 3–4 MWe là khoảng 70–100 lần (hai bậc độ lớn). Câu "Chưa giải thích được chênh lệch" là đúng và nên giữ.
5. **Giới hạn thiếu** (ket-qua.md mục Giới hạn). Nên thêm:
   - Độ dày 3–5 km áp cho thể tích "tầng chứa" khác xa quy ước trong Garg & Combs tr. 3: giai đoạn thăm dò nên xem độ dày trong khoảng khoảng 100–2000 m (ví dụ min 305 m). Rg 0,05–0,2 áp vào cả khối 3–5 km mà chưa chắc đã có thấm.
   - Đáy 6–7 km và T_R 167–200 °C không nhất quán nội bộ: Hình 9 bài 2017 vẽ đường đồng nhiệt 300 °C trong vùng "reservoir". Dùng một T_R cho cả khối dày 3–5 km là đơn giản hóa.
   - Cận trên T_R 200 °C lấy ở tóm tắt; thân bài tr. 293 có tới 221 °C (210 °C trung bình).
6. **Nhỏ.** README ghi trang PDF cho Circular 790 trong khi các nguồn khác ghi trang tạp chí (tr. 20 của tạp chí, PDF 26). README.md:35 dẫn 13,1 MWe của bản thông tin luận án; tôi thấy số này trong tệp (dòng 36 và 129 của bản chữ), chưa kiểm phần "Thái Bình". Đây là số của nguồn, không do nhóm tính.

7. **Mâu thuẫn với CLAUDE.md** (mức: cần người quyết). `CLAUDE.md`, quy tắc 5, vẫn ghi "không tính và không viết bất kỳ con số tiềm năng Q_HIP hay Pe nào" vì A và h chưa có nguồn. README.md:5 nói quy tắc này đã được chủ dự án dỡ. Tôi không có bằng chứng nào về việc dỡ đó trong tệp mà tôi được xem, và h vẫn không có nguồn trực tiếp (lỗi 1). Người trong nhóm cần xác nhận việc dỡ quy tắc bằng văn bản, hoặc sửa CLAUDE.md. Theo quy tắc 9, người trong nhóm phải tự kiểm từng con số trước khi đưa vào đề cương; kiểm của agent này không thay được bước đó. Theo quy tắc 8, phần chưa xác minh và giả định của lần kiểm này: nguồn của 27,8 °C; cách hiểu "phân bố đều" cho A và h; việc hai cấu trúc 0,5 km và 1,3 km có phải một hay không; dải đáy 6–7 km có phải là đáy tầng chứa hay không.

Đã kiểm và không thấy vấn đề:
- Không có khẳng định A, h là chắc chắn. Có nói rõ hai cấu trúc ở hai bài có thể không phải một (csv, ket-qua.md:45, README.md:30).
- ρc Hoa Kỳ được nêu rõ là của Hoa Kỳ (ket-qua.md:47).
- MWth và MWe được phân biệt rõ. Không có số công suất điện do nhóm tính; mọi "MWe" trong thư mục R5 đều dẫn nguồn (3–4 MWe của bài Bang, 13,1 MWe của bản thông tin luận án).
- Không có câu nào ngụ ý nhóm đã lấy mẫu hay đo. "Đo" chỉ dùng cho các bài gốc.
- Câu so với "3–4 MWe" (tr. 298) đúng về nội dung (tác giả bài, đồ thị nhiệt độ–lưu lượng, 40 l/s, không phải kết quả của nhóm); lỗi chỉ ở độ mạnh của chữ "nhiều lần" (lỗi 4).
- ket-qua.md:3 tự khai "chưa có agent kiểm; chưa có người kiểm". Sau lần kiểm này nên cập nhật thành "đã có agent kiểm (tệp kiem-tra.md); chưa có người kiểm".

## 5. Nhận xét độc lập

- **Bậc độ lớn.** P50 công suất nhiệt khoảng 277–300 MWth, so với 3–4 MWe của bài Bang. Kiểm thô bằng chính dữ kiện của bài: 40 l/s ở 167–200 °C, cp khoảng 4,2 kJ/(kg·K), T0 = 15 °C cho khoảng 25–31 MWth. Với hiệu suất 10–15% thì ra khoảng 3–4 MWe, nhất quán với bài. Như vậy P50 của phương pháp thể tích cao hơn công suất nhiệt hàm ý bởi bài khoảng **10 lần** (và khoảng 75–100 lần so với con số MWe). Không hợp lý để dùng P50 làm công suất khai thác thực; hợp lý để coi nó là tích trữ nhiệt của cả khối nếu khối đó đúng như giả định.
- **Đầu vào đáng ngờ nhất: h (3–5 km).** Đây là hiệu hai độ sâu của bài (đỉnh mũ sét, đáy "tầng chứa"), không phải độ dày tầng chứa thấm nước. Nó nhân thẳng vào kết quả, cộng thêm hai lần ở Rg. Đứng thứ hai: A (hai số từ hai cấu trúc khác loại, một số là thiết diện 2D; tỷ số 2,6). Thứ ba: Rg (tỷ số 4, và là lựa chọn). T_R và T0 ít ảnh hưởng (tỷ số 1,2).
- **Mức bất định.** Tích các tỷ số cận trên/cận dưới khoảng 21; P10–P90 của công suất khoảng 3,6 lần. Khoảng này chỉ phản ánh độ rộng của đầu vào, không phải xác suất đúng của thực tế.
- Với kết quả này, câu "có thể dùng như một cận trên tích trữ nhiệt của khối được mô tả trong các bài, chưa phải tiềm năng khai thác" là đủ; không nên viết gì mạnh hơn.
