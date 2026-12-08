"""Regression tests for the R3 registry source mappings."""
from pathlib import Path

import build_registry as registry

ROOT = Path(__file__).resolve().parents[2]


def rows_for_sample(rows, sample, quantity):
    scenario = sample if "__T0=" in sample else f"mau={sample}"
    return [
        row
        for row in rows
        if row["scenario"] == scenario and row["quantity"] == quantity
    ]


def test_temperature_rows_skip_missing_silica_and_keep_cell_coordinates():
    rows = registry.parse_r3_temperatures(
        ROOT / "ma-tinh-so/results/R3/tinh2/ket-qua/nhiet-do.csv",
        "ma-tinh-so/results/R3/tinh2/ket-qua/nhiet-do.csv",
    )

    assert len(rows) == 243
    quartz = rows_for_sample(rows, "M13", "quartz_conductive")[0]
    assert quartz["value"] == 155.4235
    assert quartz["source_cell"] == "J13"
    assert quartz["unit"] == "°C"
    assert not rows_for_sample(rows, "M01", "quartz_conductive")


def test_ternary_rows_cover_all_24_samples_and_three_coordinates():
    rows = registry.parse_r3_na_k_mg(
        ROOT / "ma-tinh-so/results/R3/tinh2/ket-qua/na-k-mg.csv",
        "ma-tinh-so/results/R3/tinh2/ket-qua/na-k-mg.csv",
    )

    assert len(rows) == 72
    sodium = rows_for_sample(rows, "M13", "pct_Na_CS")[0]
    assert sodium["value"] == 26.2099
    assert sodium["source_cell"] == "C13"
    assert sodium["unit"] == "%"


def test_charge_balance_rows_include_totals_and_charge_error():
    rows = registry.parse_r3_charge_balance(
        ROOT / "ma-tinh-so/results/R3/tinh2/ket-qua/can-bang-dien-tich.csv",
        "ma-tinh-so/results/R3/tinh2/ket-qua/can-bang-dien-tich.csv",
    )

    assert len(rows) == 72
    charge_error = rows_for_sample(rows, "M13", "CB_bang_tinh_pct")[0]
    assert charge_error["value"] == -7.7664
    assert charge_error["source_cell"] == "T13"
    assert charge_error["unit"] == "%"
    assert rows_for_sample(rows, "M13", "tong_cation_BM_meq")[0]["source_cell"] == "M13"
    assert rows_for_sample(rows, "M13", "tong_anion_BN_meq")[0]["source_cell"] == "S13"


def test_sobol_indices_include_analytic_mc_and_absolute_differences():
    rows = registry.parse_sobol_indices(
        ROOT / "ma-tinh-so/sobol/out/sobol_indices.csv",
        "ma-tinh-so/sobol/out/sobol_indices.csv",
    )

    assert len(rows) == 162
    scenario = "R5_set1_geophysical__T0=25C_primary"
    rg_s1 = rows_for_sample(rows, scenario, "Rg")[0]
    assert rg_s1["statistic"] == "analytic_S1"
    assert rg_s1["value"] == 0.569971549965387
    assert rg_s1["source_cell"] == "E5"
    assert len(rows_for_sample(rows, scenario, "Rg")) == 6


def test_sobol_summary_registers_interaction_sums_and_mc_differences():
    rows = registry.parse_sobol_summary(
        ROOT / "ma-tinh-so/sobol/out/sobol_summary.csv",
        "ma-tinh-so/sobol/out/sobol_summary.csv",
    )

    assert len(rows) == 28
    scenario = "R5_set1_geophysical__T0=25C_primary"
    max_s1 = rows_for_sample(rows, scenario, "max_abs_diff_S1")[0]
    assert max_s1["value"] == 0.009280305889488027
    assert max_s1["source_cell"] == "G2"
