# Kiểm tra độc lập R6 bản 2 (nhiệt tích trữ, Quỳnh Phụ – Hưng Hà)

**Kiểm bởi agent, chưa phải người kiểm.** Người trong nhóm vẫn phải tự kiểm từng con số trước khi đưa vào đề cương.

## 0. Quy trình đã theo

- Mục 2 (đọc nguồn) và mục 3 (tính riêng) làm và ghi vào `scratchpad/r6b-kiem/ban-kiem.md` TRƯỚC khi mở thư mục R6. Mã riêng: `scratchpad/r6b-kiem/tinh-rieng.py` (không sao chép tệp nào của R6).
- Khai thêm: trong lúc tìm nguồn của Rg (sau mục 3), một lệnh grep đã in ra vài dòng của `R5-nhiet-tich-tru-bang/ket-qua.md` và `kiem-tra-ban1.md` của R5; và tôi đọc 3 dòng đầu `kiem-tra-ban1.md` của R6 (chỉ tiêu đề). Tôi không đọc phần còn lại của `kiem-tra-ban1.md` của R6. Việc này xảy ra sau khi xong mục 1–3 nên không ảnh hưởng số tôi tính.
- Không lên mạng.

## 1. Bảng so từng đầu vào với nguồn (tôi tự đọc)

| Đầu vào | R6 ghi | Nguồn, trang PDF, câu gốc (tôi đọc) | Kết quả |
| --- | --- | --- | --- |
| A | 25 km², tr. 1 và 9 | tr. 1: "in an area of about 25 km2 ... hot water of 45oC when drilled to the depths of 70 m". tr. 9: "hot water area with temperature from 37oC to 50oC is about 25 km2" | Khớp |
| T_R | 37–50 °C, tr. 9 | tr. 9 như trên | Khớp |
| h = 50 | tr. 9 | tr. 9: "The thickness of the hot water aquifer (qp) is about 50m" | Khớp |
| h = 55 | tr. 4, "dày 0,6–55 m trên toàn đồng bằng" | tr. 4: "The thickness of qp is from 0.6m to 55m", câu nói chung cho tầng qp ở đồng bằng sông Hồng, không riêng khu này | Khớp. R6 gọi đúng là tối đa của cả đồng bằng |
| h = 100 (đã bỏ) | tr. 8, Hình 3 | tr. 8: "Pleistocene aquifer (qp) with a thickness of up to 100m (Fig. 3)". Hình 3 nằm ở **tr. 4** (tr. 8 chỉ dẫn tới nó). Hình 3 chỉ có trục độ sâu (20, 0, −20, −40, −80, −120 m); không ghi số chiều dày qp (tôi đọc ảnh trang) | Khớp. Bài tự mâu thuẫn: 55 m (tr. 4), 50 m (tr. 9), 100 m (tr. 8) |
| Độ rỗng | 0,30, tr. 9 | tr. 9: "the porosity is about 30%" | Khớp |
| Thể tích | 3,75×10⁸ m³, tr. 9 | tr. 9: "about 375,000,000 m3". Tôi tính 25e6 × 50 × 0,30 = 3,75e8 | Khớp. Với 55 m là 4,125e8, bài không nêu |
| Tầng sâu | Không có A, h; nhiệt độ 140 °C; độ sâu 2,5–3 km (tr. 10) | tr. 10: "temperature of the geothermal can reach 140 oC ... binary cycle ... However, how are the depth and the volume of ... reservoir? Is a problem and need to be invested for geothermal exploration ... possible situated at a depth of 2.5 to 3 km". Không có diện tích, chiều dày, thể tích | Khớp |
| ρc | 2,7 J/(cm³·°C), tr. 20 (PDF 26) | PDF 26 (in tr. 20), pt (1) `qR = pc·a·d·(t − tref)`; "pc ... (2.7 J/cm3 °C)"; đá 2,5, độ rỗng 15% | Khớp |
| T0 = 15 | Circular 790, "không phải giá trị cho đồng bằng sông Hồng" | cùng trang: "tref ... 15 C ... mean annual surface temperature ... assumed to be constant for the entire United States" | Khớp, nhãn đúng |
| T0 = 23,4 | Doan 2010, PDF tr. 4, mục 3.3 | tr. 4: "An average temperature in year of the region is 23.4 C", ngay sau "The area of the Hanoi basin ...". Bài không nói là nhiệt độ không khí hay đất; không nêu Quỳnh Phụ hay Thái Bình trong câu hay đoạn này | Giá trị khớp. Nhãn "vùng bồn Hà Nội" đúng. Việc áp cho Quỳnh Phụ là giả định của nhóm |
| T0 = 27 | Tran & Nguyen 2020, Phụ lục, hàng Thai Binh, "nhiệt độ nước ra" | Bảng 3 (PDF tr. 11): Thai Binh province, loại **F = Fish farming**, 9 kg/s, vào 41 °C, ra 27 °C, 0,527184 MWt, 0,9 kg/s, 1,66194 TJ/yr | Khớp, nhãn "nước xả" đúng. Lưu ý: hàng "Over Vietnam" và "Hanoi city" cũng ra 27 °C, nên đây có vẻ là số quy ước chung, không chắc đo riêng ở Thái Bình. `thong-so.csv` không ghi số trang |
| Rg 0,05–0,20 | Garg & Combs 2010; OFR 2008-1296 | Tôi **không tự kiểm**: hai tài liệu này không có trong `data/`. Circular 790 (PDF tr. 29–32) định nghĩa Rg và dùng 25% cho hồ chứa nước nóng | Không kiểm được. R6 đã ghi là "quyết định", đúng |
| 30 năm | quyết định của nhóm | Không có nguồn | Đúng loại "quyết định" |

Chỗ nguồn **không ghi**: A, h, thể tích của tầng chứa sâu; chiều dày qp trong Hình 3; Rg cho nhiệt trực tiếp; nhiệt độ bề mặt trung bình riêng cho Quỳnh Phụ; ρc cho độ rỗng 30%.

## 2. Bảng so cận và phân vị

Mã riêng dùng ρc = 2,7e6 J/(m³·K), năm = 365,25 ngày, 30 năm.

Cận (tổ hợp nhỏ nhất: h 50, T_R 37, Rg 0,05; lớn nhất: h 55, T_R 50, Rg 0,20):

| T0 | Đại lượng | Tôi: nhỏ nhất | R6: nhỏ nhất | Tôi: lớn nhất | R6: lớn nhất |
| --- | --- | --- | --- | --- | --- |
| 15 | q_R (J) | 7,4250e16 | 7.425e+16 | 1,2994e17 | 1.299e+17 |
| 15 | thu hồi (J) | 3,7125e15 | 3.712e+15 | 2,5988e16 | 2.599e+16 |
| 15 | MWth | 3,921 | 3.9 | 27,45 | 27.4 |
| 23,4 | q_R (J) | 4,5900e16 | 4.590e+16 | 9,8752e16 | 9.875e+16 |
| 23,4 | thu hồi (J) | 2,2950e15 | 2.295e+15 | 1,9750e16 | 1.975e+16 |
| 23,4 | MWth | 2,424 | 2.4 | 20,86 | 20.9 |
| 27 | q_R (J) | 3,3750e16 | 3.375e+16 | 8,5388e16 | 8.539e+16 |
| 27 | thu hồi (J) | 1,6875e15 | 1.688e+15 | 1,7078e16 | 1.708e+16 |
| 27 | MWth | 1,783 | 1.8 | 18,04 | 18.0 |

Cả 18 số cận khớp 4 chữ số có nghĩa (chỉ khác ở chữ số làm tròn cuối của 3,7125e15 → 3.712e15, cách làm tròn của Python).

Monte Carlo (tôi: hạt 777123, N = 200000, numpy; R6: hạt 20261114, N = 100000, `random`). Công suất MWth:

| T0 | Tôi P10 / P50 / P90 | R6 P10 / P50 / P90 (số lẻ từ J) | Lệch tương đối |
| --- | --- | --- | --- |
| 15 | 6,785 / 13,08 / 20,29 | 6,850 / 13,13 / 20,27 | +1,0% / +0,4% / −0,1% |
| 23,4 | 4,674 / 9,053 / 14,79 | 4,732 / 9,08 / 14,77 | +1,2% / +0,3% / −0,1% |
| 27 | 3,729 / 7,290 / 12,47 | 3,774 / 7,30 / 12,45 | +1,2% / +0,1% / −0,2% |

Để biết sai số lấy mẫu, tôi chạy 30 hạt khác (N = 200000): độ lệch chuẩn của P10 khoảng 0,006–0,009 MW, của P50 khoảng 0,01–0,015, của P90 khoảng 0,011–0,016. Trung bình 30 hạt: P10 = 6,81 / 4,70 / 3,75; P50 = 13,10 / 9,06 / 7,30; P90 = 20,28 / 14,78 / 12,46. Với N = 100000 (như R6), độ lệch chuẩn của P10 ở T0 = 15 là 0,015.

Nhận xét: P50 và P90 của R6 khớp trong sai số lấy mẫu (P50 ở mức 2σ). **P10 của R6 cao hơn trung bình khoảng 0,04 MW (khoảng 2,9σ)**. Hạt 20261114 rơi vào cái đuôi này, và ba kịch bản dùng chung một hạt nên lệch cùng chiều. Đây là nhiễu lấy mẫu, không phải lỗi mã (xem mục 3). Sai khác 0,6% ở P10, không đổi bậc hay kết luận. Khi in một chữ số thập phân, R6 ghi P10 = 6,9 còn tôi ra 6,8 (T0 = 15).

Độ nhạy T0 (P50 MWth): 13,1 → 9,1 → 7,3 khi T0 = 15 → 23,4 → 27; giảm 31% và 44% so với T0 = 15. Cận nhỏ nhất giảm 54% (3,9 → 1,8), cận lớn nhất giảm 34% (27,4 → 18,0). R6 nói "nhạy với T0": đúng, và bảng của R6 đã cho đủ số.

Thể tích: A × h × độ rỗng = 3,75e8 m³ (h = 50), khớp bài. `tinh.py` tự kiểm và in "Khớp".

## 3. Kết quả chạy lại

- `tinh.py` chạy bằng `python3 -I tinh.py` trong bản sao ở scratchpad (`cp/r6/`): thoát mã 0. `ket-qua.md` và `ket-qua-monte-carlo.csv` tạo lại **giống từng byte** (`cmp`) với tệp đã lưu.
- `kiem_bai_egs.py`: `egs.txt` có sẵn ở `results/nguon-tinh-the-tich/tai-ve/`; tôi vẫn tự tạo lại bằng `pdftotext -layout` từ bài EGS, và nó giống tệp có sẵn (`diff -q` không khác). Kết quả: 18 hàng Bảng 2; trung bình cột cuối 50,16 (nhỏ nhất 29,26, lớn nhất 73,95); 47 × 2800 = 131600 so với bài nêu 133.600; 133600 / 2800 = 47,71; trung bình × 2800 = 140437; 19 giếng ở Bảng 1, độ dày trầm tích 4700–5400 m. Khớp với README.md:17.
- Đọc mã: đổi đơn vị đúng (2,7 J/cm³ × 1e6 = J/m³; km² × 1e6; giây/năm = 365,25 × 86400; MW = W / 1e6). Chiều dày h lấy từ hai cận 50–55 m, không có hệ số nào lạ. Phân vị lấy theo chỉ số của dãy đã sắp, đúng. `V` (kiểm thể tích) chỉ dùng h nhỏ nhất, không phải lỗi. Cùng một hạt cho cả ba kịch bản T0 (số ngẫu nhiên dùng chung), hợp lý cho so sánh nhưng làm sai lệch lấy mẫu cùng chiều.
- Tôi đọc bài EGS 2018 (`egs.txt`): "47 MWe x 2800 km2 = 133,600 MWe", "from 3 to 7 km", 19 giếng đến 1.200 m, 3,37 W/mK, 35,9 K/km, 118 mW/m², khớp với README.md:17. Bản thông tin luận án nêu "1480C" và "13,1 MWe trong thời gian 30 năm"; phần tóm tắt không có diện tích hay chiều dày cho tầng sâu.

## 4. Kiểm câu chữ

| Mục hỏi | Nhận định |
| --- | --- |
| (i) Tầng sâu không có A, h, nên không có cơ sở cho 13,1 MWe | Đúng và nói đúng (ket-qua.md:5 và :58; README.md:16). Không có số công suất điện nào do nhóm tính. Chỉ nhắc 13,1 MWe như số của luận án |
| (ii) EGS 2018 | Đúng: 50,2 so với 47,7; 18 hàng so với 19 giếng; không dẫn 133.600 MWe làm kết quả (README.md:17). **Nhỏ:** 47,71 làm tròn là 48, nên "47" là cắt bớt chứ không phải làm tròn thông thường (README.md:17 "làm tròn") |
| (iii) Ba T0 | Nhãn đúng với nguồn: 15 = Hoa Kỳ (tinh.py:17); 23,4 = nhiệt độ trung bình năm vùng bồn Hà Nội (tinh.py:18); 27 = nhiệt độ nước xả khi sưởi ao cá (tinh.py:19). Hai điểm cần thêm: Doan không nói Quỳnh Phụ thuộc vùng này, không nói không khí hay đất; 27 °C có ở cả ba hàng của bảng nên có thể là số quy ước |
| (iv) h 50–55 | Bỏ 100 m có thể bào chữa: không có số trong Hình 3, bài tự mâu thuẫn. Nhưng 100 m là câu duy nhất nói riêng về khu nghiên cứu (tr. 8), còn 55 m là của cả đồng bằng (tr. 4), nên không thể nói 55 m là cận trên của khu. Nói đủ rằng khoảng rất hẹp (ket-qua.md:58, README.md:31). **Thiếu:** chưa định lượng. Nếu h = 100 m thì mọi kết quả tăng gần gấp đôi (ví dụ T0 = 23,4, cận lớn nhất 37,9 MWth thay vì 20,9) |
| (v) "cận trên tích trữ nhiệt" | **Quá mức** (xem lỗi 1) |
| Có nguồn / của Hoa Kỳ | "có nguồn" cho A, h, T_R đúng. Cột loại "co_nguon" của ba T0 đúng về giá trị, nhưng vai trò T0 là lựa chọn của nhóm, không phải của nguồn (đã ghi ở ghi chú) |
| Ngụ ý nhóm lấy mẫu hoặc đo | Không thấy. Ghi "suy từ các giếng dân dụng" (thong-so.csv:3), không nói nhóm khoan hay đo. Phần EGS nói rõ là dữ liệu dự án than |

## 5. Danh sách lỗi và khẳng định quá mức

1. **Mức vừa. "Cận trên tích trữ nhiệt" quá mức.** `ket-qua.md:5`, `tinh.py:22`, `README.md:9`. Lý do: (a) 100 m (tr. 8) bị bỏ, nên theo chính bài thì có giá trị lớn hơn; (b) ρc = 2,7 ứng với độ rỗng 15%, còn tầng này 30%; tính lại (đá 2,5; nước 4,18) ra khoảng 3,0, cao hơn khoảng 11% (tôi tự tính, nguồn không ghi); (c) chính `ket-qua.md:26` nói hai cột "không phải khoảng tin cậy hay cận thực". CLAUDE.md (ghi chú 14/11) buộc gọi kết quả là "cận trên tích trữ nhiệt", nên không đề nghị bỏ cụm này. Đề nghị giữ cụm đó và thêm một câu: "cận trên" chỉ đúng trong khoảng đầu vào đã chọn (h 50–55 m, ρc của Hoa Kỳ, Rg 0,05–0,20), không phải cận chặt; đây không phải tiềm năng khai thác.
2. **Mức vừa. P50 = 13,1 MWth (T0 = 15) trùng chữ số với 13,1 MWe của luận án.** `ket-qua.md:48`. Đó là trùng ngẫu nhiên, khác loại (nhiệt khác điện) và khác tầng (nông khác sâu). Người đọc có thể hiểu là xác nhận. Đề nghị thêm một câu cảnh báo.
3. **Nhỏ.** `README.md:17`: "47" là 47,71 bị cắt, không phải làm tròn; nên ghi "cắt bớt hoặc làm tròn xuống".
4. **Nhỏ.** `input/thong-so.csv:12`: không ghi số trang của bảng (PDF tr. 11). Cùng dòng nên ghi là nhiệt độ nước ra khai báo, có vẻ là số quy ước chung (3 hàng cùng 27 °C).
5. **Nhỏ.** `input/thong-so.csv:11`: nên ghi rằng bài Doan không nêu Quỳnh Phụ trong vùng 23,4 °C và không nói là không khí hay đất.
6. **Nhỏ.** `ket-qua.md:58`, `README.md:31`: nêu khoảng 50–55 m hẹp nhưng chưa nêu hệ quả của 100 m (gần gấp đôi).
7. **Nhỏ.** `README.md:3` và `ket-qua.md:3` còn ghi "bản 2 chưa có agent kiểm"; cần cập nhật sau khi tệp này được đưa vào.
8. **Thông tin, không phải lỗi.** P10 Monte Carlo của R6 cao hơn trung bình khoảng 0,6% do hạt 20261114 (khoảng 2,9σ). Nên ghi hai chữ số có nghĩa hoặc tăng N.
9. **Không kiểm được.** Rg 0,05–0,20 (thong-so.csv:9): tài liệu nguồn không có trong `data/`.

Không thấy: số công suất điện do nhóm tính; số sai trong bảng; lỗi đơn vị; lỗi tái lập tệp.

## 6. Nhận xét độc lập

- **Đầu vào đáng ngờ nhất:** chiều dày h. Bài có ba số (50, 55, 100 m) và hình không ghi số; mọi kết quả tỉ lệ thuận với h. Kế tiếp là T0 (ảnh hưởng tới 44% ở P50) và Rg (ảnh hưởng ×4 giữa hai cận, mở rộng từ điện địa nhiệt). Dùng T_R tới 50 °C cho cả 25 km² cũng lạc quan, vì 25 km² là cả dải 37–50 °C, trung bình thấp hơn 50.
- **Bậc độ lớn:** hợp lý. q_R cỡ 10¹⁷ J cho 25 km² × 50 m. Nhiệt thu hồi trong 30 năm cỡ 10¹⁵–10¹⁶ J, tương đương vài đến vài chục MWth. Khi so, Bảng 3 của Tran & Nguyen cho cả Việt Nam 17,6 MWt và hàng Thái Bình 0,53 MWt; P50 cỡ 7–13 MWth lớn gấp chục lần mức đang dùng ở Thái Bình, hợp lý cho một tầng chưa khai thác. Nhưng đây là nhiệt trong đá và nước, còn nhiệt dùng được trực tiếp phụ thuộc lưu lượng nạp (bài nói nước được nạp liên tục từ đới sâu, tr. 9), nên không thể coi là công suất khai thác.
- T0 = 27 °C (nhiệt độ xả) hợp lý về vật lý hơn 15 °C cho dùng trực tiếp, vì nhiệt dưới nhiệt độ xả không thu được. Điều này nên được nói trong ket-qua.md.

## 7. Kết luận: **ĐẠT, kèm điều kiện sửa nhẹ**

Lý do đạt: mọi đầu vào khớp nguồn và trang; 18 số cận khớp 4 chữ số có nghĩa; phân vị Monte Carlo cùng bậc và khớp trong sai số lấy mẫu (trừ P10 lệch 0,6%, đã nêu); chạy lại `tinh.py` giống từng byte; `kiem_bai_egs.py` ra đúng số trong README; không có số công suất điện do nhóm tính; các giới hạn (tầng sâu, EGS, T0, h hẹp) đều nêu thật.

Điều kiện: sửa lỗi 1 (giữ cụm "cận trên" theo quy định của chủ dự án nhưng ghi rõ nó chỉ đúng trong khoảng đầu vào đã chọn), lỗi 2 (cảnh báo 13,1), và nên sửa 3–7. Kiểm bởi agent, chưa phải người kiểm.
