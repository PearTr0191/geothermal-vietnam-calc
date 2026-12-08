# Kiểm tra độc lập: CO3/HCO3 (Bảng 2) và kịch bản bỏ mẫu gắn cờ (R3)

Trạng thái: kiểm bởi agent, chưa phải người kiểm. Quý và người trong nhóm vẫn phải tự kiểm từng con số.

Thứ tự làm: tôi tự tính A và B trước (mã `kiemA.py`, `kiemB.py`, kết quả `ban-kiem.md` trong scratchpad `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r3-kiem3/`). Sau đó mới mở `results/R3/co3/` và `results/R3/kich-ban/` để so.

## Kết luận: đạt

Mọi số của người làm trùng số của tôi. Hai mã chạy lại cho tệp trùng từng byte. Không thấy chỗ áp sai quy tắc. Còn vài chỗ câu chữ và thiếu sót nhỏ, ghi ở mục "Lỗi và khẳng định quá mức". Không có lỗi số.

## Đầu vào của A

- Đối chiếu 24 hàng CO3 và HCO3 của `nhap-A/bang2.csv` với ảnh trang PDF 5 (300 dpi). Khớp hết 24 hàng, kể cả ba ô CO3 trống (M33, M36, M53) và nhãn "M!8" in trong bảng.
- `tinh2/input/bang2.csv` (đầu vào của mã co3) giống từng byte `nhap-A/bang2.csv`.
- Nguyên tử khối lấy từ `data/ciaaw-atomic-weights.html`, trung điểm khoảng: H 1,007975; C 12,0106; O 15,9994. Trùng giá trị trong `co3_ty_le.py` dòng 5.
- Bảng 2 có 24 hàng, không có hàng M02, M15, M21 và các mẫu khác. Tôi dùng đúng 24 hàng này.

## A. So số (CO3 và HCO3)

| Đại lượng | Của tôi | Của người làm (`co3-ty-le.md`) | Khớp |
| --- | --- | --- | --- |
| Tỉ lệ kỳ vọng (M_CO3/2)/M_HCO3 | 0,4917 | 0,4917 (dòng 3) | có |
| Số mẫu có cả hai cột | 21 | 21 (dòng 29) | có |
| mg/mg trung vị | 0,487 | 0,487 | có |
| mg/mg nhỏ nhất | 0,401 (M11) | 0,401 | có |
| mg/mg lớn nhất | 0,587 (M31) | 0,587 | có |
| meq/meq trung vị | 0,991 | 0,991 | có |
| meq/meq nhỏ nhất, lớn nhất | 0,816 (M11), 1,193 (M31) | 0,816, 1,193 | có |
| Số mẫu meq trong 0,9–1,1 | 18 trên 21 | 18 trên 21 (dòng 30) | có |
| Mẫu ngoài khoảng | M11 0,816; M24 1,112; M31 1,193 | cùng ba mẫu trong bảng | có |
| Khoảng pH của 21 mẫu | 5,5 đến 7,8 | 5,5 đến 7,8 (dòng 31) | có |
| 21 hàng trong bảng từng mẫu | so từng hàng | trùng đến 3 chữ số | có |

### Kết luận của A: đứng vững ở mức nào

- Dữ liệu ủng hộ giả thuyết. 18 trên 21 mẫu có tỉ lệ meq trong ±10% quanh 1. Trung vị 0,991.
- Đây chỉ là suy luận từ dữ liệu. Báo cáo không nói CO3 nghĩa là gì. Bảng 1 (tr. 402) chỉ nói CO3 và HCO3 cùng được chuẩn độ trên mẫu Ru.
- Giới hạn:
  - Ba mẫu lệch quá 10% (M11, M24, M31). Chưa giải thích được. Có thể do sai số in, làm tròn hoặc đo, chưa thể phân biệt.
  - Chỉ 21 mẫu. Ba mẫu không có CO3 không kiểm được.
  - Tỉ lệ gần hằng số chỉ cho biết hai cột tỉ lệ với nhau. Nó không cho biết cột nào là đại lượng đo gốc, cũng không cho biết có hiệu chỉnh nào đã áp.
  - Nhận xét hoá học rằng ở pH 5,5–7,8 CO3²⁻ tự do không đáng kể là kiến thức chung của tôi, không lấy từ nguồn trong `data/`. Không nên đưa vào bản nộp nếu chưa có nguồn.

## B. So số (kịch bản)

Tôi lấy nhóm cân bằng điện tích thẳng từ ba cột của `can-bang-dien-tich.csv`. Tôi đã tính lại nhóm từ số phần trăm (|CB|<5; 5–15; >15) cho cả ba cột: 0 mẫu lệch nhóm. Nhiệt kế hợp lệ: mẫu chưa trưởng thành chỉ lấy `quartz_conductive` và `chalcedony_conductive` nếu có số. Mẫu cân bằng một phần lấy thêm `NaK_Arnorsson1983` và `KMg_Giggenbach1986` nếu có số.

Cột: giữ / còn nhiệt kế / chỉ silic / silic + cation / chỉ cation. Trong mỗi ô, số của tôi trùng số của người làm (`kich-ban.md` dòng 13–18).

| Cách tính CB | Kịch bản | Của tôi | Người làm | Mẫu không còn nhiệt kế (của tôi) | Khớp |
| --- | --- | --- | --- | --- | --- |
| tác giả | chỉ "dùng" | 5 / 4 / 2 / 2 / 0 | 5 / 4 / 2 / 2 / 0 | M01 | có |
| tác giả | "dùng" + "giữ, gắn cờ" | 20 / 15 / 9 / 6 / 0 | 20 / 15 / 9 / 6 / 0 | M01, M03, M04, M05, M08 | có |
| bảng tính có CO3 | chỉ "dùng" | 4 / 3 / 0 / 3 / 0 | 4 / 3 / 0 / 3 / 0 | M06 | có |
| bảng tính có CO3 | "dùng" + "giữ, gắn cờ" | 11 / 10 / 4 / 6 / 0 | 11 / 10 / 4 / 6 / 0 | M06 | có |
| bảng tính trống CO3 | chỉ "dùng" | 11 / 10 / 6 / 3 / 1 | 11 / 10 / 6 / 3 / 1 | M06 | có |
| bảng tính trống CO3 | "dùng" + "giữ, gắn cờ" | 22 / 17 / 10 / 6 / 1 | 22 / 17 / 10 / 6 / 1 | M03, M04, M05, M06, M08 | có |

Khoảng nhiệt độ (nhỏ nhất / trung vị / lớn nhất, °C): tôi so cả 24 dòng (6 ô × 4 nhiệt kế) với `kich-ban.md` dòng 26–49, cả giá trị n. Trùng hết. Ví dụ: tác giả, chỉ "dùng": quartz 4 mẫu 133,9 / 139,0 / 148,5; K-Mg 2 mẫu 96,4 / 112,5 / 128,6. Bảng tính trống CO3, "dùng" + "giữ": K-Mg 7 mẫu 87,2 / 96,4 / 132,2.

Danh sách mẫu không còn nhiệt kế hợp lệ, không phụ thuộc cân bằng điện tích: M01, M03, M04, M05, M06, M08 (6 mẫu, đều chưa trưởng thành và không có silica). Trùng `kich-ban.md` dòng 6. Còn 18 trên 24 có ít nhất một nhiệt kế. M12 không nằm trong danh sách (xem mục kiểm mã).

Số tôi chưa so được trực tiếp: tôi không tính lại tọa độ Na–K–Mg hay phân loại từ đầu. Tôi dùng cột `phan_loai_Na_K_Mg` đã kiểm ở `tinh2`, theo yêu cầu giao việc.

## Chạy lại mã (bản sao ở `.../r3-kiem3/copy/`)

| Mã | Lệnh | Kết quả |
| --- | --- | --- |
| `co3/co3_ty_le.py` | `python3 -I co3_ty_le.py`, trong bản sao có `tinh2/` | `cmp` với `co3/co3-ty-le.md` đã lưu: trùng từng byte |
| `kich-ban/kich_ban.py` | `python3 -I kich_ban.py`, trong bản sao có `tinh2/` | `cmp` với `kich-ban/kich-ban.md` đã lưu: trùng từng byte |

Mã dùng đường dẫn tương đối `../tinh2/`, nên chỉ chạy được khi `tinh2/` nằm cạnh. Không có yếu tố ngẫu nhiên.

## Đọc mã: có áp sai quy tắc không

- M12 (cân bằng một phần, không có silica): `kich_ban.py` dòng 20–28. `mot_phan` đúng, `q` và `c` là None nên không vào `ok`, Na–K và K–Mg vào `ok`. Kết quả: M12 có hai nhiệt kế cation, đếm vào "chỉ cation" (dòng 46). Đúng quy tắc (2) và (4). Số "chỉ cation = 1" chỉ xuất hiện ở cách tính trống CO3, nơi M12 là "dùng". Ở hai cách khác M12 là "loại" nên không bị đếm.
- Ô 'không có silica': `f()` (dòng 12–14) đổi chuỗi này thành None. Không bị tính như số 0. Đúng quy tắc (4).
- Ô để trống: `SiO2_mg_kg` trống, và các cột silic ghi 'không có silica'. Cả hai đều ra None. Đúng.
- Mẫu cân bằng điện tích "loại" có bị đếm không: không. Dòng 42 chỉ giữ mẫu có nhóm thuộc tập `giu`, và tập này không chứa "loại". M01 ở cách "tác giả" là "dùng" nên được giữ rồi bị loại vì không còn nhiệt kế. Đúng.
- Mẫu không còn nhiệt kế: không quay lại dùng nhiệt kế đã loại. Mã không có nhánh dự phòng. Đúng quy tắc (3).
- Không có Q_HIP, Pe hay MW trong 4 tệp (kiểm bằng grep). Chỉ có câu "Không tính tiềm năng." ở `kich_ban.py` dòng 7.
- Không có câu ngụ ý nhóm lấy mẫu hay đo mới (kiểm bằng grep "lấy mẫu", "đo mới", "thực địa": không có).

## Lỗi và khẳng định quá mức

Không có lỗi số. Các điểm dưới đây đều nhỏ. Điểm 1 và 2 nên sửa trước khi dùng văn bản này làm cơ sở cho đề cương.

1. `kich-ban/kich-ban.md` dòng 3: "chỉ được ủng hộ bằng mắt trên Hình 3". Câu này không nói ai nhìn. Theo `tinh2/ket-qua/tom-tat.md` đó là đối chiếu bằng mắt, chưa có người trong nhóm kiểm. Nên viết rõ "agent đối chiếu bằng mắt, chưa có người kiểm". Việc `tom-tat.md` gọi đó là "người kiểm" cũng dễ gây hiểu nhầm.
2. `kich-ban/kich-ban.md` thiếu dòng trạng thái ("agent làm, chưa có agent kiểm, chưa có người kiểm"). `tom-tat.md` có dòng này, tệp này thì không. Quy tắc 9 của CLAUDE.md. Tệp `co3/co3-ty-le.md` cũng thiếu.
3. `kich-ban/kich-ban.md` dòng 53–78: cột "Na–K–Mg" ghi "chưa trưởng thành" hoặc "một phần" như sự thật cho từng mẫu, không có dấu hiệu nghi ngờ. Lời cảnh báo hệ số 0,08 chỉ có ở dòng 3. Nếu bảng này được trích riêng thì cảnh báo mất. Nên thêm "(theo bảng tính v3 không chính thức)" vào tiêu đề cột hoặc ghi chú ngay dưới bảng. Phân loại này cũng khác lời văn của tác giả ở 16 mẫu (xem `tom-tat.md`). Bảng của `kich-ban.md` không nhắc điều này. Số mẫu còn lại phụ thuộc trực tiếp vào phân loại (6 mẫu bị loại vì "chưa trưởng thành và không có silica").
4. `co3/co3-ty-le.md` dòng 3 và 29–31: chỉ có số, không có câu kết luận hay giới hạn. Dòng 3 viết "Giả thuyết:" đúng, không coi là sự thật. Nhưng chưa nói rõ: đây chỉ là suy luận từ dữ liệu, báo cáo không định nghĩa CO3, ba mẫu lệch quá 10% (M11, M24, M31) chưa giải thích, ba mẫu thiếu CO3. Nên thêm vài câu như mục "Kết luận của A" ở trên.
5. `co3/co3_ty_le.py` dòng 12: `except ValueError: continue` bỏ qua im lặng mọi hàng không đọc được số, không chỉ hàng trống. Hiện tại đúng (bỏ M33, M36, M53, 21 mẫu còn lại khớp ảnh). Nhưng nếu có lỗi nhập, hàng sẽ biến mất mà không báo. Nên in ra danh sách hàng bị bỏ.
6. `kich-ban/kich_ban.py` dòng 20 và 26–28: nếu một mẫu thuộc "cân bằng hoàn toàn" thì `mot_phan` là False, nên mẫu chỉ dùng silic. Quy tắc đã chốt không nói rõ trường hợp này, và dữ liệu hiện có 0 mẫu như vậy, nên không ảnh hưởng số. Nên ghi chú trong mã để khỏi sai nếu dữ liệu đổi.
7. Gần ngưỡng (không phải lỗi, chỉ để người kiểm biết): cột tác giả có M22 = 14,94% (giữ) và M06 = 15,13% (loại); M10 trong cột trống CO3 = -5,228% (giữ). Kết quả đếm đổi nếu sai số làm tròn đổi nhóm các mẫu này.

## Phần chưa xác minh và phần là giả định

- Mọi nhiệt kế và phân loại Na–K–Mg lấy từ bảng tính Powell & Cumming bản v3 không chính thức (nguồn Scribd). Chưa đối chiếu với bản chính thức.
- Hệ số 0,08 cho đường "chưa trưởng thành" chưa đối chiếu với tài liệu gốc.
- Tôi không kiểm lại phương trình nhiệt kế hay hằng số. Tôi chỉ kiểm cách áp quy tắc chọn nhiệt kế và cách đếm.
- Giả thuyết CO3 và HCO3 cùng độ kiềm là suy luận, chưa có nguồn xác nhận.
- Người trong nhóm chưa kiểm số nào ở đây.
