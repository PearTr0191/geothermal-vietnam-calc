# Ghi chú nhập liệu R3 bước 1 — lần nhập B

Nguồn: UNU-GTP Reports 1996, Number 17, Tran Trong Thang (unu-gtp-1996-17.pdf). Đọc bằng mắt từ ảnh render 300 dpi, có cắt phóng. Không dùng lớp chữ OCR.

## Bảng 2 (trang PDF 5, trang in 403, in xoay ngang)

Tiêu đề nguyên văn:
"TABLE 2: The chemical composition of thermal springs (in mg/kg) in the area from Quangnam-Danang to Baria-Vungtau, Vietnam"

Tiêu đề cột in: No. | Sample | pH | Surf. temp. (°C) | Flowrate (l/s) | K | Na | Ca | Mg | Al | Li | Fe | Pb | As | B | SiO2 | SO4 | CO3 | HCO3 | CL | TDS
Tên cột CSV: No, Sample, pH, Surf_temp_C, Flowrate_l_s, K, Na, Ca, Mg, Al, Li, Fe, Pb, As, B, SiO2, SO4, CO3, HCO3, CL, TDS, dau_vao_chu_y.
Đơn vị: mg/kg (theo tiêu đề) cho các chất; nhiệt độ °C; lưu lượng l/s; pH không đơn vị.
Bảng không có cột F. Cột clorua in là "CL" (chữ L hoa).

Ô trống in (để trống trong CSV):
- SiO2 trống ở 7 mẫu: M01, M03, M04, M05, M06, M08, M12. Khớp với đề cương "bảy mẫu không có silica".
- CO3 trống ở M33, M36, M53.
- M53: trống Surf. temp, Flowrate, Al, Pb, As, B.

Ký hiệu đặc biệt / ô cần lưu ý:
- As và một ô Pb in dạng số mũ: "4E-04", "9E-04"... Chép nguyên.
- Hàng 21 (M31): Mg "0,69", Al "0,033", Li "0,071", Fe "0,05" in dấu phẩy thập phân. Chép nguyên (CSV có ngoặc kép).
- Hàng 16: tên mẫu in "M!8" (dấu chấm than). Chép nguyên. Bảng 3 và Bảng 5 in "M18".
- Hàng 15 (M17), cột pH: có vết gạch mờ trước "6.2", màu nhạt hơn mực, chạm đường kẻ ô. Chọn "6.2" (coi là vết bẩn bản quét, không phải dấu trừ). Đánh dấu "pH?".
- Hàng 15 (M17), Surf. temp: chữ "1" trong "61" in hơi lệch nét. Đọc rõ là 61, không đánh dấu.
- Hàng 1 (M01): TDS in "1401" (cao bất thường so với các ion). Chép nguyên, không sửa.
- B ở M22, M24 có 4 chữ số thập phân (0.0145, 0.0575); SiO2 M22 "71.945". Chép nguyên.

## Bảng 3 (trang PDF 6, trang in 404)

Tiêu đề nguyên văn: "TABLE 3: Some characteristics of Vietnam hot waters"

Tiêu đề cột in: No. | Sample | Ionic balance | Heat content (kJ/kg) | Chemical geothermometer: Quartz¹ (°C), Chalc.² (°C), Na/K³ (°C) | Minerals in deep water
Tên cột CSV: No, Sample, Ionic_balance, Heat_content_kJ_kg, Quartz_C, Chalc_C, Na_K_C, Minerals_in_deep_water, dau_vao_chu_y.
Đơn vị: Ionic balance không ghi đơn vị; heat content kJ/kg; nhiệt kế °C.

Chú thích cuối bảng nguyên văn:
"¹ Fournier and Potter, 1982    ² Fournier, 1977    ³ Arnórsson et al., 1983"

Ô trống in: Quartz và Chalc. trống ở M01, M03, M04, M05, M06, M08, M12 (đúng 7 mẫu thiếu SiO2). Heat content trống ở M56.
Lưu ý:
- Hàng 24 in "M56", trong khi Bảng 2 và Bảng 5 in "M53". Chép nguyên.
- Cột khoáng vật chép nguyên văn, kể cả dấu câu không đều ("Cal.,Micr.", "Cha.,Quar.", dấu phẩy cuối "Fluo.,", "Quar" không chấm ở M13). Dòng ngắt trong ô được nối bằng một dấu cách.
- Na/K: "105.0", "116.0" giữ ".0"; M08 in "95", M09 in "150" (không có thập phân).

## Bảng 5 (trang PDF 15, trang in 413)

Tiêu đề nguyên văn: "TABLE 5: The calculated geothermometer temperatures for 24 thermal springs in the research area"

Tiêu đề cột in: No. | Sample | Temperature by Na-K-Mg (°C): Na/K¹, K/Mg¹ | LogQ/K (°C)² | Temperat. by mixing model (°C)³ | Average geothermometer temperature (°C)
Tên cột CSV: No, Sample, NaKMg_Na_K_C, NaKMg_K_Mg_C, LogQ_K_C, Mixing_model_C, Average_geothermometer_C, dau_vao_chu_y.
Đơn vị: °C.

Hàng chú thích nguồn phương trình cuối bảng, nguyên văn:
"¹ Giggenbach et al., 1983    ² Reed and Spycher, 1984    ³ Fournier, 1977"

Ô trống in: mixing model trống ở M01, M03, M04, M05, M06, M07, M08, M12.
Ký hiệu: nhiều ô là khoảng "160-200", "130-160"... (dấu gạch nối). Chép nguyên dạng chuỗi.
Lưu ý: mixing model M13 in "167" (không ".0"); Average M08 in "95.0". Chép nguyên.

## Tổng số ô đánh dấu "?"
1 ô: Bảng 2, M17, pH.
