# Bàn tính tay — P (mô hình toán), bộ 2 — Hung, T0 = 25 °C

**Mục tiêu:** Tính lại theo tay số nhiệt Q, công suất nhiệt MWth và công suất điện MWe cho hệ thống nhiệt địa nhiệt bộ 2 (Hung), T0 = 25 °C, tại **giá trị giữa khoảng** của mọi đầu vào. Mọi phép tính đều dùng máy tính (node.js), ghi lại lệnh và kết quả. Kết quả phải khớp `ma-tinh-so/results/kiem-a/kiem-a-result.csv` dòng 16–17 (R5-bo2, T0=25).

---

## 1. Các tham số đầu vào (giá trị giữa khoảng)

| Ký hiệu | Ý nghĩa | Giá trị | Đơn vị | Nguồn khoảng |
|---|---|---|---|---|
| A | Diện tích | 1,52 | km² | 0,76–2,28 (Hung 2008) |
| h | Chiều dày chứa nhiệt | 700 | m | 600–800 (Hung 2008) |
| T_R | Nhiệt độ tầng chứa | 176,05 | °C | 138,1–214 (Hung 2008) |
| T0 | Nhiệt độ tham chiếu | 25 | °C | kịch bản |
| φ | Độ rỗng | 5 | % | 3–7 (Hung 2008) |
| ρr | Khối lượng riêng đá | 2500 | kg/m³ | Hung 2008 |
| cr | Nhiệt dung riêng đá | 972 | J/(kg·K) | 0,972 kJ/(kg·K) |
| ρc | Tích dung nhiệt khối | 2,3085×10⁶ | J/(m³·K) | (1−φ)·ρr·cr |
| Rg | Tỷ lệ thu hồi | 0,175 | — | 0,10–0,25 (Hung 2008) |
| L | Thời gian khai thác | 30 | năm | Cuong & Anh 2008 |
| s_nam | Giây trong 1 năm | 3,15576×10⁷ | s/năm | — |
| nc | Hệ số chuyển đổi (10 %) | 0,10 | — | đối chứng |
| F | Hệ số vận hành | 0,95 | — | R5/thong-so.csv |
| ν | Hệ số sử dụng | 0,4 | — | USGS Circular 790 |
| ε | Hiệu suất công khả dụng | 0,1934 | — | IAPWS-IF97, T0=25 |

**Lưu ý:** ρc = (1−φ)·ρr·cr, **có trừ phần nước** (φ = 5%). Không dùng 2,43×10⁶ (giá trị không trừ φ) — giá trị đó trái với câu trọng tài #8 (2,26–2,36 J/(cm³·°C)).

---

## 2. Tính tích dung nhiệt khối ρc

**Công thức:** ρc = (1 − φ) · ρr · cr

```bash
node -e "const phi=0.05, rho_r=2500, c_r=972; const rho_c=(1-phi)*rho_r*c_r; console.log('rho_c =', rho_c, 'J/m3K =', (rho_c/1e6).toFixed(4), 'J/cm3C');"
```
**Kết quả:** `rho_c = 2308500 J/m3K = 2.3085 J/cm3C`

→ **ρc = 2,3085×10⁶ J/(m³·K)** (≈ 2,31 J/(cm³·°C), trong khoảng 2,26–2,36)

---

## 3. Tính thể tích

**Công thức:** V = A · h

```bash
node -e "const A_m2 = 1.52 * 1e6; const V = A_m2 * 700; console.log('A_m2 =', A_m2, 'V =', V.toExponential(4));"
```
**Kết quả:** `A_m2 = 1520000 V = 1.0640e+9`

→ **V = 1,064×10⁹ m³**

---

## 4. Tính chênh lệch nhiệt độ

**Công thức:** ΔT = T_R − T0

```bash
node -e "console.log('dT =', 176.05 - 25);"
```
**Kết quả:** `dT = 151.05`

→ **ΔT = 151,05 K**

---

## 5. Tính tổng năng lượng nhiệt Q

**Công thức:** Q = ρc · V · ΔT

```bash
node -e "const rho_c = 2.3085e6; const V = 1.064e9; const dT = 151.05; const Q = rho_c * V * dT; console.log('Q =', Q.toExponential(6));"
```
**Kết quả:** `Q = 3.710157e+17`

→ **Q = 3,7102×10¹⁷ J**

---

## 6. Tính công suất nhiệt MWth

Tổng thời gian khai thác (giây):
```bash
node -e "const L_s = 30 * 3.15576e7; console.log('L_s =', L_s);"
```
**Kết quả:** `L_s = 946728000`

Năng lượng thu hồi Rg·Q:
```bash
node -e "console.log('Rg*Q =', 0.175 * 3.710157e17);"
```
**Kết quả:** `Rg*Q = 6.492774e+16`

Công suất nhiệt:
```bash
node -e "const MWth = 0.175 * 3.710157e17 / 946728000; console.log('MWth =', (MWth/1e6).toFixed(4));"
```
**Kết quả:** `MWth = 68.5812`

→ **MWth ≈ 68,58 MWth** (khớp `kiem-a-result.csv` dòng 16: 68,5812)

---

## 7. Tính công suất điện MWe

### Cách 1 — Hệ số 10 % (nc/F)
```bash
node -e "const MWth = 68.5812; const MWe1 = MWth * 0.10 / 0.95; console.log('MWe (nc) =', MWe1.toFixed(4));"
```
**Kết quả:** `MWe (nc) = 7.2191`

→ **MWe (10 %) ≈ 7,22 MWe** (khớp `kiem-a-result.csv` dòng 17: 7,2191)

### Cách 2 — Công khả dụng (ν·ε/F)
```bash
node -e "const MWth = 68.5812; const MWe2 = MWth * 0.4 * 0.1934 / 0.95; console.log('MWe (nu*eps) =', MWe2.toFixed(4));"
```
**Kết quả:** `MWe (nu*eps) = 5.5847`

→ **MWe (công khả dụng) ≈ 5,58 MWe**

---

## 8. Tham khảo — Giá trị P50 từ Monte Carlo (R5 bộ 2, T0 = 25 °C)

| Nhóm | Giá trị P50 | Đơn vị |
|---|---|---|
| Q | 3,606×10¹⁷ | J |
| MWth | 63,44 | MWth |
| MWe (10 %) | 6,68 | MWe |
| MWe (công khả dụng) | 5,16 | MWe |

*Giá trị trên từ `ma-tinh-so/results/R5-nhiet-tich-tru-bang/ket-qua-monte-carlo.csv` dòng `bo=2;T0=B` (P50). Bàn tính tay dùng giá trị giữa khoảng nên ra 68,58 MWth; Monte Carlo lấy trung vị của phân bố lệch nên P50 thấp hơn (63,44). Chênh lệch này là bình thường, không phải lỗi.*

---

## 9. Kết quả cuối cùng (bàn tính tay, bộ 2 Hung, T0 = 25 °C, giá trị giữa khoảng)

| Nhóm | Giá trị | Đơn vị |
|---|---|---|
| ρc | 2,3085×10⁶ | J/(m³·K) |
| V | 1,064×10⁹ | m³ |
| ΔT | 151,05 | K |
| Q | 3,7102×10¹⁷ | J |
| MWth | 68,58 | MWth |
| MWe (10 %) | 7,22 | MWe |
| MWe (công khả dụng) | 5,58 | MWe |