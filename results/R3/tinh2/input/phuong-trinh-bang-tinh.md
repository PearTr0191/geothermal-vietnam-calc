# Phương trình của bảng tính Powell & Cumming (theo bản v3 không chính thức)

Tệp này do `tinh.py` sinh ra từ chính bảng tính. Mọi công thức chép nguyên văn từ ô nguồn. Không có phương trình hay hằng số nào viết theo trí nhớ.

**Cảnh báo nguồn.** Bảng tính là `data/liquid-analysis-v3-powell-cumming-2010-KHONG-CHINH-THUC.xlsx` (SHA-256 `cef456cdcf4781fabeac0e2882cbeebc42c6cebda732399dada7a64a0a000119`). Đây là bản v3 KHÔNG CHÍNH THỨC, tải từ Scribd. Tác giả tạo tệp là Thomas S. Powell; người lưu cuối là người khác (xem `data/NGUON-TAI.md`). Bài Powell & Cumming 2010 mô tả bản v1, nên v3 có thể khác. Chưa đối chiếu được với bản chính thức.

Quy ước: `Trang!Ô` là tên trang tính và ô. Hàng 8 là hàng mẫu đầu tiên. Công thức các hàng 9..37 giống hàng 8 (đổi số hàng), trừ chỗ ghi rõ ở mục Quan sát.

## 1. Hệ số mg/kg sang meq (Input hàng 6)

Ô `Input!AL6` ghi: `mg/kg => meq/litre`. Các hệ số:

| Ô | Cột nhập | Ion (Input hàng 7) | Hệ số |
| --- | --- | --- | --- |
| `Input!AO6` | K | Li | 0.14411 |
| `Input!AP6` | L | Na | 0.0435 |
| `Input!AQ6` | M | K | 0.02557 |
| `Input!AR6` | N | Ca | 0.0499 |
| `Input!AS6` | O | Mg | 0.08226 |
| `Input!AV6` | R | Cl | 0.02821 |
| `Input!AW6` | S | F | 0.05264 |
| `Input!AX6` | T | SO4 | 0.02082 |
| `Input!AY6` | U | HCO3 | 0.01639 |
| `Input!AZ6` | V | CO3 | 0.03333 |
| `Input!BA6` | W | NH4 | 0.05544 |
| `Input!BG6` | AC | Fe | 0.03581 |

Hàm Python: `BangTinh.he_so_cb`, `cb_bang_tinh`. Hàng 28..37 không đọc hàng 6 mà nhập thẳng số vào công thức (xem Quan sát 1).

## 2. Cột ẩn sao chép ô nhập (Input!AH:BK)

Hàng 5 của Input ghi cột nguồn (ví dụ `Input!AN5` = `J`, `Input!AO5` = `K`). Công thức mẫu:

```
Input!AL8  =INDIRECT(AL$5&(CELL("row", AL8)))
Input!AM8  =INDIRECT(AM$5&(CELL("row", AM8)))
Input!AN8  =INDIRECT(AN$5&(CELL("row", AN8)))
Input!AO8  =ABS(INDIRECT(AO$5&(CELL("row", AO8))))
Input!AP8  =ABS(INDIRECT(AP$5&(CELL("row", AP8))))
Input!AT8  =ABS(INDIRECT(AT$5&(CELL("row", AT8))))
Input!BG8  =ABS(INDIRECT(BG$5&(CELL("row", BG8))))
```

Ý nghĩa: cột AN..BK lấy giá trị ô nhập cùng hàng; cột từ AO trở đi lấy ABS (số âm là giới hạn phát hiện). Ô nhập trống cho giá trị 0. Hàm Python: `hang_an`.

## 3. Cân bằng điện tích (Input!BM, BN, BO)

```
Input!BM7  sum cations
Input!BM8  =IF(AN8=0,ABS(AO8)*AO$6+ABS(AP8)*AP$6+ABS(AQ8)*AQ$6+ABS(AR8)*AR$6+ABS(AS8)*AS$6+ABS(BA8)*BA$6+ABS(BG8)*BG$6, ABS(AO8)*AO$6+ABS(AP8)*AP$6+ABS(AQ8)*AQ$6+ABS(AR8)*AR$6+ABS(AS8)*AS$6+ABS(BA8)*BA$6+0.992*10^(3-AN8)+ABS(BG8)*BG$6)
Input!BN7  sum anions
Input!BN8  =ABS(AV8)*AV$6+ABS(AW8)*AW$6+ABS(AX8)*AX$6+ABS(AY8)*AY$6+ABS(AZ8)*AZ$6
Input!BO7  Charge Balance
Input!BO8  =IF(BM8=0,"",(BM8-BN8)/(BM8+BN8))
Input!BM28  =IF(AN28=0,ABS(AO28)*0.14411+ABS(AP28)*0.0435+ABS(AQ28)*0.02557+ABS(AR28)*0.0499+ABS(AS28)*0.08226+ABS(BA28)*0.05544+ABS(BG28)*0.05372, ABS(AO28)*0.14411+ABS(AP28)*0.0435+ABS(AQ28)*0.02557+ABS(AR28)*0.0499+ABS(AS28)*0.08226+ABS(BA28)*0.05544+0.992*10^(3-AN28)+ABS(BG28)*0.05372)
Input!BN28  =ABS(AV28)*0.02821+ABS(AW28)*0.05264+ABS(AX28)*0.02082+ABS(AY28)*0.01639+ABS(AZ28)*0.03333
```

- Cation: Li, Na, K, Ca, Mg, NH4, Fe và H+ (H+ = 0.992*10^(3-pH) khi có pH).
- Anion: Cl, F, SO4, HCO3, CO3.
- BO = (BM-BN)/(BM+BN), là tỉ số (nhân 100 để ra %). Hàm Python: `cb_bang_tinh`.

## 4. Nhiệt kế (trang Report)

Hàng 7 là tiêu đề cột; hàng 8 là công thức. Mỗi dòng dưới đây là `Report!<cột>8` kèm hàm Python.

```
Report!A8  =INDIRECT("Input!R"&CELL("row",A9)&"C"&CELL("col",A9),FALSE)

Report!B7  [Amorphous Silica]
Report!B8  =IF(Input!AT8=0, 0, 731/(4.52-LOG(Input!AT8))-273.15)

Report!C7  [Alpha Cristobalite]
Report!C8  =IF(Input!AT8=0,0,1000/(4.78-LOG(Input!$AT8))-273.15)

Report!D7  [Beta Cristobalite]
Report!D8  =IF(Input!AT8=0,0,781/(4.51-LOG(Input!$AT8))-273.15)

Report!E7  [Chalcedony conductive]
Report!E8  =IF(Input!AT8=0,0,1032/(4.69-LOG(Input!$AT8))-273.15)

Report!F7  [Quartz conductive]
Report!F8  =IF(Input!AT8=0,0, 0.00000031665*Input!AT8^3 - 0.00036686* Input!AT8^2 + 0.28831* Input!AT8 + 77.034 *LOG(Input!AT8) - 42.198)

Report!G7  [Quartz adiabatic]
Report!G8  =IF(Input!AT8=0,0,1522/(5.75-LOG(Input!AT8))-273.15)

Report!H7  [log (Ca^.5/Na) + 2.06]
Report!H8  =LOG(Input!$AR8^0.5/Input!$AP8)+2.06

Report!I7  [T beta = 4/3]
Report!I8  =IF(Input!AO8=0,0,1647/(LOG(Input!$AP8/Input!$AQ8)+1.333*(LOG(Input!$AR8^0.5/Input!$AP8)+2.06)+2.47)-273.15)

Report!J7  [beta]
Report!J8  =IF(AND(H8>0, I8<100), 1.333, 0.333)

Report!K7  [Na-K-Ca]
Report!K8  =IF(Input!AP8=0,0,1647/(LOG(Input!$AP8/Input!$AQ8)+J8*(LOG(Input!$AR8^0.5/Input!$AP8)+2.06)+2.47)-273.15)

Report!L7  [R factor Mg corr]
Report!L8  =IF(Input!AP8=0,0,100*(0.08226*Input!AS8/(0.08226*Input!AS8+0.0499*Input!AR8+0.02557*Input!AQ8)))

Report!M7  [delta T R<5]
Report!M8  =IF(L8=0,0,IF(L8<1.5,0.01,(-1.03+59.971*LOG(L8)+145.05*((LOG(L8))^2)-36711*((LOG(L8))^2)/(K8+273)-16700000*LOG(L8)/((K8+273)^2))))

Report!N7  [delta T R>5]
Report!N8  =IF(L8=0,0,IF(L8<1.5,0.01,(10.66-4.7415*(L8)+325.87*(LOG(L8))^2-103200*((LOG(L8))^2)/(K8+273)-19680000*((LOG(L8))^2)/((K8+273)^2)+16050000*((LOG(L8))^3)/((K8+273)^2))))

Report!O7  [Na-K-Ca Mg corr]
Report!O8  =IF(K8=0,0,IF(L8<5,IF(M8<0,K8,K8-M8),IF(N8<0,K8,K8-N8)))

Report!P7  [Na/K Fournier 1979]
Report!P8  =IF(Input!$AP8=0,0,1217/(LOG(Input!$AP8/Input!$AQ8)+1.483)-273.15)

Report!Q7  [Na/K Truesdell 1976]
Report!Q8  =IF(Input!$AP8=0,0,855.6/(LOG(Input!$AP8/Input!$AQ8)+0.8573)-273.15)

Report!R7  [Na/K Giggenbach 1988]
Report!R8  =IF(Input!$AP8=0,0,1390/(1.75-LOG(Input!$AQ8/Input!$AP8))-273.15)

Report!S7  [Na/K Tonani 1980]
Report!S8  =IF(Input!$AP8=0,0,883/(0.78-LOG(Input!$AQ8/Input!$AP8))-273.15)

Report!T7  [Na/K       Nieva & Nieva    1987]
Report!T8  =IF(Input!$AP8=0,0,1178/(1.47-LOG(Input!$AQ8/Input!$AP8))-273.15)

Report!U7  [Na/K   Arnorsson  1983]
Report!U8  =IF(Input!$AP8=0,0,933/(0.993-LOG(Input!$AQ8/Input!$AP8))-273.15)

Report!V7  [K/Mg Giggenbach 1986]
Report!V8  =IF(Input!AQ8=0,0,4410/(13.95-LOG(Input!AQ8^2/Input!AS8))-273.15)
```

Hàm Python: `report_bang_tinh` (một nhánh cho mỗi cột). Quy ước của bảng tính: thiếu dữ liệu thì ô bằng 0. Báo cáo của chúng tôi ghi 'không có silica' thay cho số 0 ở mẫu không có SiO2.

## 5. Toạ độ tam giác Na-K-Mg (Input!CS:CW)

```
Input!CS3  Na
Input!CT3  K
Input!CU3  Mg^0.5
Input!CS6  1
Input!CT6  10
Input!CU6  1000
Input!CS8  =((1-AM8)*AP8*CS$6)/((1-AM8)*AP8*CS$6+(1-AM8)*AQ8*CT$6+(((1-AM8)*AS8)^0.5)*CU$6)
Input!CT8  =((1-AM8)*AQ8*CT$6)/((1-AM8)*AP8*CS$6+(1-AM8)*AQ8*CT$6+(((1-AM8)*AS8)^0.5)*CU$6)
Input!CU8  =((((1-AM8)*AS8)^0.5)*CU$6)/((1-AM8)*AP8*CS$6+(1-AM8)*AQ8*CT$6+(((1-AM8)*AS8)^0.5)*CU$6)
Input!CV8  =0.5774*CS8+1.1547*CU8
Input!CW8  =IF(ISERROR(CS8),-1,CS8)
```

Hệ số `Input!CS6:CU6` = 1, 10, 1000 (tức Na/1000 : K/100 : sqrt(Mg)). Hàm Python: `nkm_toa_do`.

## 6. Khảo sát trang ẩn Tgrid và Ref (đường Na-K-Mg)

**Tgrid** (ẩn). Chỉ chứa dữ liệu lưới tam giác: đường viền (`Tgrid!A5:B8`), lưới phần trăm A, B, C (`Tgrid!D5:Q22`), lưới tam giác dạng cation (`Tgrid!D35:Q42`) và anion (`Tgrid!D46:Q53`), lưới Piper (`Tgrid!D58:L65`). KHÔNG có đường cân bằng hoàn toàn và KHÔNG có ranh giới nước chưa trưởng thành.

**Ref** (ẩn). Có cả hai đường, ở dạng công thức:

| Nội dung | Ô | Ghi chú |
| --- | --- | --- |
| Nhiệt độ các điểm | `Ref!B31:B49` | 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 380, 420, 550 °C; hàng 50 không có nhiệt độ (đỉnh K) |
| Na theo nhiệt độ (K = 1) | `Ref!D31:D49` | `=10^((1390/(B31+273))-1.75)` |
| K | `Ref!E31:E49` | hằng 1 |
| Mg theo nhiệt độ | `Ref!G31:G49` | `=10^(4410/(B31+273)-14)` |
| Đường cân bằng hoàn toàn: phần Na, K, sqrt(Mg) | `Ref!AK31:AM50` | `=($D31*$AK$3)/($D31*$AK$3+$E31*$AL$3+$G31^0.5*$AM$3)` |
| Đường cân bằng hoàn toàn: toạ độ X, Y | `Ref!AN31:AO50` | `=0.5774*AK31+1.1547*AM31` ; `=AK31` |
| Hệ số của đường chưa trưởng thành | `Ref!AP30:AQ30` | ô AP30 = `K/Na factor=`, ô AQ30 = 0.08 |
| Đường chưa trưởng thành: phần Na, K, sqrt(Mg) | `Ref!AP31:AR50` | `=($D31*AQ$30*$AK$3)/($D31*AQ$30*$AK$3+$E31*AQ$30*$AL$3+$G31^0.5*$AM$3)` |
| Đường chưa trưởng thành: toạ độ X, Y | `Ref!AS31:AT50` | `=0.5774*AP31+1.1547*AR31` ; `=AP31` |
| Đỉnh K (hàng cuối của cả hai đường) | `Ref!AK50:AT50` | hằng số: AK50=0, AL50=1, AM50=0; AP50=0, AQ50=1, AR50=0 |

Nhãn của hai đường nằm ở chuỗi dữ liệu của biểu đồ, không nằm ở ô:

- Trang đồ thị `Xmckn` (xl/charts/chart4.xml), chuỗi 'Equilibration line': Ref!Z31:Z46, Ref!Y31:Y46; đường vẽ làm mượt (smooth)
- Trang đồ thị `Xkmc` (xl/charts/chart5.xml), chuỗi 'Equilibration line': Ref!H31:H46, Ref!I31:I46; đường vẽ làm mượt (smooth)
- Trang đồ thị `Tnkm` (xl/charts/chart7.xml), chuỗi 'Equilibration line': Ref!AN32:AN50, Ref!AO32:AO50; đường vẽ làm mượt (smooth)
- Trang đồ thị `Tnkm` (xl/charts/chart7.xml), chuỗi 'immature waters': Ref!AS31:AS50, Ref!AT31:AT50; đường vẽ làm mượt (smooth)

Cách đọc: đường 'Equilibration line' là đường cân bằng hoàn toàn (Na/K theo `1390/(T+273)-1.75`, K/Mg theo `4410/(T+273)-14`). Đường 'immature waters' có cùng tỉ lệ K/Na nhưng nhân Na và K với 0.08 trước khi chuẩn hoá, nên nằm gần góc sqrt(Mg) hơn. Hệ số 0.08 lấy từ bảng tính (theo bản v3 không chính thức). Hình 3 của báo cáo UNU-GTP số 17 (tr. 406) cũng vẽ đường 'Immature waters'; agent kiểm đối chiếu bằng mắt thấy đỉnh đường này khoảng 0,21 trên trục Na và đỉnh đường cân bằng khoảng 0,56, gần với 0,21 và 0,57 của bảng tính. Chưa đo tọa độ trên hình, nên hệ số 0.08 mới được ủng hộ ở mức bằng mắt.

Hàm Python: `nkm_duong` (dựng lại hai đường từ công thức Ref), `phan_loai_nkm`.

## 7. Quan sát về bảng tính (ghi lại, không sửa)

1. **Hệ số Fe đổi theo hàng.** `Input!BM8:BM27` dùng `BG$6` = 0.03581 cho Fe; `Input!BM28:BM37` nhập thẳng `0.05372`. Các hệ số còn lại giống nhau. (Suy luận, chưa có nguồn: 0.03581 và 0.05372 lần lượt là 2/55.845 và 3/55.845, tức Fe2+ và Fe3+.) Mẫu thứ 21..24 (hàng 28..31) của chúng ta bị ảnh hưởng. Ảnh hưởng nhỏ; xem cột độ nhạy trong `ket-qua/can-bang-dien-tich.csv`.
2. **`Report!I8` dùng điều kiện `Input!AO8=0` (Li)** thay vì `AP8` (Na). Dữ liệu Bảng 2 có Li ở cả 24 mẫu, nên không ảnh hưởng kết quả của chúng ta. Nếu thiếu Li, `I` bằng 0 và hệ số beta chọn nhánh 1.333.
3. **Cột tên mẫu lệch một hàng.** `Report!A8` đọc `Input!A9` (công thức `INDIRECT("Input!R"&CELL("row",A9)...)`). Trong bảng tính gốc tên 'FM-1' nằm ở `Input!A9` còn dữ liệu của nó ở hàng 8. Bản sao kiểm chéo ghi tên ở `A(r+1)`.
4. **Report không áp hệ số hơi.** Trang Info nói hệ số hơi (Input!I) được áp cho giá trị nhiệt kế, nhưng công thức Report dùng thẳng `Input!AT`, `AP`, `AQ`... không nhân (1-AM). Bảng 2 không có phần hơi, nên không ảnh hưởng.
5. **`Report!O` (Na-K-Ca hiệu chỉnh Mg) dùng nhánh R>5 cho mọi R từ 5 trở lên**, không giới hạn trên. Chỉ ghi lại.
6. **Công thức `Input!DL8` (cột Piper) tham chiếu `$AY88`** (hàng +80) thay vì `$AY8`. Cột này không dùng ở bước 2-5. Chỉ ghi lại.
7. **Quartz conductive (`Report!F`)** là đa thức theo `Input!DC7` ghi chú 'Fournier & Potter 1982'. Các ô khác không ghi nguồn tài liệu ngoài tên nhiệt kế ở hàng 7.
8. **Trang Info** nói Report có 'Na-K-Ca' và 'Na/K' thêm ở v3 và sửa hiệu chỉnh Mg ở v2/v3. Đó là lịch sử do người viết bảng tính ghi, chưa kiểm được.

