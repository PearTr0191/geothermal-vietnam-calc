# Ghi chú nhập liệu R3 bước 1 — lần nhập A

Nguồn: unu-gtp-1996-17.pdf (UNU-GTP Reports 1996, No. 17, Tran Trong Thang). Đọc bằng mắt từ ảnh render 300 dpi (phóng 600 dpi chỗ khó). Không dùng lớp chữ OCR.

## Bảng 2 (trang PDF 5, trang in 403) → bang2.csv
- Tiêu đề nguyên văn: "TABLE 2: The chemical composition of thermal springs (in mg/kg) in the area from Quangnam-Danang to Baria-Vungtau, Vietnam"
- Tiêu đề cột in: No. | Sample | pH | Surf. temp. (°C) | Flowrate (l/s) | K | Na | Ca | Mg | Al | Li | Fe | Pb | As | B | SiO2 | SO4 | CO3 | HCO3 | CL | TDS
- Đơn vị: mg/kg (theo tiêu đề); nhiệt độ °C; lưu lượng l/s. Bảng in sẵn quay ngang.
- Không có chú thích chân bảng.
- 24 hàng, 22 cột (21 cột in + dau_vao_chu_y).
- SiO2 để trống ở 7 mẫu: M01, M03, M04, M05, M06, M08, M12. Đúng như đề cương nói.
- M53: ô trống ở Surf. temp., Flowrate, Al, Pb, As, B, CO3.
- M33, M36: ô trống ở CO3.

Ký hiệu đặc biệt / ô cần chú ý:
- Số dạng "4E-04", "9E-04"... (cột As, và Pb của M03): chép nguyên.
- Trang 5, M31, cột Mg, Al, Li, Fe: in dấu phẩy thập phân "0,69", "0,033", "0,071", "0,05". Chép nguyên (ô CSV có ngoặc kép).
- Trang 5, hàng 16, cột Sample: in "M!8" (rõ ràng là lỗi in của M18). Chép nguyên "M!8".
- Trang 5, M17, cột pH: trước "6.2" có một nét gạch xám mờ nối với đường kẻ ô. Tôi cho là vết quét, không phải dấu trừ. Ghi 6.2, đánh "pH?".
- Trang 5, M17, cột Surf. temp.: chữ số "1" của "61" in bị méo (giống "ł"). Ghi 61, đánh "surf_temp_C?".
- Giá trị in ở cột B của M05 là "0.01" (in nhạt hơn), đọc chắc chắn.

## Bảng 3 (trang PDF 6, trang in 404) → bang3.csv
- Tiêu đề nguyên văn: "TABLE 3: Some characteristics of Vietnam hot waters"
- Tiêu đề cột in: No. | Sample | Ionic balance | Heat content (kJ/kg) | Chemical geothermometer: Quartz¹ (°C), Chalc.² (°C), Na/K³ (°C) | Minerals in deep water
- Chú thích chân bảng nguyên văn: "¹ Fournier and Potter, 1982    ² Fournier, 1977    ³ Arnórsson et al., 1983"
- 24 hàng, 9 cột.
- Quartz và Chalc. trống ở 7 mẫu: M01, M03, M04, M05, M06, M08, M12. Heat content trống ở M56.
- Hàng 24 in Sample là "M56" (Bảng 2 và Bảng 5 in "M53"). Chép nguyên "M56".
- Cột Minerals in hai dòng: tôi nối hai dòng bằng một dấu cách, giữ nguyên dấu câu và khoảng trắng như in (vd "Cal.,Micr.", "Cha.,Quar.", "Anal.,Chan."; M13 kết thúc "Quar" không có dấu chấm; M08, M12 kết thúc bằng dấu phẩy).
- Số thập phân "105.0", "100.0", "116.0" giữ nguyên số 0 cuối.

## Bảng 5 (trang PDF 15, trang in 413) → bang5.csv
- Tiêu đề nguyên văn: "TABLE 5: The calculated geothermometer temperatures for 24 thermal springs in the research area"
- Tiêu đề cột in: No. | Sample | Temperature by Na-K-Mg (°C): Na/K¹, K/Mg¹ | LogQ/K (°C)² | Temperat. by mixing model (°C)³ | Average geothermometer temperature (°C)
- Chú thích nguồn phương trình (cuối bảng) nguyên văn: "¹ Giggenbach et al., 1983    ² Reed and Spycher, 1984    ³ Fournier, 1977"
- Đơn vị: °C.
- 24 hàng, 8 cột.
- Khoảng giá trị như "160-200", "130-160" chép nguyên dạng chuỗi.
- Mixing model trống ở M01, M03, M04, M05, M06, M07, M08, M12. M13 in "167" (không có ".0").
- Không có ô khó đọc.

## Tổng số ô có "?"
- 2 ô (cả hai ở bang2.csv, mẫu M17: pH, surf_temp_C).
