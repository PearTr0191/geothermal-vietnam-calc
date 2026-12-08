# Sobol (analytic + MC cross-check) for R5/R6 thermal-power product model

Scope: variance-based sensitivity (Sobol first/total order) for the thermal-power
product model used in R5/R6:

`Pth = Rg * A * h * rho_c * (T_R - T0) / t`

Only the `Pth` product factors are analyzed. **No Sobol for `Pe`** (electrical
power is a different metric; tornado P50 swings and Sobol variance shares are
also different metrics and are not compared as if interchangeable). No SALib.

## What is inside

- `sobol.py` — analytic Sobol formulas + Saltelli/Jansen MC cross-check; writes CSVs.
- `test_sobol.py` — assertions/tests (moments, hand-checked 2-factor case, MC estimator, full-run tolerance).
- `out/sobol_indices.csv` — per-scenario, per-parameter indices (main deliverable).
- `out/sobol_summary.csv` — per-scenario maxima/sums/diagnostics.

## Scenarios / parameterization

Parameter lists follow `ma-tinh-so/tornado/tornado.py` where possible (same
input CSVs, same bounds, same primary T0 per set). Constants that cancel in
variance shares (`rho_c`, `t`, fixed geometry constants) are not sampled.

| Scenario set | Factors (independent) | T0 |
|---|---|---|
| R5 set 1 (geophysical) | `A_km2 = A_dai(1.5, const) * A_rong~U(0.5,1.3)`; `h_net_km_triangular~Triangular(3,4,5)`; `deltaT_C = T_R-T0`, `T_R~U(167,200)`; `Rg~U(0.05,0.20)` | 25 C primary; 15 C USGS |
| R5 set 2 (Hung) | `b2_A_km2~U(0.76,2.28)`; `b2_h_m~U(600,800)`; `deltaT_C=b2_T_R-T0`, `b2_T_R~U(138.1,214.0)`; `phi_term_1_minus_phi = 1-phi ~ U(0.93,0.97)`; `b2_Rg~U(0.10,0.25)` | 25 C primary; 15 C USGS |
| R6 (Quynh Phu-Hung Ha) | `h_m~U(50,55)`; `deltaT_C=T_R-T0`, `T_R~U(37,50)`; `Rg~U(0.05,0.20)` | 23.4 C primary; 15 C; 27 C |

Notes:
- **Set 1 `h` is one triangular variable** (task requirement): `h_net = h_day - h_dinh`
  is modeled as `Triangular(min=3, mode=4, max=5) km`. The bounds match the
  input bounds (`h_day` 6-7 km, `h_dinh` 2-3 km => net 3-5 km); mode 4 km is
  the midpoint/mean of the two uniform inputs. Tornado varies `h_day` and
  `h_dinh` separately for OAT swings; Sobol uses the single net-thickness factor
  as specified.
- `deltaT = T_R - T0` is uniform because `T_R` is uniform and `T0` is a fixed
  scenario constant (same role as tornado's fixed primary T0).
- R5 set 2 porosity enters the product as `(1-phi)`. Sensitivity is reported for
  the product factor `phi_term_1_minus_phi` (same variance contribution as a
  linear transform of `phi`; named explicitly to avoid ambiguity).

## Analytic formulas (exact, independent product factors)

For `Y = Π X_i`, with independent factors:

- `V_i  = Var(X_i) * Π_{j!=i} E[X_j]^2`
- `V_Ti = Var(X_i) * Π_{j!=i} E[X_j^2]`
- `Var(Y) = Π E[X_i^2] - Π E[X_i]^2`
- `S1_i = V_i / Var(Y)`
- `ST_i = V_Ti / Var(Y)`

Moments used:
- Uniform `U(a,b)`: `E[X]=(a+b)/2`, `Var=(b-a)^2/12`, `E[X^2]=(a^2+ab+b^2)/3`
- Triangular `Tri(a,c,b)`: `E[X]=(a+b+c)/3`, `Var=(a^2+b^2+c^2-ab-ac-bc)/18`, `E[X^2]=Var+E[X]^2`
- Scaled uniform `s*U(a,b)`: moments scaled by `s`, `s^2`, `s^2`.

## Monte Carlo cross-check

- Seed: `20261114`
- Base sample size: `N_base = 100000` per scenario
- Sampling: two independent base matrices `A,B` (N x k), plus `k` pick-freeze matrices `AB_i` (column `i` from `B`, others from `A`); total model evaluations per scenario = `N*(k+2)`.
- Estimators (independent-sample, appropriate for MC; analytic formulas are not reused as MC estimators):
  - First order (Saltelli 2010): `S1_i = mean(f(B) * (f(AB_i) - f(A))) / Var_pooled`
  - Total order (Jansen 1999): `ST_i = mean((f(A) - f(AB_i))^2) / (2 * Var_pooled)`
- `Var_pooled` is the unbiased sample variance of the pooled `[f(A), f(B)]` sample.

## Pass tolerance

Hard pass tolerance in tests: `abs_diff_S1 <= 0.02` and `abs_diff_ST <= 0.02`
for every parameter/scenario (N_base=100000). This is a conservative bound for
the Saltelli/Jansen estimator at this sample size; observed maxima from the
recorded run are much smaller (see Results).

## Results (recorded run)

Command:

```powershell
cd D:\Projects\FLSS-ISEF\ma-tinh-so\sobol
python sobol.py
python test_sobol.py
```

Recorded max absolute differences (analytic vs MC, seed=20261114, N_base=100000):

| Scenario | max |dS1| | max |dST| | sum S1 (analytic) | sum ST (analytic) |
|---|---:|---:|---:|---:|
| R5_set1_geophysical__T0=25C_primary | 0.00928031 | 0.00475760 | 0.949347576 | 1.051214958 |
| R5_set1_geophysical__T0=15C_USGS | 0.00927959 | 0.00476295 | 0.949634961 | 1.050909106 |
| R5_set2_Hung__T0=25C_primary | 0.00415449 | 0.00225887 | 0.948021907 | 1.052888090 |
| R5_set2_Hung__T0=15C_USGS | 0.00425934 | 0.00228133 | 0.949400073 | 1.051437459 |
| R6_QP_HH__T0=23.4C_primary | 0.01277050 | 0.00261802 | 0.973090724 | 1.026929048 |
| R6_QP_HH__T0=15C_USGS | 0.01556300 | 0.00229000 | 0.984416789 | 1.015594422 |
| R6_QP_HH__T0=27C_ThaiBinh | 0.01079410 | 0.00340525 | 0.964535477 | 1.035490761 |

All within tolerance (`<= 0.02`). Largest observed S1 error is 0.01556
(R6, T0=15C, `Rg`) - within MC sampling noise for N_base=100000.

## Caveats

- Analytic and MC agree within the stated tolerance; no forced agreement.
- `sum S1 < 1` and `sum ST > 1` are expected for non-additive product models
  (interaction terms exist). This is not an error.
- Sobol variance shares rank/global-sensitivity by variance contribution; they
  are not the same as tornado OAT P50 swings (different metric).
- R5 set 1 uses one triangular `h_net` factor by instruction; tornado's OAT
  used separate `h_day`/`h_dinh` swings. Results are therefore not directly
  comparable row-by-row to tornado parameter rows.
- `T0` is a scenario constant (not a sampled factor), consistent with tornado
  handling.
- The MC check is a numerical cross-check of the analytic implementation/encoding,
  not an independent physical validation.
