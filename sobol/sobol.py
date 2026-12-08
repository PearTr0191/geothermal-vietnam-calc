"""Analytic Sobol first/total-order sensitivity indices for FLSS-ISEF R5/R6 Pth.

Pth = Rg * A * h * rho_c * (T_R - T0) / t is a product of independent factors.
Constants (rho_c, t, A_dai where applicable, T0 per scenario) drop out of
variance shares. Pe is excluded (different metric; see README).

Analytic (exact for independent product factors):
  V_i  = Var(Xi) * product_{j!=i} E[Xj]^2
  V_Ti = Var(Xi) * product_{j!=i} E[Xj^2]
  Var(Y) = product E[Xj^2] - product E[Xj]^2
  S1 = V_i / Var(Y),  ST = V_Ti / Var(Y)

MC cross-check (seed 20261114, N=100000 base samples): Saltelli/Jansen
independent-sample (pick-freeze) estimator with two matrices A,B (N x k):
  S1_i = mean(f(B) * (f(AB_i) - f(A))) / Var_pooled        (Saltelli 2010)
  ST_i = mean((f(A) - f(AB_i))^2) / (2 * Var_pooled)        (Jansen 1999)
where AB_i is A with column i taken from B, and Var_pooled is the sample
variance of [f(A), f(B)].
"""
from __future__ import annotations

import csv
import math
import os
import random
from dataclasses import dataclass

SEED = 20261114
N_MC = 100000
GIAY_NAM = 365.25 * 86400  # seconds in a tropical year (matches R5/R6/tornado)

# ---------- distributions (exact moments) ----------

@dataclass(frozen=True)
class Uniform:
    lo: float
    hi: float
    name: str = "uniform"

    def mean(self) -> float:
        return (self.lo + self.hi) / 2.0

    def var(self) -> float:
        return (self.hi - self.lo) ** 2 / 12.0

    def e2(self) -> float:
        # E[X^2] for U(lo,hi)
        a, b = self.lo, self.hi
        return (a * a + a * b + b * b) / 3.0

    def sample(self, rnd: random.Random) -> float:
        return rnd.uniform(self.lo, self.hi)


@dataclass(frozen=True)
class Triangular:
    lo: float
    mode: float
    hi: float
    name: str = "triangular"

    def mean(self) -> float:
        return (self.lo + self.mode + self.hi) / 3.0

    def var(self) -> float:
        a, c, b = self.lo, self.mode, self.hi
        return (a * a + b * b + c * c - a * b - a * c - b * c) / 18.0

    def e2(self) -> float:
        return self.var() + self.mean() ** 2

    def sample(self, rnd: random.Random) -> float:
        return rnd.triangular(self.lo, self.hi, self.mode)


@dataclass(frozen=True)
class ScaledUniform:
    """X = scale * U(lo, hi) (used for A = A_dai * A_rong with constant A_dai)."""
    scale: float
    lo: float
    hi: float
    name: str = "scaled_uniform"

    def mean(self) -> float:
        return self.scale * (self.lo + self.hi) / 2.0

    def var(self) -> float:
        return (self.scale ** 2) * ((self.hi - self.lo) ** 2 / 12.0)

    def e2(self) -> float:
        a, b = self.lo, self.hi
        return (self.scale ** 2) * (a * a + a * b + b * b) / 3.0

    def sample(self, rnd: random.Random) -> float:
        return self.scale * rnd.uniform(self.lo, self.hi)


# ---------- analytic Sobol for product ----------

def analytic_product_sobol(factors: list[tuple[str, object]]):
    """Return per-factor analytic S1/ST for Y = product X_i, independent factors.

    Each factor is (name, dist) where dist exposes mean(), var(), e2().
    """
    means = [d.mean() for _, d in factors]
    e2s = [d.e2() for _, d in factors]
    variances = [d.var() for _, d in factors]

    prod_mean = 1.0
    prod_e2 = 1.0
    for m, e2 in zip(means, e2s):
        prod_mean *= m
        prod_e2 *= e2
    var_y = prod_e2 - prod_mean * prod_mean
    if var_y <= 0:
        raise ValueError(f"Non-positive Var(Y): {var_y}")

    rows = []
    for i, (name, _) in enumerate(factors):
        # V_i = Var(Xi) * product_{j!=i} E[Xj]^2
        prod_mean_excl = prod_mean / means[i]
        v_i = variances[i] * (prod_mean_excl ** 2)
        # V_Ti = Var(Xi) * product_{j!=i} E[Xj^2]
        prod_e2_excl = prod_e2 / e2s[i]
        v_ti = variances[i] * prod_e2_excl
        rows.append({
            "parameter": name,
            "analytic_S1": v_i / var_y,
            "analytic_ST": v_ti / var_y,
            "analytic_Vi": v_i,
            "analytic_VTi": v_ti,
            "E_X": means[i],
            "Var_X": variances[i],
            "E_X2": e2s[i],
        })
    return rows, var_y, prod_mean, prod_e2


# ---------- MC Sobol (Saltelli/Jansen pick-freeze) ----------

def _sample_matrix(factors: list[tuple[str, object]], n: int, rnd: random.Random) -> list[list[float]]:
    return [[d.sample(rnd) for _, d in factors] for _ in range(n)]


def _eval_product_rows(matrix: list[list[float]], const_multiplier: float) -> list[float]:
    out = []
    for row in matrix:
        p = const_multiplier
        for x in row:
            p *= x
        out.append(p)
    return out


def _mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def _variance(xs: list[float]) -> float:
    m = _mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def mc_sobol_product(
    factors: list[tuple[str, object]],
    n: int,
    seed: int,
    const_multiplier: float = 1.0,
) -> tuple[list[dict], dict]:
    """Independent-sample MC Sobol for a product model.

    Uses two independent base matrices A,B of size n x k (k factors).
    Estimators:
      S1_i = mean(f(B) * (f(AB_i) - f(A))) / Var_pooled        (Saltelli 2010)
      ST_i = mean((f(A) - f(AB_i))^2) / (2 * Var_pooled)        (Jansen 1999)

    Returns (rows, meta).
    """
    rnd = random.Random(seed)
    mat_a = _sample_matrix(factors, n, rnd)
    mat_b = _sample_matrix(factors, n, rnd)

    f_a = _eval_product_rows(mat_a, const_multiplier)
    f_b = _eval_product_rows(mat_b, const_multiplier)

    mean_a = _mean(f_a)
    mean_b = _mean(f_b)
    # Pooled variance (unbiased sample variance over combined sample)
    pooled = f_a + f_b
    var_pooled = _variance(pooled)
    if var_pooled <= 0:
        raise ValueError(f"Non-positive pooled variance: {var_pooled}")

    rows = []
    for i, (name, _) in enumerate(factors):
        # Build AB_i: copy A but column i from B
        f_ab_i = []
        for j in range(n):
            p = const_multiplier
            row_a = mat_a[j]
            row_b = mat_b[j]
            for k_idx in range(len(factors)):
                p *= row_b[k_idx] if k_idx == i else row_a[k_idx]
            f_ab_i.append(p)

        # Saltelli 2010 S1 estimator
        s1_num = sum(f_b[j] * (f_ab_i[j] - f_a[j]) for j in range(n)) / n
        # Jansen 1999 ST estimator
        st_num = sum((f_a[j] - f_ab_i[j]) ** 2 for j in range(n)) / (2 * n)

        rows.append({
            "parameter": name,
            "mc_S1": s1_num / var_pooled,
            "mc_ST": st_num / var_pooled,
            "mc_Vi_est": s1_num,
            "mc_VTi_est": st_num,
        })

    meta = {
        "n_base": n,
        "seed": seed,
        "estimator_S1": "Saltelli2010_mean_B*(fABi-fA)/Var_pooled",
        "estimator_ST": "Jansen1999_mean_(fA-fABi)^2/(2*Var_pooled)",
        "var_pooled": var_pooled,
        "mean_fA": mean_a,
        "mean_fB": mean_b,
    }
    return rows, meta


# ---------- scenario definitions ----------

def read_input_csv(csv_path: str) -> dict:
    with open(csv_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {r["nhan"]: (float(r["min"]), float(r["max"])) for r in rows}


def _u(name: str, p: dict) -> Uniform:
    lo, hi = p[name]
    return Uniform(lo, hi)


def _deltat(t_r: float, t0: float, label: str) -> Uniform:
    # DeltaT = T_R - T0 is uniform when T_R is uniform and T0 constant.
    # (T_R range is treated as the reservoir temperature range from the input CSV.)
    return Uniform(t_r[0] - t0, t_r[1] - t0)


def build_scenarios(base_dir: str) -> list[dict]:
    """Build scenario definitions matching tornado.py parameterization."""
    results_dir = os.path.abspath(os.path.join(base_dir, "..", "results"))
    r5 = read_input_csv(os.path.join(results_dir, "R5-nhiet-tich-tru-bang", "input", "thong-so.csv"))
    r6 = read_input_csv(os.path.join(results_dir, "R6-nhiet-tich-tru-quynh-phu-hung-ha", "input", "thong-so.csv"))

    scenarios = []

    # R5 set 1 (geophysical): A = A_dai * A_rong, h_net = h_day - h_dinh, deltaT = T_R - T0.
    # A_dai is constant (1.5) in the input, so modeled as ScaledUniform(1.5, A_rong_lo, A_rong_hi).
    # h_net is modeled as a single triangular variable per the task instruction
    # (1 h is one triangular variable, documented). The triangular range matches
    # the min/max of (h_day-h_dinh) from the input bounds; mode is the midpoint
    # of the independent-uniform difference mean (4 km).
    a_dai = r5["A_dai"][0]
    a_rong = r5["A_rong"]
    h_day = r5["h_day"]
    h_dinh = r5["h_dinh"]
    h_net_lo = h_day[0] - h_dinh[1]  # 6-3 = 3
    h_net_hi = h_day[1] - h_dinh[0]  # 7-2 = 5
    h_net_mode = ((h_day[0] + h_day[1]) / 2.0) - ((h_dinh[0] + h_dinh[1]) / 2.0)  # 4.0

    for t0_label, t0 in [("T0=25C_primary", 25.0), ("T0=15C_USGS", 15.0)]:
        scenarios.append({
            "scenario": f"R5_set1_geophysical__{t0_label}",
            "set": "R5_set1_geophysical",
            "t0_C": t0,
            "t0_label": t0_label,
            "constant_multiplier": 1.0,  # all factors represented as distributions
            "factors": [
                ("A_km2=A_dai*A_rong", ScaledUniform(a_dai, a_rong[0], a_rong[1])),
                ("h_net_km_triangular", Triangular(h_net_lo, h_net_mode, h_net_hi)),
                ("deltaT_C=T_R-T0", Uniform(r5["T_R"][0] - t0, r5["T_R"][1] - t0)),
                ("Rg", _u("Rg", r5)),
            ],
            "notes": (
                "A_dai fixed at 1.5 km (constant in input). h_net modeled as one "
                "triangular variable on [3,5] km with mode 4 km (task instruction). "
                "rho_c and t are constants and cancel in Sobol indices."
            ),
        })

    # R5 set 2 (Hung): A, h, deltaT, phi_term=(1-phi), Rg. rho_c_rock and t constant.
    for t0_label, t0 in [("T0=25C_primary", 25.0), ("T0=15C_USGS", 15.0)]:
        phi = r5["b2_phi"]
        # phi_term = 1-phi, uniform on [1-phi_hi, 1-phi_lo]
        phi_term = Uniform(1.0 - phi[1], 1.0 - phi[0])
        scenarios.append({
            "scenario": f"R5_set2_Hung__{t0_label}",
            "set": "R5_set2_Hung",
            "t0_C": t0,
            "t0_label": t0_label,
            "constant_multiplier": 1.0,
            "factors": [
                ("b2_A_km2", _u("b2_A", r5)),
                ("b2_h_m", _u("b2_h", r5)),
                ("deltaT_C=b2_T_R-T0", Uniform(r5["b2_T_R"][0] - t0, r5["b2_T_R"][1] - t0)),
                ("phi_term_1_minus_phi", phi_term),
                ("b2_Rg", _u("b2_Rg", r5)),
            ],
            "notes": (
                "phi represented as factor (1-phi) so product form holds. "
                "rho_rock*C_rock and t are constants and cancel in Sobol indices."
            ),
        })

    # R6 (Quynh Phu - Hung Ha): h, deltaT, Rg. A and rho_c constant.
    for t0_label, t0 in [("T0=23.4C_primary", 23.4), ("T0=15C_USGS", 15.0), ("T0=27C_ThaiBinh", 27.0)]:
        scenarios.append({
            "scenario": f"R6_QP_HH__{t0_label}",
            "set": "R6_QP_HH",
            "t0_C": t0,
            "t0_label": t0_label,
            "constant_multiplier": 1.0,
            "factors": [
                ("h_m", _u("h", r6)),
                ("deltaT_C=T_R-T0", Uniform(r6["T_R"][0] - t0, r6["T_R"][1] - t0)),
                ("Rg", _u("Rg", r6)),
            ],
            "notes": "A and rho_c are constants and cancel in Sobol indices.",
        })

    return scenarios


def run_all(base_dir: str) -> tuple[list[dict], list[dict]]:
    scenarios = build_scenarios(base_dir)
    detail_rows = []
    summary_rows = []

    for sc in scenarios:
        factors = sc["factors"]
        analytic_rows, var_y, prod_mean, prod_e2 = analytic_product_sobol(factors)
        mc_rows, meta = mc_sobol_product(
            factors, n=N_MC, seed=SEED, const_multiplier=sc["constant_multiplier"]
        )
        # index by parameter
        mc_by = {r["parameter"]: r for r in mc_rows}

        s1_sum = 0.0
        st_sum = 0.0
        max_abs_s1 = 0.0
        max_abs_st = 0.0
        for a in analytic_rows:
            m = mc_by[a["parameter"]]
            abs_d_s1 = abs(a["analytic_S1"] - m["mc_S1"])
            abs_d_st = abs(a["analytic_ST"] - m["mc_ST"])
            s1_sum += a["analytic_S1"]
            st_sum += a["analytic_ST"]
            max_abs_s1 = max(max_abs_s1, abs_d_s1)
            max_abs_st = max(max_abs_st, abs_d_st)
            detail_rows.append({
                "scenario": sc["scenario"],
                "set": sc["set"],
                "t0_C": sc["t0_C"],
                "parameter": a["parameter"],
                "analytic_S1": a["analytic_S1"],
                "analytic_ST": a["analytic_ST"],
                "mc_S1": m["mc_S1"],
                "mc_ST": m["mc_ST"],
                "abs_diff_S1": abs_d_s1,
                "abs_diff_ST": abs_d_st,
                "S1_minus_ST_analytic": a["analytic_S1"] - a["analytic_ST"],
                "S1_minus_ST_mc": m["mc_S1"] - m["mc_ST"],
                "E_X": a["E_X"],
                "Var_X": a["Var_X"],
                "E_X2": a["E_X2"],
                "mc_n_base": meta["n_base"],
                "mc_seed": meta["seed"],
                "mc_estimator_S1": meta["estimator_S1"],
                "mc_estimator_ST": meta["estimator_ST"],
                "notes": sc["notes"],
            })

        summary_rows.append({
            "scenario": sc["scenario"],
            "set": sc["set"],
            "t0_C": sc["t0_C"],
            "n_factors": len(factors),
            "sum_analytic_S1": s1_sum,
            "sum_analytic_ST": st_sum,
            "max_abs_diff_S1": max_abs_s1,
            "max_abs_diff_ST": max_abs_st,
            "analytic_varY_factor_only": var_y,
            "analytic_prod_mean": prod_mean,
            "analytic_prod_E2": prod_e2,
            "mc_var_pooled": meta["var_pooled"],
            "mc_mean_fA": meta["mean_fA"],
            "mc_mean_fB": meta["mean_fB"],
            "mc_n_base": meta["n_base"],
            "mc_seed": meta["seed"],
        })

    return detail_rows, summary_rows


def write_csv(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            out = {}
            for k in fieldnames:
                v = r[k]
                if isinstance(v, float):
                    # keep enough precision for audit; avoid scientific-noise noise
                    out[k] = repr(v)
                else:
                    out[k] = v
            w.writerow(out)


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, "out")
    detail_rows, summary_rows = run_all(base_dir)

    detail_fields = [
        "scenario", "set", "t0_C", "parameter",
        "analytic_S1", "analytic_ST", "mc_S1", "mc_ST",
        "abs_diff_S1", "abs_diff_ST",
        "S1_minus_ST_analytic", "S1_minus_ST_mc",
        "E_X", "Var_X", "E_X2",
        "mc_n_base", "mc_seed", "mc_estimator_S1", "mc_estimator_ST",
        "notes",
    ]
    summary_fields = [
        "scenario", "set", "t0_C", "n_factors",
        "sum_analytic_S1", "sum_analytic_ST",
        "max_abs_diff_S1", "max_abs_diff_ST",
        "analytic_varY_factor_only", "analytic_prod_mean", "analytic_prod_E2",
        "mc_var_pooled", "mc_mean_fA", "mc_mean_fB",
        "mc_n_base", "mc_seed",
    ]

    write_csv(os.path.join(out_dir, "sobol_indices.csv"), detail_rows, detail_fields)
    write_csv(os.path.join(out_dir, "sobol_summary.csv"), summary_rows, summary_fields)

    # Console report (concise, numeric)
    print(f"Seed={SEED} N_base={N_MC}")
    print("scenario | max|dS1| max|dST| sumS1 sumST")
    for s in summary_rows:
        print(
            f"{s['scenario']} | {s['max_abs_diff_S1']:.6g} {s['max_abs_diff_ST']:.6g} | "
            f"{s['sum_analytic_S1']:.9f} {s['sum_analytic_ST']:.9f}"
        )
    print(f"Wrote: {os.path.join(out_dir, 'sobol_indices.csv')}")
    print(f"Wrote: {os.path.join(out_dir, 'sobol_summary.csv')}")


if __name__ == "__main__":
    main()
