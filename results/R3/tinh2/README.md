# R3 bước 2-5, lần 2: tính lại bằng phương trình của bảng tính Powell & Cumming

Trạng thái: agent đã làm; một agent khác đã kiểm (`kiem-tra.md`): số và tái lập đạt, ba chỗ câu chữ phải sửa, đã sửa ở mục "Đính chính sau kiểm" cuối tệp; chưa có người kiểm (Quý phải kiểm).

**Cảnh báo nguồn.** Mọi phương trình và hằng số ở đây lấy từ `data/liquid-analysis-v3-powell-cumming-2010-KHONG-CHINH-THUC.xlsx`, tức là bản v3 KHÔNG CHÍNH THỨC. Tệp tải từ Scribd, tác giả tạo tệp là Thomas S. Powell nhưng người lưu cuối là người khác. Bài Powell & Cumming 2010 mô tả bản v1. Chưa đối chiếu với bản chính thức. Mọi chỗ dùng phải ghi "theo bản v3 không chính thức". Cách giảm rủi ro duy nhất đang có là so với Bảng 3 của báo cáo UNU-GTP số 17 (mục "Bước 5" dưới đây).

Lần này khác lần trước (`../tinh/`) ở hai điểm. Cân bằng điện tích theo định nghĩa của bảng tính, không tự chọn. Nhiệt kế có phương trình từ bảng tính, nên bước 4 và bước 5 làm được.

## Cách chạy

```
cd results/R3/tinh2
python3 -I tinh.py
```

- Python 3.13.18. Thư viện chuẩn, cộng `openpyxl` 3.1.5 (đọc công thức, ghi bản sao).
- LibreOffice 24.2.7.2 (`/usr/bin/soffice`, chạy headless) chỉ cho phần kiểm chéo. Không có soffice thì phần đó ghi "không làm được", phần còn lại vẫn chạy.
- Không có yếu tố ngẫu nhiên, không lên mạng. Chạy hai lần cho cùng SHA-256 ở mọi CSV và `.md` trong `ket-qua/` và `input/phuong-trinh-bang-tinh.md`. Hai tệp `.xlsx` trong `kiem-cheo-lo/` thì khác byte mỗi lần chạy (dấu thời gian).
- Script dừng nếu SHA-256 của bảng tính khác với giá trị ghi trong `data/NGUON-TAI.md`. Script cũng kiểm 27 ô công thức để chắc mọi hằng số trong hàm Python có trong văn bản công thức của ô nguồn.

## SHA-256 đầu vào

| Tệp | SHA-256 |
| --- | --- |
| `input/bang2.csv` (= `../nhap-A/bang2.csv`, `cp -p`) | b7a332112b3e2d6c96875a43746a607a70fe3928f472a82929cc7df7235eae2a |
| `input/bang3.csv` | 8f53c8dceded45d3a1561e414e1466a86f68f842b5bf62caf9e9ddc14d64de46 |
| `input/bang5.csv` | 078ffdf63cb74694652d6b4678cb03f316da0461ea5c8e04ec00b57b9a9da552 |
| `data/liquid-analysis-v3-...-KHONG-CHINH-THUC.xlsx` | cef456cdcf4781fabeac0e2882cbeebc42c6cebda732399dada7a64a0a000119 |

## Tệp

| Tệp | Nội dung |
| --- | --- |
| `tinh.py` | Toàn bộ phép tính, kiểm chéo và sinh tệp. |
| `input/phuong-trinh-bang-tinh.md` | Công thức Excel chép nguyên văn (kèm `Trang!Ô`), do script sinh từ bảng tính. Có mục khảo sát Tgrid và Ref, và mục Quan sát. |
| `ket-qua/can-bang-dien-tich.csv` | Bước 2. meq từng ion, tổng, CB%, nhóm; so với tác giả và lần trước; hai cột độ nhạy. |
| `ket-qua/nhiet-do.csv` | Bước 4. Mọi cột của trang Report cho 24 mẫu, kèm trạng thái cân bằng điện tích và phân loại Na-K-Mg. |
| `ket-qua/so-sanh-bang3.csv`, `so-sanh-bang5.csv` | Bước 5. Từng ô: số của bài, nhiệt kế, số bảng tính, chênh, nhóm chênh. |
| `ket-qua/tai-lap-theo-nhiet-ke.csv` | Tóm tắt bước 5 theo cột của bài và nhiệt kế (cả 24 mẫu, và bỏ mẫu loại). Tệp thêm, ngoài danh sách đề bài. |
| `ket-qua/na-k-mg.csv` | Bước 3 (làm được, xem dưới). |
| `ket-qua/silica-suy-nguoc.csv` | Chẩn đoán thêm: SiO2 mà hai cột silic của bài ngụ ý. Không đổi kết quả nào khác. |
| `ket-qua/kiem-cheo-libreoffice.csv` | 920 ô, bản Python so với LibreOffice. |
| `ket-qua/tom-tat.md` | Tóm tắt do script sinh. |
| `kiem-cheo-lo/ban-sao-co-du-lieu-bang2.xlsx` | BẢN SAO bảng tính có dữ liệu Bảng 2 (mẫu i ở hàng 8+i của Input). Bản gốc trong `data/` không bị sửa. Bản sao mất các biểu đồ (openpyxl không giữ biểu đồ); công thức giữ nguyên. |
| `kiem-cheo-lo/da-tinh-lo/...xlsx` | Bản sao sau khi LibreOffice tính lại. |

## Nguồn từng con số

| Con số | Nguồn |
| --- | --- |
| Nồng độ ion, SiO2, pH (mg/kg) | Bảng 2, tr. 403 (trang PDF 5), qua `input/bang2.csv` |
| CB của tác giả; quartz, chalcedony, Na/K của tác giả | Bảng 3, tr. 404, qua `input/bang3.csv` |
| Na-K, K-Mg đọc từ Hình 3; trung bình | Bảng 5, tr. 413, qua `input/bang5.csv` |
| Hệ số mg/kg sang meq | `Input!AO6:BG6` (hàng 8..27); số nhập thẳng trong `Input!BM28:BN37` (hàng 28..31 của ta) |
| CB, tổng cation, tổng anion | `Input!BM`, `BN`, `BO` |
| Mọi nhiệt kế | `Report!B:V` (công thức ở `input/phuong-trinh-bang-tinh.md` mục 4) |
| Toạ độ Na-K-Mg và hai đường | `Input!CS:CW`, `Ref!B31:AT50` (mục 5 và 6 của tệp phương trình) |
| Ngưỡng 5% và 15% | `CLAUDE.md`, "Quyết định đã chốt" |
| Nhận định của tác giả về Na-K-Mg | tr. 406 và tr. 414 (đã đọc lại lớp chữ OCR ở hai trang này; câu về M06 ở tr. 414) |
| Tác giả dùng chương trình WATCH | tr. 402 (CB), tr. 408 (nhiệt kế, log Q/K). Ghi nhận: WATCH không có trong `data/`. |
| Mọi số còn lại | Do `tinh.py` tính từ các số trên |

Điều kiện nhập vào bảng tính (và vào bản Python): các cột Bảng 2 đặt vào đúng cột nhập (pH=J, Li=K, Na=L, K=M, Ca=N, Mg=O, SiO2=P, B=Q, Cl=R, SO4=T, HCO3=U, CO3=V, As=X, Fe=AC; nhiệt độ mặt đất=H). Al, Pb, TDS không có cột nên bỏ. F, NH4, Mn... để trống. Ô trống của Bảng 2 (SiO2 ở 7 mẫu, CO3 ở M33, M36, M53) để trống. Không làm tròn đầu vào. "M!8" là M18 và "M56" (Bảng 3) là M53; ánh xạ theo hàng, nằm ở `MAP_BANG2`, `MAP_BANG3` trong `tinh.py`, có assert ba bảng cùng mã sau ánh xạ. Dấu phẩy thập phân của M31 đổi thành dấu chấm khi đọc.

## Kiểm chéo bằng LibreOffice

LibreOffice tái lập được bản Python. So 920 ô (nhãn mẫu, `Report!B:V` 24 mẫu, `Input!BM:BO`, `Input!CS:CW`, và `Ref!AK31:AT50`): 920 khớp, 0 lệch. Chênh tuyệt đối lớn nhất 5.7e-13. `INDIRECT`/`CELL` chạy được trong LibreOffice, kể cả nhãn mẫu ở `Report!A`. Điều này kiểm rằng bản Python chép đúng công thức của bảng tính. Nó không kiểm rằng công thức đúng về mặt khoa học.

## Kết quả

### Bước 2: cân bằng điện tích (định nghĩa của bảng tính)

Bảng tính tính: cation gồm Li, Na, K, Ca, Mg, NH4, Fe, H+ (từ pH); anion gồm Cl, F, SO4, HCO3 và CO3. CB = (cation - anion)/(cation + anion).

| Nhóm | Bảng tính | Cột tác giả | Lần trước |
| --- | --- | --- | --- |
| dùng (<5%) | 4 | 5 | 11 |
| giữ, gắn cờ (5-15%) | 7 | 15 | 11 |
| loại (>15%) | 13 | 4 | 2 |

- 14 mẫu đổi nhóm so với lần trước (M03, M04, M05, M07, M08, M09, M10, M11, M12, M16, M18, M19, M22, M24); 17 mẫu khác nhóm với cột tác giả. Danh sách đầy đủ ở `ket-qua/tom-tat.md`.
- **Định nghĩa của bảng tính tái lập số của tác giả kém hơn lần trước, không tốt hơn.** Chênh trung bình 19,25 điểm phần trăm (lần trước 8,02), lớn nhất 38,85 (M22; lần trước 20,94, M01). Không mẫu nào chênh dưới 1 điểm (lần trước 3 mẫu). Hệ số tương quan Pearson với cột của tác giả là 0,285 (lần trước 0,715). Cách đo: |CB tính - CB tác giả| theo điểm phần trăm, 24 mẫu, cùng cách với lần trước.
- Phần lớn khác biệt giữa hai lần làm đến từ việc cộng cột CO3. Khi để trống cột CO3 (cùng công thức bảng tính, chỉ đổi dữ liệu nhập), CB trở lại gần như phương án A của lần trước: chênh trung bình 7,98, lớn nhất 20,76 (M01), nhóm 11/11/2 và đúng cùng các mẫu như lần trước. Vì vậy phần lớn khác biệt giữa hai lần làm là do CO3, không phải do hệ số chuyển đổi (CIAAW so với hệ số của bảng tính). Điều này không có nghĩa bỏ CO3 là đúng: biến thể "có CO3, bỏ HCO3" cho chênh trung bình 7,13, thấp hơn 7,98; không biến thể nào tái lập Bảng 3 (nhiều nhất 4 mẫu trong 2 điểm phần trăm); và chênh có dấu luôn âm. Không có định nghĩa CB nào được chọn là đúng.
- Cột CO3 của Bảng 2 có vẻ cùng độ kiềm với HCO3 (lần trước thấy tỉ số meq CO3/HCO3 trong 0,816-1,193). Đó là suy luận từ số liệu. Báo cáo không giải thích cột CO3 (không in mô tả riêng). Trang Info của bảng tính (mục Notes 5) cảnh báo việc nhập tổng cacbon vô cơ vào ô bicarbonate. Chưa xác minh ý nghĩa cột CO3. Đây là chỗ quyết định nhất cho nhóm lọc mẫu.
- Hai nhóm kết quả (có CO3, không CO3) là hai kịch bản. Bước 4 dùng nhóm "có CO3" theo đúng bảng tính, nên 13 mẫu bị đánh dấu "loại theo cân bằng điện tích". Nếu bỏ cột CO3, chỉ M01 và M17 bị loại. Số "loại" ở bước 4 vì thế rất nhạy với một giả định chưa xác minh.
- Mẫu sát ngưỡng theo bảng tính: M11 (-14,96), M16 (-14,97), M24 (-14,98) sát ngưỡng 15%; M14 (-3,54), M20 (-4,14), M31 (-5,25), M36 (-5,77) gần ngưỡng 5%. Kết quả nhóm của các mẫu này không chắc.
- Hệ số Fe khác nhau giữa hàng 8..27 và hàng 28..37 của bảng tính (Quan sát 1). Ảnh hưởng tối đa 0,016 điểm phần trăm, không mẫu nào đổi nhóm.

### Bước 4: nhiệt độ

`ket-qua/nhiet-do.csv` có mọi nhiệt kế của `Report!B:V` cho 24 mẫu. Bảy mẫu không có SiO2 (M01, M03, M04, M05, M06, M08, M12) ghi "không có silica" ở sáu cột silic (bảng tính tự ghi 0 ở đó; không dùng số 0). Mẫu loại ở bước 2 vẫn có số, đánh dấu ở cột `trang_thai_can_bang_dien_tich` ("loại theo cân bằng điện tích"). Tôi hiểu "một cột riêng" là cột trạng thái này. Chưa áp quy tắc chọn nhiệt kế theo phân loại Na-K-Mg (xem bước 3: phân loại ra khác nhận định của tác giả, nên không nên áp mà chưa có người xem).

### Bước 5: so với Bảng 3 và Bảng 5 (phép kiểm (a))

Chênh = bảng tính trừ bài. Mọi nhiệt kế liên quan đều được thử; không chọn ngầm. Bảng đầy đủ ở `ket-qua/tom-tat.md` và `tai-lap-theo-nhiet-ke.csv`.

**Bảng 3** (bài làm tròn đến 0,1 °C):

| Cột của bài | Nhiệt kế bảng tính | n | |chênh| TB | lớn nhất | <1 °C | 1-5 | >5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Quartz | Quartz conductive (`Report!F`) | 17 | 0,99 | 2,62 (M31) | 8 | 9 | 0 |
| Quartz | Quartz adiabatic (`Report!G`) | 17 | 3,56 | 7,66 (M13) | 0 | 14 | 3 |
| Chalcedony | Chalcedony conductive (`Report!E`) | 17 | 1,10 | 2,88 (M31) | 8 | 9 | 0 |
| Na/K | Arnórsson 1983 (`Report!U`) | 24 | 1,65 | 14,36 (M08) | 12 | 11 | 1 |
| Na/K | Truesdell 1976 (`Report!Q`) | 24 | 10,03 | 11,97 (M09) | 0 | 1 | 23 |
| Na/K | Fournier 1979, Tonani 1980, Nieva & Nieva 1987, Giggenbach 1988 | 24 | 16,8 đến 51,4 | 28,5 đến 66,8 | 0 | 0 | 24 |

- Kết luận phép kiểm (a) cho Bảng 3: **chưa đạt theo định nghĩa của đề cương; số khớp xấp xỉ, không khớp ở mức làm tròn.** Đề cương (mục VI.6) định nghĩa phép kiểm (a) là "tính tay một ví dụ đã công bố và so với kết quả của mã"; ở đây là so một bảng tính không chính thức với bảng do chương trình WATCH tạo, và không có ngưỡng chấp nhận đặt trước. Độ lệch của quartz và chalcedony luôn dương (0,0 đến +2,9 °C) và phụ thuộc pH. Với Quartz conductive và Chalcedony conductive, cả 17 ô lệch không quá 3 °C, nhưng chỉ 1 ô chênh không quá 0,1 °C. Với Na/K Arnórsson 1983, 23/24 ô lệch không quá 5 °C, ngoại lệ là M08. Phép kiểm này chưa chứng minh bảng tính v3 tái lập đúng chương trình WATCH của tác giả; nó chỉ cho thấy cùng bậc độ lớn, cùng chiều, và nhiệt kế đúng với chú thích Bảng 3 (Fournier & Potter 1982 cho quartz cũng được ghi ở `Input!DC7`; Arnórsson 1983 cho Na/K) là nhiệt kế gần nhất.
- Chalcedony conductive là phương trình của Fournier 1977 theo chú thích Bảng 3; nó cũng gần nhất. Quartz adiabatic và các Na/K khác không tái lập.
- **Chênh của quartz và chalcedony không phải do phương trình.** `ket-qua/silica-suy-nguoc.csv`: tìm SiO2 để hàm của bảng tính cho đúng số quartz của bài, rồi làm lại với số chalcedony. Với cả 17 mẫu, hai cột của bài ngụ ý CÙNG một SiO2 (khác nhau dưới ngưỡng làm tròn), nhưng thấp hơn SiO2 ở Bảng 2 từ 0,04% (M13) đến 4,5% (M36); trung bình khoảng 2%. Tức là tác giả dùng SiO2 hơi khác với Bảng 2 (hoặc chương trình WATCH điều chỉnh SiO2), và hai phương trình của bảng tính khớp với hai phương trình của tác giả. Hệ số tương quan giữa tỉ số này và pH ở Bảng 2 là -0,79 (17 mẫu): mẫu pH cao (M31 pH 7,8; M36 pH 8,1) bị điều chỉnh nhiều nhất, M13 (pH 5,9) gần như không. Có thể là hiệu chỉnh theo pH (chẳng hạn silica phân ly), nhưng đó chỉ là giả thuyết, chưa kiểm.
- **Na/K của M08.** Bảng 3 in 95, bảng tính cho 109,4. M05 có Na/K gần như y hệt M08 (27,9 và 27,9, tính từ Bảng 2) mà bài in 108,5 cho M05. Số 95 của M08 không thuộc cùng quan hệ. Hoặc Bảng 2, hoặc Bảng 3 có số sai ở M08 (lỗi in, lỗi nhập, hoặc số của báo cáo). Chưa xác định được cái nào. Hai cột Bảng 3 và Bảng 5 (trung bình) đều ghi 95 cho M08. M09 (bài in 150, bảng tính 147,8) cũng là số nguyên; chênh nhỏ hơn.
- Bỏ các mẫu loại theo cân bằng điện tích (còn 10 mẫu có silica): Quartz conductive |chênh| TB 1,16, lớn nhất 2,62; Quartz adiabatic 4,27; Chalcedony conductive 1,29. Thứ tự các nhiệt kế không đổi. Chi tiết ở `tai-lap-theo-nhiet-ke.csv`.

**Bảng 5.**

- Na-K (đọc từ Hình 3): 21/24 ô là khoảng "160-200"; 3 ô có số (M12 210, M13 190, M22 170). Số ô của bảng tính nằm trong khoảng: Giggenbach 1988 (`Report!R`) 19/21; Fournier 1979 6/21; Tonani 1980 và Nieva & Nieva 1987 2/21; Truesdell 1976 và Arnórsson 1983 0/21. Na/K Giggenbach 1988 không mâu thuẫn với khoảng của bài, hợp với chú thích Bảng 5 (Giggenbach et al.); khoảng 160-200 rộng 40 °C nên đây chưa phải bằng chứng tái lập. Ba ô có số lệch 17-49 °C so với Giggenbach 1988 (M12 lệch 48,5; M13 +17,3; M22 -25,0). Đây là kiểm thô vì số của bài đọc từ hình.
- K-Mg (đọc từ Hình 3): K/Mg Giggenbach 1986 (`Report!V`) trên 24 ô: |chênh| TB 19,6; lớn nhất 50,4 (M04); 1 ô dưới 1 °C, 4 ô 1-5, 19 ô trên 5. Chênh trung bình có dấu +17,6 (bảng tính cao hơn). Không tái lập ở mức đọc hình (vài °C); chưa rõ do đọc hình hay do khác phương trình.
- Cột trung bình: thử 12 tổ hợp trung bình (quartz conductive hoặc adiabatic) + chalcedony + một Na/K của bảng tính. Gần nhất: quartz adiabatic + chalcedony + Arnórsson: |chênh| TB 1,46, 2 ô không quá 0,1 °C, 14 ô dưới 1 °C, 1 ô trên 5 °C; quartz conductive + chalcedony + Arnórsson: 1,79, 1 ô không quá 0,1 °C, 13 ô dưới 1 °C, 2 ô trên 5 °C (hai ô trên 5 là M08 và M13). Không tổ hợp nào tái lập ở mức làm tròn. Trung bình các số IN ở Bảng 3 thì khớp làm tròn 21/24 ô (ba ngoại lệ: M10, M11, M13; 22 ô dưới 1 °C). Tức cột trung bình của bài nhất quán với Bảng 3 của chính nó, không với bảng tính.
- Mô hình trộn và log Q/K: không có phương trình tương ứng trong bảng tính (số của bài lấy từ Hình 5, 6 và WATCH), không so.

### Bước 3: Na-K-Mg (làm được)

- Tgrid chỉ có lưới (đường viền, lưới phần trăm, lưới Piper). Ref có cả hai đường dưới dạng công thức: đường cân bằng hoàn toàn `Ref!AK31:AO50` (biểu đồ vẽ `AN32:AO50`, chuỗi "Equilibration line") và đường "immature waters" `Ref!AP31:AT50` (hệ số `Ref!AQ30` = 0,08). Chi tiết ở `input/phuong-trinh-bang-tinh.md` mục 6.
- Thuật toán: tia từ đỉnh sqrt(Mg) qua mẫu (giữ K/(Na+K) không đổi) cắt hai đường; so phần sqrt(Mg) của mẫu với phần ở hai giao điểm. Nội suy tuyến tính giữa các điểm bảng tính đã tính (biểu đồ vẽ đường làm mượt; chênh lệch với đường gấp khúc nhỏ).
- Kết quả theo bảng tính: **17 mẫu chưa trưởng thành, 7 mẫu cân bằng một phần (M12, M13, M14, M20, M33, M36, M53), 0 mẫu cân bằng hoàn toàn.** Tác giả (tr. 406, 414) nói mọi mẫu ở vùng cân bằng một phần, trừ M06. Theo lời văn, hai cách khác nhau ở 16 mẫu (tr. 406 viết "All waters", kể cả M06; chỉ tr. 414 loại M06). Theo Hình 3 thì gần khớp (xem dòng dưới), nên số 16 chỉ đúng với lời văn. Hợp với tác giả định tính: M13, M14, M33 có phần sqrt(Mg) thấp nhất, và mô tả "gần góc sqrt(Mg)" cho các mẫu còn lại.
- **Cần thận trọng với kết quả này.** Hệ số 0,08 của đường "immature waters" (`Ref!AQ30`) chưa đối chiếu với tài liệu gốc của Giggenbach. Hình 3 của chính báo cáo (tr. 406) vẽ đường "Immature waters": agent kiểm đối chiếu bằng mắt thấy đỉnh đường khoảng 0,21 trên trục Na, bảng tính cho 0,21; đỉnh đường cân bằng khoảng 0,56 so với 0,57. Trong Hình 3, bảy mẫu M12, M13, M14, M20, M33, M36, M53 nằm trên đường, đúng bảy mẫu "một phần" của bảng tính; 17 mẫu còn lại dồn sát hoặc nằm trên đường gần góc sqrt(Mg). Mức đối chiếu này là bằng mắt, chưa đo tọa độ. Không dùng phân loại này để loại nhiệt kế nào cho đến khi có người kiểm.
- Toạ độ phần trăm Na, K, sqrt(Mg) trùng với lần trước (chênh lớn nhất 5e-5 điểm phần trăm), nghĩa là eq. (5)-(8) của báo cáo và `Input!CS:CW` tương đương.

## Quan sát về bảng tính (ghi lại, không sửa)

Chi tiết ở `input/phuong-trinh-bang-tinh.md` mục 7. Tóm tắt:

1. `Input!BM28:BM37` nhập thẳng hệ số Fe 0,05372; `BM8:BM27` dùng `BG$6` = 0,03581.
2. `Report!I8` dùng điều kiện `Input!AO8=0` (Li) thay vì `AP8` (Na). Với Bảng 2 (Li có ở cả 24 mẫu) không ảnh hưởng.
3. `Report!A8` đọc `Input!A9`: cột tên mẫu lệch một hàng.
4. Report không nhân hệ số hơi (1-AM) dù trang Info nói có áp.
5. `Report!O` dùng nhánh R>5 không giới hạn trên.
6. `Input!DL8` (Piper) tham chiếu `$AY88`.

## Giả định

- Mẫu i (theo thứ tự Bảng 2) nằm ở hàng 8+i của Input; hàng 28..31 dùng hệ số Fe 0,05372 như bảng tính.
- Ô trống = 0 theo bảng tính. SiO2 trống ghi "không có silica".
- Ô quartz/chalcedony ở Bảng 3 coi là số tính bằng WATCH (tr. 408). Ô Na-K, K-Mg ở Bảng 5 là số đọc từ Hình 3 (tr. 415); ô in khoảng chỉ kiểm được "trong khoảng hay không".
- Ngưỡng nhóm CB tính đúng 5 và 15 vào nhóm giữa (không mẫu nào rơi đúng ngưỡng).
- Phân loại Na-K-Mg: giao điểm tính trên đoạn thẳng giữa các điểm tabulate, không nội suy theo nhiệt độ.

## Chưa xác minh

- Bản v3 không chính thức có khớp bản chính thức của Stanford không; mọi phương trình trong `Report`.
- Hệ số 0,08 và ý nghĩa đường "immature waters" của `Ref`.
- Ý nghĩa cột CO3 trong Bảng 2 (quyết định nhóm CB); WATCH tính "ionic balance" thế nào.
- Vì sao hai cột silic của bài ngụ ý SiO2 thấp hơn Bảng 2 (giả thuyết hiệu chỉnh theo pH chưa kiểm).
- Số 95 của M08 ở Bảng 3: sai ở Bảng 2 hay Bảng 3.
- Cách đọc Hình 3 và cột trung bình của Bảng 5.
- Toàn bộ kết quả chưa có agent kiểm và người kiểm. Số trong `ket-qua/` chưa được người trong nhóm kiểm nên chưa đưa vào đề cương.

## Không làm

Không tính và không viết Q_HIP, Pe hay MW. Không điền số thiếu. Không làm tròn đầu vào. Không đọc `results/R1`, `R2`, `R4`; không sửa tệp ngoài `tinh2/`. Không dùng nguồn nào ngoài `data/` và `results/R3/`.

## Đính chính sau kiểm

Người kiểm (một agent khác) kết luận: phần số và tái lập đạt (15/15 tệp chạy lại giống từng byte; 39/39 công thức chép đúng ô; tính lại độc lập khớp). Ba chỗ câu chữ cần sửa, tám mục dưới đây, và sáu mục đã sửa ở các dòng tương ứng phía trên.

1. Ranh giới "immature waters" có trong Hình 3 của báo cáo (tr. 406); câu cũ "chỉ có ở bảng tính này" sai. Đã sửa ở mục Na-K-Mg và trong `ket-qua/tom-tat.md`, `input/phuong-trinh-bang-tinh.md`.
2. Số 16 mẫu "lệch với tác giả" chỉ đúng với lời văn; theo hình thì gần khớp. Đã sửa.
3. "Phép kiểm (a) đạt ở mức xấp xỉ" đổi thành "chưa đạt theo định nghĩa của đề cương; số khớp xấp xỉ". Đã sửa.
4. "Nguyên nhân có căn cứ: CO3" đã giảm xuống "phần lớn khác biệt"; thêm biến thể có CO3 bỏ HCO3 (chênh 7,13) và nhận xét không có định nghĩa CB nào được chọn là đúng. Đã sửa.
5. Ngoại lệ "khớp làm tròn" của cột trung bình là ba (M10, M11, M13), không phải hai. Đã sửa; con số 21/24 vẫn đúng.
6. Quan sát về `Report!A8` đọc `Input!A9`: trang Info (ô B27) ghi tác giả cố ý sửa địa chỉ này khi thêm hàng ở đầu trang Input. Nhãn mẫu khớp. Đây không phải lỗi của bảng tính, bỏ khỏi danh sách bất thường.
7. Các CSV trong `ket-qua/` không tự mang nhãn nguồn. Mọi số trong đó tính theo bảng tính **v3 không chính thức**. Cột nhóm cân bằng điện tích phụ thuộc kịch bản CO3 (có CO3: 4/7/13; để trống CO3: 11/11/2). Cột phân loại Na–K–Mg dựa trên hệ số 0,08 mới được ủng hộ bằng mắt trên Hình 3.
8. 13 mẫu "loại" theo kịch bản có CO3 gồm M33, M36, M53 không có số CO3 trong Bảng 2 (tính là 0), nên không cùng điều kiện với 21 mẫu còn lại.

Còn mở: hệ số 0,08 và bản v3 chưa đối chiếu với bản chính thức; ý nghĩa của cột CO3 trong Bảng 2; đối chiếu Hình 3 mới ở mức bằng mắt; số Na/K 95 của M08 trong Bảng 3 (M05 có Na/K gần như y hệt, 27,9, mà bài in 108,5).
