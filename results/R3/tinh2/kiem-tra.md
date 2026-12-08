# Kiểm R3 lần 2 (tinh2/)

**Kiểm bởi agent. Chưa phải người kiểm.** Kết luận này không thay bước kiểm của người trong nhóm (CLAUDE.md, quy tắc 9).

Nguồn bảng tính: v3 KHÔNG CHÍNH THỨC (data/NGUON-TAI.md, mục cuối). Mọi con số dưới đây "theo bản v3 không chính thức".

## 0. Quy trình đã làm

- Bản kiểm độc lập viết TRƯỚC khi mở tinh2/: `/tmp/claude-0/-home-user/ab368fce-4cfc-5d67-a9fa-b5a20dfa17dd/scratchpad/r3-kiem2/ban-kiem.md`. Mã riêng: `kiem.py` đến `kiem6.py`, `chk6.py`, `chk7.py`, `mklo.py`, `cmp_lo.py` cùng thư mục.
- Trước khi viết bản đó tôi chỉ liệt kê tên thư mục `results/R3/` (thấy tên `tinh`, `tinh2`). Không mở tệp nào trong tinh2/. Chỉ đọc data/, nhap-A/, PDF.
- Không lên mạng. Không sửa tệp nào trong tinh2/ ngoài tạo tệp này. Chạy lại tinh.py ở bản sao trong scratchpad.
- Đọc ảnh PDF: trang 6 (Bảng 3, cả bảng), trang 5 (Bảng 2, cả bảng), trang 15 (Bảng 5, cả bảng), trang 8 (Hình 3, phóng 400 dpi). Các ô đối chiếu với nhap-A đều khớp, kể cả M31, M08, M05, M13, M18, M20, M22, M36, M56 ở Bảng 3 và M05, M08, M31, M13, M17 ở Bảng 2.

## 1. Phần tự làm so với bản của người làm

| Việc | Tôi tự làm | Người làm | Kết quả |
| --- | --- | --- | --- |
| Công thức CB `Input!BM8:BO8` | BM = Li, Na, K, Ca, Mg, NH4, Fe (+H+ = 0.992*10^(3-pH)); BN = Cl, F, SO4, HCO3, CO3; BO = (BM-BN)/(BM+BN) | Chép đúng, `input/phuong-trinh-bang-tinh.md` mục 3 | Khớp |
| Hệ số hàng 6 (AO..BG) | Li .14411, Na .0435, K .02557, Ca .0499, Mg .08226, Cl .02821, F .05264, SO4 .02082, HCO3 .01639, CO3 .03333, NH4 .05544, Fe .03581 | Giống | Khớp |
| Công thức Report!B8:V8 | Đọc 22 cột | Giống từng ký tự: 39 ô công thức trong tệp phương trình so với ô gốc bằng mã, 39/39 trùng | Khớp |
| CB 24 mẫu, có CO3 / CO3 = 0 | M01 -38.97 / -21.09; M13 -7.77 / -7.08; M17 -29.12 / -15.59; M22 -23.91 / -0.81; M31 -5.26 / 7.47; M33 1.26 / 1.26 | Cùng số (can-bang-dien-tich.csv) | Khớp |
| Nhóm CB (<5, 5-15, >15) | Có CO3: 4 / 7 / 13. Không CO3: 11 / 11 / 2. Cột tác giả: 5 / 15 / 4. Danh sách mẫu trùng | Giống | Khớp |
| Chênh trung bình so với Bảng 3 | 19.25 (có CO3), 7.98 (không CO3); tương quan 0.285 và 0.714; max 38.85 (M22) và 20.76 (M01); Fe .05372 làm lệch tối đa 0.016 điểm | Giống | Khớp |
| Quartz conductive, chalcedony, Na/K Arnórsson, K/Mg (M31, M08, M13 và 14 mẫu khác) | M31 154.5 / 129.6 / 131.6 / 84.3; M13 155.4 / 130.6 / 163.6 / 132.2; M08 chỉ Na/K 109.4, K/Mg 66.9 | Giống (tom-tat.md) | Khớp |
| %Na %K %Mg | M31 10.99 / 5.36 / 83.65; M08 7.74 / 2.77 / 89.49; M13 26.21 / 18.86 / 54.94 (cộng M05, M22) | Giống đến 4 chữ số | Khớp |
| Phân loại Na-K-Mg | Tỉ số sqrt(Mg) mẫu so với đường cân bằng tại T Na/K: 17 chưa trưởng thành, 7 một phần (M12, M13, M14, M20, M33, M36, M53), 0 hoàn toàn | Giống danh sách | Khớp |
| Đường Tnkm | Chartsheet Tnkm = chart7.xml. "Equilibration line" = Ref!AN32:AO50; "immature waters" = Ref!AS31:AT50; hệ số Ref!AQ30 = 0.08 | Giống (mục 6) | Khớp |

## 2. Kết quả chạy lại và tính lại độc lập

- **Chạy lại tinh.py** ở bản sao (thư mục `.../r3-kiem2/rr/`, cùng cấu trúc data/ và results/R3/, `python3 -I tinh.py`, 4,9 giây). So từng byte với tệp đã lưu: README.md, input/*.csv, input/phuong-trinh-bang-tinh.md, mọi CSV và tom-tat.md trong ket-qua/, tinh.py: **giống từng byte, 15/15**. Hai xlsx trong kiem-cheo-lo/ khác byte như người làm đã nói. SHA-256 ba CSV đầu vào khớp README và khớp nhap-A/.
- **Kiểm chéo LibreOffice, tự làm lại.** Tôi dựng bản sao bảng tính riêng (xóa dữ liệu mẫu cũ ở Input!B8:AG37, nhập Bảng 2), cho soffice tính lại. 144 ô (Report E, F, R, U, V và Input!BO, 24 mẫu) khớp mã Python riêng của tôi, chênh tối đa 5.7e-13. So 120 ô Report của tôi với `kiem-cheo-libreoffice.csv` của người làm: chênh tối đa 4.8e-8 (do làm tròn CSV). Tệp đó có đúng 920 hàng, 920 chữ "khớp", đủ 5 nhóm (504 + 200 + 120 + 72 + 24). **Khẳng định 920/920 đứng được.** Lưu ý: phép kiểm này chỉ chứng tỏ Python chép đúng công thức bảng tính, không chứng tỏ công thức đúng (người làm đã nói đúng như vậy).
- Lưu ý khi tự dựng: nếu không xóa dữ liệu mẫu cũ của bảng tính (F, NH4 còn lại ở Input!S, W), CB lệch tới 1.5 điểm. Người làm đã xử lý đúng ("F, NH4... để trống").
- **Bảng 3, các số so sánh (6a)**, tính lại bằng mã riêng: quartz conductive 17 ô, |chênh| TB 0.99, max 2.62 (M31), 8 ô dưới 1, 9 ô 1-5, 0 ô trên 5, 1 ô ≤0.1 (M13, 0.02). Chalcedony: 1.10, max 2.88 (M31), 8 / 9 / 0, 1 ô ≤0.1. Quartz adiabatic: 3.56, max 7.66 (M13), 3 ô trên 5. Na/K Arnórsson: 1.65, max 14.36 (M08), 12 / 11 / 1. Truesdell 10.03; Fournier 1979 32.52; Giggenbach 1988 51.43; Tonani 16.82; Nieva 20.75. **Tất cả khớp tom-tat.md.** Chênh có dấu của quartz/chalcedony luôn dương (tính cao hơn bài).
- **(6b) M05 và M08.** Ảnh trang PDF 5: M05 K 2.82, Na 78.57; M08 K 2.77, Na 77.38. Na/K 27.86 và 27.93. Bảng tính (Arnórsson) cho 109.5 và 109.4; Bảng 3 in 108.5 và 95 (ảnh trang 6; "95" là số nguyên, như "150" của M09); Bảng 5 cột trung bình cũng 95.0. **Lập luận đúng.** M05 lệch +1.0, M08 +14.4.
- **(6c) SiO2 ngụ ý.** Đảo hai công thức trên 17 mẫu: thấp hơn Bảng 2 từ 0.04% (M13) đến 4.47% (M36), trung bình 1.7%; quartz và chalcedony ngụ ý cùng một SiO2 (chênh ≤ 0.14%); tương quan với pH là -0.787 và -0.783. **Khớp.** Người làm viết "trung bình khoảng 2%": đúng gần (1.7%).
- **(6d) CB và CO3.** Chênh trung bình 19.25 (có CO3) và 7.98 (CO3 = 0): **khớp**. Nhưng xem mục 3, lỗi 4.
- **(6e) Phân loại, 5 mẫu.** M31 và M08 chưa trưởng thành (tỉ số 21.7 và 27.5, ngưỡng 12.5 = 1/0.08); M05 chưa trưởng thành (44.4); M22 chưa trưởng thành (17.7); M13 một phần (7.5). 24 mẫu: 17 / 7 / 0 như người làm. Mẫu sát ngưỡng: M16 (13.3), M12 (11.8).
- **(6f) Bất thường của bảng tính**, xác nhận từng cái trong bảng tính: (1) `Input!BM28:BM37` viết cứng Fe = 0.05372, `BM8:BM27` dùng `BG$6` = 0.03581. (2) `Report!I8` dùng `Input!AO8` (Li). (3) `Report!A8` = INDIRECT với `CELL("row",A9)` đọc `Input!A9`. (4) Report dùng thẳng `Input!AT/AP/AQ`, không nhân (1-AM); `Input!CS8:CU8`, `DB8`, `DC8` có nhân (1-AM8); trang Info B30 nói hệ số hơi áp cho nhiệt kế. (5) `Report!O8`: IF(L8<5, ..., nhánh N8) không chặn trên. (6) `Input!DL8` có `$AY88`, và cả `DL8:DL37` dùng AY(hàng+80), 30 ô. **Cả sáu đúng.** Bổ sung: Info B27 (v2) ghi "Fixed cell address of Sample Name in Report page, due to added row", nên mục (3) là chủ ý của tác giả bảng tính, nhãn khớp (Input!A9 = Input!D8).
- **(6g) Bảng 5**, đọc ảnh trang 15: 21 ô "160-200", 3 ô số (M12 210, M13 190, M22 170). Na/K Giggenbach 1988 trong khoảng: 19/21 (ngoài: M03 158.8, M20 150.6); Fournier 6/21; Tonani và Nieva 2/21; Truesdell và Arnórsson 0/21. Ba ô số lệch -48.5, +17.3, -25.0. K/Mg Giggenbach 1986: |chênh| TB 19.59, max 50.41 (M04), 1 ô dưới 1, 4 ô 1-5, 19 ô trên 5, chênh có dấu +17.58. Cột trung bình: bài in nhất quán với trung bình Bảng 3 (21/24 ô ≤0.1); quartz adiabatic + chalcedony + Arnórsson: 1.46, 2 ô ≤0.1, 14 ô dưới 1, 1 ô trên 5; quartz conductive: 1.79, 1, 13, 2. **Tất cả khớp.**

## 3. Khẳng định sai hoặc thiếu căn cứ

Không có con số nào sai. Các lỗi dưới đây là lỗi câu chữ và căn cứ.

1. **SAI. "Ranh giới 'immature waters' chỉ có ở bảng tính này ... Chưa kiểm được"** (README.md dòng 126; tương tự dòng 180 của `input/phuong-trinh-bang-tinh.md`). Hình 3 của chính báo cáo (trang PDF 8, tr. 406) vẽ đường "Immature waters". So bằng mắt: đỉnh đường này ở khoảng 0.21 trên trục Na/1000 và đỉnh đường cân bằng ở khoảng 0.56; bảng tính (Ref!AS:AT, hệ số 0.08) cho 0.21 và 0.57 (tôi tính lại). Trong Hình 3, M13, M14, M33, M20, M36, M53, M12 nằm phía trên đường chưa trưởng thành, mười bảy điểm còn lại dồn sát hoặc nằm trên đường gần góc sqrt(Mg). Bảy mẫu phía trên đúng là bảy mẫu "một phần" của bảng tính. Tức là có một đối chiếu độc lập (thô, đọc hình, chưa đo tọa độ), và nó ủng hộ cách phân loại. Cần thêm câu này và sửa câu "chỉ có ở bảng tính này".
2. **Thiếu chính xác. "Tác giả (tr. 406, 414) nói mọi mẫu ở vùng cân bằng một phần, trừ M06. Hai cách khác nhau ở 16 mẫu"** (README dòng 125; tom-tat.md dòng 48). Tr. 406 nói "All waters" (kể cả M06); chỉ tr. 414 loại M06. Và theo mục 1 trên, trong Hình 3 mười bảy điểm nằm sát đường chưa trưởng thành, nên "khác ở 16 mẫu" là so lời văn của tác giả, không phải so hình. Nên viết "lời văn khác, hình thì gần khớp".
3. **Chưa có tiêu chí. "Phép kiểm (a) đạt ở mức xấp xỉ, không đạt ở mức làm tròn"** (README dòng 108). Đề cương (de-cuong.md dòng 76) định nghĩa (a) là "tính tay một ví dụ đã công bố và so với kết quả của mã". Ở đây so một bảng tính không chính thức với Bảng 3 do WATCH tạo (phương trình WATCH chưa biết). Không có ngưỡng đặt trước. Dữ liệu: sai lệch quartz và chalcedony luôn một chiều (+0.0 đến +2.9), phụ thuộc pH; M08 lệch 14.4. Câu đã kèm "chưa chứng minh ... tái lập WATCH", nhưng chữ "đạt" dễ bị dán nguyên vào đề cương. Đề nghị: "chưa đạt phép kiểm (a) theo định nghĩa của đề cương; số khớp xấp xỉ (≤3 °C với 17 ô silic, 23/24 ô Na/K ≤5 °C)".
4. **Quá mức một chút. "Nguyên nhân có căn cứ: việc cộng cột CO3 ... phần lớn khác biệt ... là do CO3"** (README dòng 83). Đúng khi so hai lần làm. Nhưng tôi thử bốn biến thể trên 24 mẫu: có CO3 và HCO3: 19.25; không CO3: 7.98; **có CO3, bỏ HCO3: 7.13 (thấp nhất)**; bỏ cả hai: 14.30. Không biến thể nào tái lập Bảng 3 (nhiều nhất 4 mẫu trong 2 điểm %). Chênh có dấu trung bình luôn âm (-6.6 đến -18.3). Vì vậy "tái lập kém đi" mới là so với lần trước; không có định nghĩa CB nào được chọn là đúng. README đã nói "chưa xác minh ý nghĩa cột CO3", nhưng nên nêu thêm biến thể 7.13.
5. **Lệch số lượng nhỏ.** README dòng 118: "khớp làm tròn 21/24 ô (ngoại lệ M10, M13 ...)". Ngoại lệ thực là ba: M10 (+3.37), M11 (+0.30), M13 (+6.63). Con số 21/24 đúng, danh sách thiếu M11.
6. **Gọi là bất thường nhưng là chủ ý.** Quan sát 3 (Report!A8 đọc Input!A9): Info B27 ghi tác giả cố ý sửa địa chỉ này. Nên ghi "nhãn lệch một hàng theo thiết kế, nhãn đúng".
7. **Thiếu cảnh báo ở tệp dễ bị sao chép.** Không CSV nào trong ket-qua/ mang nhãn "theo bản v3 không chính thức". Cột `phan_loai_bang_tinh` và `nhom_theo_bang_tinh` (nhiet-do.csv, na-k-mg.csv) không nhắc 0.08 chưa đối chiếu và kịch bản CO3. tom-tat.md (do script sinh) có cảnh báo nguồn nhưng bước 3 không có câu "thận trọng" như README. Nếu chỉ lấy tom-tat hoặc CSV, mất cảnh báo.
8. **Phụ.** Cột "loại theo cân bằng điện tích" (13 mẫu) dựa trên kịch bản có CO3, trong khi M33, M36, M53 không có CO3 (tính là 0) nên ba mẫu này không cùng điều kiện với 21 mẫu còn lại. Không nêu trong README.

## 4. Kiểm câu chữ (mục 7 của đề)

- Câu ngụ ý nhóm lấy mẫu hoặc đo: **không thấy.** Chữ "đo" chỉ xuất hiện trong "cách đo" (cách đo độ chênh). "Chúng tôi" chỉ ở "Báo cáo của chúng tôi ghi 'không có silica'". README dòng 160 nói không đọc R1, R2, R4.
- Q_HIP, Pe, MW: không có số nào. Ba chữ này chỉ xuất hiện trong câu phủ định (README dòng 160).
- Mẫu không có silica: **không điền 0.** Bảy mẫu ghi "không có silica" ở sáu cột silic; các bảng so sánh để trống; trung bình thử dùng chỉ Na/K cho bảy mẫu này (tôi tái tạo đúng bằng cách đó).
- Cảnh báo nguồn không chính thức, giả định, chưa xác minh: **có đủ trong README** (đầu tệp, mục Giả định, mục Chưa xác minh), phương trình-bảng-tính.md và tom-tat.md (cảnh báo nguồn). Thiếu ở các CSV (lỗi 7).
- Kết luận quá mức: lỗi 3 (chữ "đạt"), lỗi 4 (CB, CO3). Chọn định nghĩa CB: README dùng định nghĩa của bảng tính làm bản chính nhưng ghi rõ là một trong hai kịch bản và "chỗ quyết định nhất" (dòng 84-85): chấp nhận được. Phân loại Na-K-Mg khi 0.08 chưa đối chiếu: README có cảnh báo và nói không dùng để loại nhiệt kế (dòng 126); chấp nhận được, nhưng cảnh báo cần sửa theo lỗi 1.

## 5. Mức kết luận của người làm

- Đúng mức: SiO2 ngụ ý (chỉ tương quan, "giả thuyết chưa kiểm"); M08 ("hoặc Bảng 2 hoặc Bảng 3 sai, chưa xác định"); Bảng 5 K/Mg ("chưa rõ do đọc hình hay do khác phương trình"); kiểm chéo LibreOffice ("không kiểm công thức đúng về khoa học").
- Cao hơn bằng chứng: lỗi 3, và câu "Na/K Giggenbach 1988 là nhiệt kế duy nhất tái lập khoảng của bài" (README dòng 116). Khoảng "160-200" rộng 40 °C; cả ba ô có số đều lệch 17-49 °C. Người làm đã gọi là "kiểm thô"; nên giảm "tái lập" thành "không mâu thuẫn".

## 6. Kết luận

**ĐẠT về phần số và tái lập; CHƯA ĐẠT về câu chữ ở ba chỗ, phải sửa trước khi đưa vào đề cương.**

- Đạt: tinh.py chạy lại cho kết quả giống từng byte (15/15 tệp); mọi công thức và hệ số chép đúng (39/39); mọi con số tôi tự tính lại đều khớp (CB cả hai chế độ, nhiệt kế 24 mẫu, tọa độ, phân loại 17/7/0, SiO2 ngụ ý, -0.79, 19.25 và 7.98, thống kê Bảng 3 và 5); 920/920 ô LibreOffice đúng; đọc ảnh PDF không thấy ô nhập sai.
- Chưa đạt: lỗi 1 (khẳng định sai về đường immature waters), lỗi 3 (chữ "đạt" cho phép kiểm (a)), lỗi 4 (CB/CO3 nêu chưa đủ). Lỗi 2, 5, 6, 7, 8 là sửa nhỏ.
- Còn mở (không do người làm): 0.08 và bản v3 chưa đối chiếu với bản chính thức; ý nghĩa cột CO3; đối chiếu Hình 3 mới ở mức bằng mắt (không đo tọa độ điểm); số 95 của M08.
- Giới hạn của lần kiểm này: không đọc toàn bộ tinh.py từng dòng; tin vào kết quả khi mã riêng và LibreOffice cho cùng số. Không kiểm các số "lần trước" (tinh/). Kiểm bởi agent, chưa phải người kiểm.
