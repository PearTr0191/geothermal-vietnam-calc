# Phương trình in trong UNU-GTP 1996-17

Nguồn: `data/unu-gtp-1996-17.pdf` (Tran Trong Thang, UNU-GTP Reports 1996, Number 17; SHA-256 72041bb2…a319). Bản quét. Tôi đọc bằng mắt trên ảnh render 300 dpi (phương trình 5–8 phóng thêm 600 dpi), không chép từ lớp chữ OCR.

Quy ước trang: trang PDF n ứng với trang in 398 + n (trang PDF 1 là trang in 399).

Mọi phương trình dưới đây: phương trình theo UNU-GTP 1996-17, chưa đối chiếu với bài gốc hay bảng tính Powell & Cumming.

## Phương trình (5)–(8): tọa độ tam giác Na–K–Mg

Trang in 406 (trang PDF 8). Câu dẫn nguyên văn:

> The Na-K-Mg triangular diagram (Giggenbach, 1991) is also obtained in analogous manner with the Cl-SO4-HCO3 diagram and the position of a data point on the diagram is calculated similarly (Figure 3):

Chép nguyên văn (chỉ số dưới viết bằng dấu gạch dưới):

```
S = C_Na/1000 + C_K/100 + √C_Mg          (5)
%-Na = C_Na/10S                           (6)
%-K = C_K/S                               (7)
%-Mg = 100√C_Mg/S                         (8)
```

- Tài liệu báo cáo dẫn: Giggenbach (1991), trong câu dẫn ở trên.
- Đơn vị C_i: phương trình (5) không ghi đơn vị. Câu dẫn nói cách tính "tương tự" biểu đồ Cl–SO4–HCO3. Ở biểu đồ đó (trang in 405, trang PDF 7), báo cáo ghi C_i "in mg/kg". Vì vậy tôi dùng mg/kg. Đây là suy ra từ chữ "similarly", báo cáo không ghi thẳng cho phương trình (5).
- (6) in "C_Na/10S", nghĩa là C_Na/(10·S). (7) in "C_K/S". Với cách đọc này, %-Na + %-K + %-Mg = 100. Script kiểm tổng này cho từng mẫu.

## Phương trình (9)–(12): tọa độ tam giác Cl–Li–B

Trang in 407 (trang PDF 9). Câu dẫn bắt đầu ở cuối trang 406: "The triangular diagram of Cl-Li-B (Giggenbach, 1991) is obtained in an analogous manner to the Cl-SO4-HCO3 diagram. The position of a data point on the diagram is calculated (Figure 4):"

```
S = C_Cl/100 + C_Li + C_B/4               (9)
%-Cl = C_Cl/S                             (10)
%-Li = 100C_Li                            (11)
%-B = 25C_B/S                             (12)
```

- Tài liệu báo cáo dẫn: Giggenbach (1991).
- (11) in "100C_Li", không có "/S". Có thể là lỗi in, nhưng tôi chép nguyên và không sửa.
- Bước 2–5 không dùng (9)–(12). Chép ở đây vì đề bài yêu cầu.

## Phương trình (1)–(4) (không dùng)

Trang in 405 (trang PDF 7): tọa độ tam giác Cl–SO4–HCO3, nguồn Giggenbach (1991). Chỉ ghi ở đây vì câu dẫn của (5) trỏ về chúng và vì chỗ đó ghi đơn vị mg/kg. Nguyên văn: "S = C_Cl + C_SO4 + C_HCO3 (1)", "%-Cl = 100C_Cl/S (2)", "%-SO4 = 100C_SO4/S (3)", "%-HCO3 = 100C_HCO3/S (4)".

## Nhiệt kế địa hóa: báo cáo KHÔNG in phương trình nào

Tôi đã xem bằng mắt toàn bộ 20 trang ảnh. Báo cáo chỉ có 12 phương trình đánh số, (1)–(12), đều là tọa độ tam giác. Không có phương trình nhiệt kế thạch anh, chalcedon, Na–K hay K–Mg. Báo cáo chỉ ghi tên tài liệu và cách lấy số:

| Nhiệt kế | Nơi xuất hiện | Tài liệu báo cáo dẫn | Báo cáo nói số được lấy thế nào |
| --- | --- | --- | --- |
| Thạch anh | Bảng 3, chú thích 1 (tr. 404) | Fournier and Potter, 1982 | Tính bằng chương trình WATCH: "The chemical geothermometers used by this program, Na/K, quartz and chalcedony, and the results obtained are listed in Table 3" (tr. 408) |
| Chalcedon | Bảng 3, chú thích 2 (tr. 404) | Fournier, 1977 | Như trên (WATCH, tr. 408) |
| Na/K | Bảng 3, chú thích 3 (tr. 404) | Arnórsson et al., 1983 | Như trên (WATCH, tr. 408) |
| Na/K (Na–K–Mg) | Bảng 5, chú thích 1 (tr. 413) | Giggenbach et al., 1983 | Đọc trên Hình 3: "The temperatures read from Figure 3 are Na-K and Mg-K" (tr. 415) |
| K/Mg (Na–K–Mg) | Bảng 5, chú thích 1 (tr. 413) | Giggenbach et al., 1983 | Đọc trên Hình 3 (tr. 415) |
| log Q/K | Bảng 5, chú thích 2 (tr. 413) | Reed and Spycher, 1984 | Đọc giao điểm đường cong trên Hình 5, tính bằng WATCH (tr. 408, 415) |
| Mô hình trộn | Bảng 5, chú thích 3 (tr. 413) | Fournier, 1977 | Dựng trên biểu đồ silica–entanpi Hình 6, nhiệt độ lấy từ bảng hơi nước (tr. 408, 412) |
| Trung bình | Bảng 5 (tr. 413) | không dẫn | "a calculated average geothermometer temperature for each sample" (tr. 412); không in cách tính |

Hệ quả cho bước 4: thiếu phương trình có nguồn cho cả bốn nhiệt kế. Bước 4 ghi "chưa làm được, thiếu phương trình có nguồn". Không viết phương trình theo trí nhớ.

## Ranh giới vùng trên tam giác Na–K–Mg

Báo cáo không in công thức hay định nghĩa số cho đường "Fully equilibrated waters" và ranh giới "Immature waters". Hai đường này chỉ được vẽ trên Hình 3 (tr. 406). Chữ duy nhất về nguồn của đường cân bằng: "The full equilibrium curve in the diagram (Figure 3) is the one based on the Giggenbach et al. (1983) Na/K geothermometer" (tr. 414). Báo cáo không in chỉ số trưởng thành.

## Cân bằng điện tích

Báo cáo không in công thức. Chỉ có: "The ionic balances for the samples calculated by the WATCH program (Arnórsson et al., 1982; Bjarnason, 1994) gave values ranging from -0.33 - 19.3 (Table 3)" (tr. 402, trang PDF 4). Chương trình WATCH không có trong `data/`.
