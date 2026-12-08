"""Self-checks for sobol.py.

Run: python ma-tinh-so/sobol/test_sobol.py
"""
from __future__ import annotations

import math
import os
import sys

# Make local import work regardless of cwd.
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from sobol import (
    N_MC,
    SEED,
    ScaledUniform,
    Triangular,
    Uniform,
    analytic_product_sobol,
    build_scenarios,
    mc_sobol_product,
    run_all,
)


def assert_close(name: str, got: float, expected: float, tol: float) -> None:
    if abs(got - expected) > tol:
        raise AssertionError(f"{name}: got {got!r}, expected {expected!r}, tol={tol}")


def test_uniform_moments() -> None:
    u = Uniform(2.0, 8.0)
    assert_close("uniform mean", u.mean(), 5.0, 1e-12)
    assert_close("uniform var", u.var(), (6.0 ** 2) / 12.0, 1e-12)
    assert_close("uniform e2", u.e2(), (4.0 + 16.0 + 64.0) / 3.0, 1e-12)
    # E[X^2] = Var + E^2
    assert_close("uniform e2 identity", u.e2(), u.var() + u.mean() ** 2, 1e-12)


def test_triangular_moments() -> None:
    t = Triangular(3.0, 4.0, 5.0)
    assert_close("tri mean", t.mean(), 4.0, 1e-12)
    # Var = (a^2+b^2+c^2 -ab-ac-bc)/18
    a, c, b = 3.0, 4.0, 5.0
    expected_var = (a * a + b * b + c * c - a * b - a * c - b * c) / 18.0
    assert_close("tri var", t.var(), expected_var, 1e-12)
    assert_close("tri e2 identity", t.e2(), t.var() + t.mean() ** 2, 1e-12)


def test_scaled_uniform_moments() -> None:
    s = ScaledUniform(1.5, 0.5, 1.3)
    assert_close("scaled mean", s.mean(), 1.5 * 0.9, 1e-12)
    assert_close("scaled var", s.var(), (1.5 ** 2) * ((0.8 ** 2) / 12.0), 1e-12)
    assert_close("scaled e2 identity", s.e2(), s.var() + s.mean() ** 2, 1e-12)


def test_analytic_product_two_factors_hand() -> None:
    # Y = X1 * X2, X1~U(1,3), X2~U(2,4)
    # E[X1]=2, Var=4/12=1/3, E[X1^2]=(1+3+9)/3=13/3
    # E[X2]=3, Var=4/12=1/3, E[X2^2]=(4+8+16)/3=28/3
    # Var(Y)=E[X1^2]*E[X2^2] - (E[X1]*E[X2])^2 = (13/3)*(28/3) - 36 = 364/9 - 36 = 40/9
    # V1 = Var(X1)*E[X2]^2 = (1/3)*9 = 3
    # V2 = Var(X2)*E[X1]^2 = (1/3)*4 = 4/3
    # VT1 = Var(X1)*E[X2^2] = (1/3)*(28/3) = 28/9
    # VT2 = Var(X2)*E[X1^2] = (1/3)*(13/3) = 13/9
    rows, var_y, _, _ = analytic_product_sobol([
        ("x1", Uniform(1.0, 3.0)),
        ("x2", Uniform(2.0, 4.0)),
    ])
    assert_close("var_y", var_y, 40.0 / 9.0, 1e-12)
    by = {r["parameter"]: r for r in rows}
    assert_close("S1_x1", by["x1"]["analytic_S1"], 3.0 / (40.0 / 9.0), 1e-12)
    assert_close("S1_x2", by["x2"]["analytic_S1"], (4.0 / 3.0) / (40.0 / 9.0), 1e-12)
    assert_close("ST_x1", by["x1"]["analytic_ST"], (28.0 / 9.0) / (40.0 / 9.0), 1e-12)
    assert_close("ST_x2", by["x2"]["analytic_ST"], (13.0 / 9.0) / (40.0 / 9.0), 1e-12)
    # For product model, sum S1 <= 1 and sum ST >= 1 (equality only degenerate).
    s1_sum = sum(r["analytic_S1"] for r in rows)
    st_sum = sum(r["analytic_ST"] for r in rows)
    assert s1_sum < 1.0 + 1e-12
    assert st_sum > 1.0 - 1e-12
    # S1 <= ST per factor
    for r in rows:
        assert r["analytic_S1"] <= r["analytic_ST"] + 1e-12


def test_mc_matches_analytic_two_factors() -> None:
    factors = [("x1", Uniform(1.0, 3.0)), ("x2", Uniform(2.0, 4.0))]
    a_rows, _, _, _ = analytic_product_sobol(factors)
    m_rows, meta = mc_sobol_product(factors, n=20000, seed=123)
    by_a = {r["parameter"]: r for r in a_rows}
    by_m = {r["parameter"]: r for r in m_rows}
    # MC tolerance: with N=20000, standard error is roughly ~0.005-0.01; use 0.02.
    for name in by_a:
        assert_close(f"mc S1 {name}", by_m[name]["mc_S1"], by_a[name]["analytic_S1"], 0.02)
        assert_close(f"mc ST {name}", by_m[name]["mc_ST"], by_a[name]["analytic_ST"], 0.02)
    assert meta["n_base"] == 20000
    assert meta["seed"] == 123


def test_scenarios_structure() -> None:
    scenarios = build_scenarios(HERE)
    names = [s["scenario"] for s in scenarios]
    # 2 (R5 set1) + 2 (R5 set2) + 3 (R6) = 7 scenarios
    assert len(scenarios) == 7
    assert any("R5_set1_geophysical__T0=25C_primary" == n for n in names)
    assert any("R5_set2_Hung__T0=25C_primary" == n for n in names)
    assert any("R6_QP_HH__T0=23.4C_primary" == n for n in names)
    # No Pe parameter anywhere
    for sc in scenarios:
        for pname, _ in sc["factors"]:
            assert "Pe" not in pname and "P_e" not in pname
    # R5 set1 uses one triangular h factor as mandated
    s1 = [s for s in scenarios if s["scenario"] == "R5_set1_geophysical__T0=25C_primary"][0]
    kinds = [(n, type(d).__name__) for n, d in s1["factors"]]
    assert ("h_net_km_triangular", "Triangular") in kinds
    # Only one h factor
    h_factors = [n for n, _ in s1["factors"] if "h" in n.lower()]
    assert h_factors == ["h_net_km_triangular"]


def test_full_run_matches_within_tolerance() -> None:
    detail_rows, summary_rows = run_all(HERE)
    assert len(summary_rows) == 7
    assert len(detail_rows) == 2 * 4 + 2 * 5 + 3 * 3  # 8 + 10 + 9 = 27
    # Tolerance: Saltelli/Jansen estimator with N=100000 gives ~0.002-0.005 typical error.
    # Use 0.02 as a hard pass/fail bound (generous but meaningful); report actual max.
    tol = 0.02
    worst_s1 = max(r["abs_diff_S1"] for r in detail_rows)
    worst_st = max(r["abs_diff_ST"] for r in detail_rows)
    print(f"full-run max |dS1|={worst_s1:.6g}, max |dST|={worst_st:.6g} (tol={tol})")
    for r in detail_rows:
        assert r["abs_diff_S1"] <= tol, (r["scenario"], r["parameter"], r["abs_diff_S1"])
        assert r["abs_diff_ST"] <= tol, (r["scenario"], r["parameter"], r["abs_diff_ST"])
        # Physical sanity
        assert -0.05 <= r["analytic_S1"] <= 1.05
        assert -0.05 <= r["analytic_ST"] <= 1.05
        assert r["analytic_S1"] <= r["analytic_ST"] + 0.05
    # Sum of S1 <= 1 for independent product model (sum S1 = 1 - sum interactions <= 1).
    # Lower bound is scenario-dependent; for these bounded positive factors ~0.94-0.99 is expected.
    for s in summary_rows:
        assert 0.90 <= s["sum_analytic_S1"] <= 1.0 + 1e-9, s["sum_analytic_S1"]
        assert s["sum_analytic_ST"] >= 1.0 - 1e-9, s["sum_analytic_ST"]
        # Interaction share (1 - sum S1) should be small but nonzero for nontrivial products.
        assert 0.0 <= 1.0 - s["sum_analytic_S1"] <= 0.10


def main() -> None:
    tests = [
        test_uniform_moments,
        test_triangular_moments,
        test_scaled_uniform_moments,
        test_analytic_product_two_factors_hand,
        test_mc_matches_analytic_two_factors,
        test_scenarios_structure,
        test_full_run_matches_within_tolerance,
    ]
    for t in tests:
        t()
        print(f"PASS: {t.__name__}")
    print(f"All {len(tests)} tests passed.")


if __name__ == "__main__":
    main()
