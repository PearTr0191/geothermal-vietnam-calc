# R4 – Kiểm tra vật lý tại Bang

**Trạng thái: agent đã làm; agent khác kiểm hai lần, lần 2 kết luận đạt (xem `kiem-tra.md`); chưa có người kiểm.**
Chưa đưa số nào vào đề cương trước khi Quý hoặc Thành kiểm từng con số.

## Đầu vào

| Tệp | SHA-256 | Ghi chú |
|---|---|---|
| `data/tran-anh-vu-2017.pdf` | `4871dc9c86c617b915d3c0846ba4789854f206d0f59277bfeb97033fd592a88c` | Tran Anh Vu et al. 2017, Vietnam J. Earth Sci. 39(3): 289–302. Trạng thái đọc: toàn văn (văn bản qua pdftotext; Hình 8 xem bằng ảnh). |
| `input/thong-so.csv` | `67022742335ce844d145d3288a15c2d5cdd523feb9e0c398a96198b6b754a7e6` | Số liệu chép từ bài, mỗi dòng có trang, vị trí, câu gốc. |
| `input/trich-dan.md` | `c7b5978b121369c741520fa49f7a5a289c68e59dccdddbd56864f4328873e21c` | Câu tiếng Anh gốc và ghi chú. |
| `input/hinh8-tr298-400dpi.png` | `f9709c326484545f34c305b8fdfdd713ba60249d66dbf26db17321e50091f45a` | Ảnh cắt Hình 8 (tr. 298), render bằng `pdftoppm -f 10 -l 10 -r 400 -x 560 -y 680 -W 1120 -H 880`. Số đọc đã kiểm lại ở 800 dpi. |

Nguồn thứ hai theo kế hoạch (Bách khoa thư địa chất, "Địa nhiệt ứng dụng", tr. 676–679) **không có** trong `data/`. R4 không dùng số nào từ nguồn đó.

Trang PDF n = trang tạp chí 288 + n.

## Cách chạy

```
cd results/R4
python3 -I tinh.py
```

Đã chạy với Python 3.13.18. Chỉ dùng thư viện chuẩn (`csv`, `pathlib`, `platform`). Không có số ngẫu nhiên.
Ra: `ket-qua.csv` (SHA-256 `3125e32edaee96f0d333ba7153ebcc45601a730167ea5f6f786e4dde6f38e52b`), `ket-qua.md` (`c1968772253cccbaaa6add0664cdeede8af41510ee2880d3f36ed9efe1b5acbd`). Mã: `tinh.py` (`c610c04738640cc87dee3397bcdcb56720d1478ec1bf7073cdb7ae506e3e20a0`).

## Kết quả

| Đại lượng | Giá trị | Nguồn |
|---|---|---|
| q (thân bài) | 83,6 mW/m² | tr. 296, mục 2.2.4 |
| q (tóm tắt) | 83,4 mW/m² | tr. 289, Abstract |
| G | 4,1 °C/100 m = 0,041 K/m | tr. 289 và tr. 296 |
| k bài nêu (đo mẫu lõi, theo lời bài) | 2,1 W/(m·K) | tr. 296 |
| **k = q/G** | **2,04 W/(m·K)** (2,03 nếu dùng q tóm tắt) | `ket-qua.csv`: k_suy_ra |
| k suy ra so với k bài | thấp hơn 2,9 % | `ket-qua.csv` |
| TR | 167–200 °C, "at the depth >2 km" | tr. 289 |
| Ts dùng cho z | 27,8 °C (đầu giếng LK1, đọc từ Hình 8, chuỗi thoi đen, log 24/11/2014) | tr. 298, Hình 8 |
| **z, TR = 167 °C** | **3,40 km** | `ket-qua.csv`: z_TR167_Ts_T_log2014_0m |
| **z, TR = 200 °C** | **4,20 km** | `ket-qua.csv`: z_TR200_Ts_T_log2014_0m |
| z khi đổi Ts (26,7 °C Hình 8; 27,1 °C Bảng 2) | 3,40–4,23 km | `ket-qua.csv` |

Gradient đọc từ Hình 8, theo từng log (`ket-qua.csv`, các dòng G_doc_hinh8_*):

| Log | Đoạn | °C/100 m |
|---|---|---|
| 09/05/2015 (log lặp lại; bài nói G tính từ log này) | 10–80 m | 1,86 |
| 09/05/2015 | 80–240 m | 4,06 |
| 09/05/2015 | 10–240 m | 3,39 |
| 24/11/2014 (đo ngay sau khoan) | 0–80 m | 0,62 |
| 24/11/2014 | 80–200 m (chuỗi chỉ tới 200 m) | 2,33 |

So với số tính tay trong kế hoạch:
- k ≈ 2,0 W/(m·K): **khớp** (mã cho 2,04).
- z ≈ 3,5–4,3 km: **gần khớp, thấp hơn khoảng 0,1 km** (mã cho 3,40–4,20 km). Lệch do Ts khác. z ở đây dùng Ts của bài Tran Anh Vu, **khác với kế hoạch** (Ts từ Bách khoa thư).

Kiểm nhất quán:
- z (3,40–4,20 km) lớn hơn 2 km, hợp với câu "TR ... at the depth >2 km" (tr. 289).
- Mô hình nhiệt độ của bài cho khoảng 200 °C ở khoảng 3 km (tr. 296–297). Bài gọi đó là "1D temperature modeling" (tr. 296). Tr. 291 bài nói dùng phần mềm "TOUTH2" dọc mặt cắt MT. Hình 9 là mặt cắt 2D dọc tuyến B–B′. Ngoại suy tuyến tính cho 200 °C ở 4,20 km, sâu hơn 1,2 km. Để đạt 200 °C ở 3 km cần gradient trung bình khoảng 5,7 °C/100 m.
- z nằm giữa lớp chắn sét (2–3 km) và đáy tầng chứa (6–7 km) theo MT (tr. 295).

Chi tiết: `ket-qua.md`. Không tính Q_HIP, Pe, MW.

## Giả định

1. **Truyền nhiệt dẫn.** k = q/G và z = (TR − Ts)/G chỉ đúng khi nhiệt truyền bằng dẫn, không có đối lưu nước. Bang là vùng có nguồn nước nóng 100 °C và đứt gãy, nên giả định này có thể sai.
2. **Gradient giếng nông áp cho cả cột.** G = 4,1 °C/100 m tính từ giếng LK1 sâu 250 m. Mã dùng nó cho tới 3,4–4,2 km (gấp 14–17 lần độ sâu giếng). Coi G và k không đổi theo độ sâu.
3. **Ts.** Ts = 27,8 °C là nhiệt độ đầu giếng đọc bằng mắt trên Hình 8. Dùng một nhiệt độ nông ở đầu giếng thay cho nhiệt độ trung bình mặt đất là giả định. Đây là phương án thay thế, khác kế hoạch.
4. q = 83,6 (thân bài) được dùng làm số chính vì đi kèm câu nói cách tính. Chọn 83,4 thì k = 2,03; z không đổi (z không dùng q).
5. **Ts lấy từ log 24/11/2014.** Log này đo ngay sau khi khoan xong (tr. 296: "just after the end of drilling (24 November 2014)"), nên có thể còn nhiễu nhiệt do khoan. Độ nhạy: Ts đổi 1 °C thì z đổi khoảng 0,024 km (= 1/G).

## Chưa xác minh

- **Số đọc từ Hình 8** (27,8; 28,3; 31,1; 26,7; 28,0; 34,5; 37,7; 32,6 °C) không có trong văn bản bài. Đọc bằng mắt, sai số khoảng ±0,2 °C. Người trong nhóm cần đọc lại trên ảnh `input/hinh8-tr298-400dpi.png`.
- **Hình 8 có ba chuỗi điểm, chú giải chỉ có hai.** Chuỗi thoi tím nối đường đỏ (tới 240 m, ≈ 32,6 °C ở 240 m) không có chú giải. Bài không nói đó là gì. R4 không dùng. Thoi đen (log 2014) chỉ tới 200 m (≈ 31,1 °C).
- **q lệch giữa tóm tắt (83,4) và thân bài (83,6).** Bài không giải thích.
- **k_bài × G = 86,1 mW/m², không bằng 83,6.** Có thể do làm tròn G ("about 4.1") hoặc k khác theo đoạn sâu. Chưa rõ.
- **"2000°C" ở tr. 296** nhiều khả năng là lỗi in của 200 °C (Hình 9 có đường 200 °C). Chưa xác minh.
- Điểm 0 m của log 09/05/2015 (≈ 37,7 °C) lệch hẳn. Bài không nói vì sao. Không dùng.
- **Gradient phần nông khác nhau theo log.** Log 2014: đoạn 0–80 m gần như không có gradient (≈ 0,6 °C/100 m). Log 2015: đoạn 10–80 m khoảng 1,9 °C/100 m. G = 4,1 của bài khớp với đoạn 80–240 m của log 2015, không khớp với cả giếng (10–240 m chỉ khoảng 3,4 °C/100 m).
- Bài nói k "đo trong phòng thí nghiệm". Đó là lời của tác giả bài báo. Nhóm đề tài không đo và không lấy mẫu.
- Ts theo kế hoạch (Bách khoa thư) chưa có tệp nguồn trong `data/`. Cần tìm tệp này rồi chạy lại nếu muốn giữ phương án gốc.
- Bản sửa này chưa được agent kiểm xem lại, và chưa có người kiểm.

## Lịch sử sửa

Sau `kiem-tra.md`:
1. Bỏ dòng sai "T_log2014_240m = 32,6 °C". Thêm T_log2014_200m = 31,1 °C, T_log2014_80m = 28,3 °C và T_chuoi_tim_240m = 32,6 °C (không dùng).
2. Bỏ cách gọi "mô hình 1D" cho Hình 9; ghi rõ "1D" là chữ của bài.
3. Tách nhận xét gradient phần nông theo từng log.
4. Cột cau_goc của các dòng bảng (KB2, M1, M6) ghi dòng nguyên văn; vi_tri ghi "Đọc từ Bảng …, tr. …".
5. Thêm giả định 5 (nhiễu nhiệt do khoan; độ nhạy 0,024 km/°C).

Không đổi cách tính k và z. Kết quả k, z không đổi.
