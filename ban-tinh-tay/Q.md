# Bàn tính tay — Q (vật lý)

**Mục tiêu:** Tính toán lại theo tay dẫn thermal k, độ sâu gốc z và công suất nhiệt tương đương luồng tự nhiên. Mọi phép tính đều dùng máy tính (node.js), ghi lại lệnh và kết quả.

---

## 1. Các tham số đầu vào

| Ký hiệu | Ý nghĩa | Giá trị | Đơn vị |
|---|---|---|---|
| q | Luồng nhiệt mặt đất | 0,0836 | W/m² |
| G | Gradient nhiệt độ | 0,041 | K/m |
| T_s | Nhiệt độ bề mặt | 27,8 | °C |
| T_R (1) | Nhiệt độ khoáng nước gốc (trường 1) | 167 | °C |
| T_R (2) | Nhiệt độ khoáng nước gốc (trường 2) | 200 | °C |
| Q̇_nat (40 l/s) | Công suất luồng tự nhiên 40 l/s | ≈ 12,8 | MWth |
| Q̇_nat (50 l/s) | Công suất luồng tự nhiên 50 l/s | ≈ 16,0 | MWth |
| T0 | Nhiệt độ tham chiếu | 25 | °C |
| T_lưu | Nhiệt độ nước lưu thông | 105 | °C |
| c_p | Dung nhiệt riêng nước | ≈ 4,0 | kJ/(kg·°C) |

---

## 2. Tính hệ số dẫn thermal k

Quy tắc Fourier: q = k · G ⇒ k = q / G

```bash
node -e "const q = 0.0836; const G = 0.041; console.log('k =', q / G);"
```
**Kết quả:** `k = 2.039024390243902`

→ **k ≈ 2,04 W/(m·K)**

---

## 3. Tính độ sâu gốc z

Mô hình nhiệt độ tuyến tính: T_R = T_s + G · z ⇒ z = (T_R − T_s) / G

Trường 1 — T_R = 167 °C:
```bash
node -e "const T_s = 27.8; const G = 0.041; const z = (167 - T_s) / G; console.log('z1 (m) =', z, '| z1 (km) =', z / 1000);"
```
**Kết quả:** `z1 (m) = 3395.1219512195116 | z1 (km) = 3.3951219512195117`

→ **z₁ ≈ 3,40 km**

Trường 2 — T_R = 200 °C:
```bash
node -e "const T_s = 27.8; const G = 0.041; const z = (200 - T_s) / G; console.log('z2 (m) =', z, '| z2 (km) =', z / 1000);"
```
**Kết quả:** `z2 (m) = 4200 | z2 (km) = 4.2`

→ **z₂ ≈ 4,20 km**

---

## 4. Công suất nhiệt của luồng tự nhiên

Công suất: Q̇ = ṁ · c_p · (T_lưu − T0)

Với ṁ ≈ 40–50 kg/s (mật độ nước ≈ 1000 kg/m³ → 40–50 l/s)

40 l/s:
```bash
node -e "const m = 40; const cp = 4.0; const dT = 105 - 25; const Qdot = m * cp * dT; console.log('Qdot_40 (kJ/s) =', Qdot, '| MWth =', Qdot / 1000);"
```
**Kết quả:** `Qdot_40 (kJ/s) = 12800 | MWth = 12.8`

→ **Q̇_nat (40 l/s) ≈ 12,8 MWth**

50 l/s:
```bash
node -e "const m = 50; const cp = 4.0; const dT = 105 - 25; const Qdot = m * cp * dT; console.log('Qdot_50 (kJ/s) =', Qdot, '| MWth =', Qdot / 1000);"
```
**Kết quả:** `Qdot_50 (kJ/s) = 16000 | MWth = 16`

→ **Q̇_nat (50 l/s) ≈ 16,0 MWth**

---

## 5. Tỷ lệ so với các công suất tham chiếu

MWth (P50, bộ 2 Hung) = 63,44 MWth; MWth (P50, bộ địa vật lý) = 282,2 MWth.

Tỷ lệ với P50 (MWth = 63,44):
```bash
node -e "const MW = 63.44009313912654; const q40 = 12.8; const q50 = 16.0; console.log('ratio cao =', MW / q40, '| ratio thấp =', MW / q50);"
```
**Kết quả:** `ratio cao = 4.95625727649426 | ratio thấp = 3.9650058211954087`

→ Cao ≈ 5,0; thấp ≈ 4,0 ⇒ tỷ lệ khoảng **4,0–5,0**

Tỷ lệ với MWth = 282,2:
```bash
node -e "const MW = 282.24638846306146; const q40 = 12.8; const q50 = 16.0; console.log('ratio cao =', MW / q40, '| ratio thấp =', MW / q50);"
```
**Kết quả:** `ratio cao = 22.050499098676674 | ratio thấp = 17.64039927894134`

→ Cao ≈ 22,0; thấp ≈ 17,6 ⇒ tỷ lệ khoảng **17,6–22,0**

---

## 6. Kết quả cuối cùng

| Nhóm | Giá trị | Đơn vị |
|---|---|---|
| k | ≈ 2,04 | W/(m·K) |
| z (T_R = 167 °C) | ≈ 3,40 | km |
| z (T_R = 200 °C) | ≈ 4,20 | km |
| Q̇_nat (40 l/s) | ≈ 12,8 | MWth |
| Q̇_nat (50 l/s) | ≈ 16,0 | MWth |
| Tỷ lệ P50 / Q̇_nat | 4,0–5,0 | — |
| Tỷ lệ 282,2 / Q̇_nat | 17,6–22,0 | — |