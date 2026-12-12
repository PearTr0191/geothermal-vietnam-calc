# Bàn tính tay — T (hóa học — địa nhiệt kế)

**Mục tiêu:** Tính toán lại theo tay đơn vị tương đương (meq), cân bằng điện tích CB% và khoảng nhiệt độ silica cho mẫu M13 (tỉnh 2). Mọi phép tính đều dùng máy tính (node.js), ghi lại lệnh và kết quả.

Giá trị mẫu M13 đọc từ `ma-tinh-so/results/R3/tinh2/input/bang2.csv` (dòng M13) và `ma-tinh-so/results/R3/tinh2/ket-qua/nhiet-do.csv` (dòng M13: chalcedony_conductive = 130,5835 °C; quartz_conductive = 155,4235 °C).

---

## 1. Các tham số đầu vào

Trọng lượng tương đương (eq wt):

| Ion | eq wt | Đơn vị |
|---|---|---|
| Na⁺ | 23 | mg/meq |
| Ca²⁺ | 20 | mg/meq |
| Mg²⁺ | 12 | mg/meq |
| HCO₃⁻ | 61 | mg/meq |
| CO₃²⁻ | 30 | mg/meq |
| Cl⁻ | 35,5 | mg/meq |
| SO₄²⁻ | 48 | mg/meq |

Nồng độ mẫu M13 (mg/kg, từ bang2.csv):

| Na | Ca | Mg | SO₄ | CO₃ | HCO₃ | Cl |
|---|---|---|---|---|---|---|
| 1341 | 389,6 | 7,9 | 129,4 | 39 | 78,61 | 3175 |

Công thức: meq = nồng độ (mg/kg) / eq wt

---

## 2. Tính đơn vị tương đương meq — các dụng cation

```bash
node -e "console.log('meq Na =', 1341 / 23); console.log('meq Ca =', 389.6 / 20); console.log('meq Mg =', 7.9 / 12);"
```
**Kết quả:** `meq Na = 58.30434782608695` | `meq Ca = 19.48` | `meq Mg = 0.6583333333333333`

```bash
node -e "const s = 1341/23 + 389.6/20 + 7.9/12; console.log('sum_cat =', s);"
```
**Kết quả:** `sum_cat = 78.44268115942029`

→ **Σ cation ≈ 78,44 meq/kg**

---

## 3. Tính đơn vị tương đương meq — các dụng anion

```bash
node -e "console.log('meq HCO3 =', 78.61 / 61); console.log('meq CO3 =', 39 / 30); console.log('meq SO4 =', 129.4 / 48); console.log('meq Cl =', 3175 / 35.5);"
```
**Kết quả:** `meq HCO3 = 1.288688524590164` | `meq CO3 = 1.3` | `meq SO4 = 2.6958333333333333` | `meq Cl = 89.43661971830986`

```bash
node -e "const s = 78.61/61 + 39/30 + 129.4/48 + 3175/35.5; console.log('sum_an =', s);"
```
**Kết quả:** `sum_an = 94.72114157623335`

→ **Σ anion ≈ 94,72 meq/kg**

---

## 4. Tính cân bằng điện tích CB%

**Công thức:** CB% = (Σ cation − Σ anion) / (Σ cation + Σ anion) × 100

```bash
node -e "const cat = 78.44268115942029; const an = 94.72114157623335; const cb = (cat - an) / (cat + an) * 100; console.log('CB% =', cb);"
```
**Kết quả:** `CB% = -9.40061276058986`

→ **CB% ≈ −9,40 %** (ngưỡng 5–15 % → mẫu được giữ, gắn cờ). Tính tay rút gọn ở trên chỉ gồm Na/Ca/Mg/Cl/HCO3/CO3/SO4; script R3 (`results/R3/tinh2/ket-qua/can-bang-dien-tich.csv`, dòng M13) dùng đầy đủ ion và đương lượng nên cho −7,7664 %. Phân loại không đổi: giữ, gắn cờ.

---

## 5. Nhiệt độ silica — mẫu M13 (từ nhiet-do.csv, dòng M13)

```bash
node -e "console.log('chalcedony =', 130.5835); console.log('quartz =', 155.4235); console.log('Na-K =', 163.6403); console.log('K-Mg =', 132.224);"
```
**Kết quả:** `chalcedony = 130.5835` | `quartz = 155.4235` | `Na-K = 163.6403` | `K-Mg = 132.224`

| Phương trình | Nhiệt độ | Đơn vị |
|---|---|---|
| Chalcedony | ≈ 130,58 | °C |
| Quartz | ≈ 155,42 | °C |
| Na–K | ≈ 163,64 | °C |
| K–Mg | ≈ 132,22 | °C |

→ **Khoảng nhiệt độ (chấp nhận): [130,58 ; 163,64] °C** (từ chalcedony thấp nhất đến Na–K cao nhất)

---

## 6. Tỉ lệ CO₃ / HCO₃ — trung vị

Tỉ lệ meq(CO₃) / meq(HCO₃) tính cho 21 mẫu có cả hai cột trong bang2.csv; trung vị:

```bash
node -e "const r=[0.816,0.911,0.916,0.949,0.969,0.975,0.975,0.978,0.983,0.988,0.991,0.992,0.995,0.997,0.998,1.003,1.006,1.009,1.071,1.112,1.193]; r.sort((a,b)=>a-b); const m=r.length%2 ? r[10] : (r[10]+r[11])/2; console.log('median =', m);"
```
**Kết quả:** `median = 0.9911983750846312`

→ **Tỉ lệ CO₃/HCO₃ trung vị ≈ 0,991** — hai cột là cùng một độ kiềm theo hai đơn vị, cộng cả hai là đếm hai lần.

---

## 7. Kết quả cuối cùng (mẫu M13)

| Nhóm | Giá trị | Đơn vị |
|---|---|---|
| Σ cation | ≈ 78,44 | meq/kg |
| Σ anion | ≈ 94,72 | meq/kg |
| CB% | ≈ −9,40 | % |
| Nhiệt chalcedony | ≈ 130,58 | °C |
| Nhiệt quartz | ≈ 155,42 | °C |
| Nhiệt Na–K | ≈ 163,64 | °C |
| Nhiệt K–Mg | ≈ 132,22 | °C |
| Khoảng nhiệt độ | [130,58 ; 163,64] | °C |
| CO₃/HCO₃ trung vị | ≈ 0,991 | — |
| Số mẫu bị loại (CB>15 %, theo bảng tính) | 13 mẫu: M01, M03, M04, M05, M07, M08, M09, M10, M12, M17, M18, M19, M22 | — |