# R7: các việc còn lại của kết quả 3, 5 và 6

Trạng thái: agent đã làm, một agent khác đã kiểm (`kiem-tra.md`, đạt có điều kiện; các điểm câu chữ đã sửa); chưa có người trong nhóm kiểm. Ngày 14/11/2026.

- `tinh_r7.py` → `ket-qua-r7.md`: exergy theo IAPWS-IF97 và công suất điện của Bang; phép kiểm (b), (c), (d), (e); tính ngược thể tích tầng chứa sâu bồn sông Hồng. Cần `iapws` 1.5.5. Hạt giống 20261114.
- `na-k-mg/do_nhay_he_so.py` → `do-nhay-he-so.md`: độ nhạy của phân loại Na–K–Mg theo hệ số f.
- `mc-kich-ban/mc_kich_ban.py` → `mc-kich-ban.md`, `mc-kich-ban.csv`, `mc-kich-ban-so-sanh.csv`: Monte Carlo Uniform([lo, hi]) của kịch bản bỏ mẫu gắn cờ, kèm so sánh với phương pháp rời rạc cũ và phép nhạy chỉ silica.
- Nguồn Giggenbach 1988, Geochim. Cosmochim. Acta 52: 2749–2765: chỉ có `nguon/gg.txt` cục bộ; `giggenbach-1988.pdf` chưa có trong thư mục. Phương trình (13) bị OCR hỏng chỉ số trên vẫn cần đối chiếu mắt với PDF gốc (bản tham chiếu trên literature.wolkersdorfer.info, không phải trang nhà xuất bản; SHA-256 đã ghi: a03427968f074b6fc2371dba034293770c6cdcba5867f5d5453a6f0553292fb7).
