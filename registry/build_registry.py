#!/usr/bin/env python3
"""Build registry.csv (long format) from canonical result CSVs.

Implements the code/data slice of IMPLEMENTATION-PLAN.md §2.5 (registry v1).
Standard library only. Deterministic output.

Sources (minimum): R5, R6, R7 mc-kich-ban. Optional: R4.
Each registry row points at one source cell: source_file, source_row (1-based
CSV record; header = 1), source_column (header text), source_cell (A1-style).
reviewer / review_date are intentionally empty for later human completion.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import math
import sys
from pathlib import Path


class RegistryError(Exception):
    pass


def col_letter(idx: int) -> str:
    """0-based column index -> A, B, ..., AA, AB, ..."""
    n = idx + 1
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def read_table(path: Path):
    """Read CSV, return (header_list, norm_map, records).

    records: list of (rec_no, row_list) where rec_no is 1-based CSV record number
    (header is 1, first data row is 2). Empty rows are skipped.
    """
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    if not rows:
        raise RegistryError(f"{path}: empty file")
    header = rows[0]
    if not header or all(h.strip() == "" for h in header):
        raise RegistryError(f"{path}: empty header")
    norm = {}
    for i, h in enumerate(header):
        key = h.strip()
        if key in norm:
            raise RegistryError(f"{path}: duplicate column {key!r}")
        norm[key] = i
    records = []
    for rec_no, row in enumerate(rows[1:], start=2):
        if not row or all(c == "" for c in row):
            continue
        records.append((rec_no, row))
    return header, norm, records


def parse_number(raw, path, rec_no, col_name):
    s = (raw or "").strip()
    if s == "":
        raise RegistryError(f"{path}: record {rec_no}, column {col_name!r}: empty numeric value")
    try:
        v = float(s)
    except ValueError as e:
        raise RegistryError(f"{path}: record {rec_no}, column {col_name!r}: not a number: {raw!r}") from None
    if not math.isfinite(v):
        raise RegistryError(f"{path}: record {rec_no}, column {col_name!r}: non-finite value: {raw!r}")
    return v, raw


def infer_unit(quantity: str) -> str:
    for token, unit in (
        ("(J)", "J"),
        ("(MWth)", "MWth"),
        ("(MWe)", "MWe"),
        ("(km)", "km"),
        ("(%)", "%"),
        ("(°C)", "°C"),
        ("(°C/100 m)", "°C/100 m"),
        ("(W/(m·K))", "W/(m·K)"),
        ("(mW/m2)", "mW/m2"),
        ("(mW/m²)", "mW/m2"),
    ):
        if token in quantity:
            return unit
    return ""


def parse_r4(path: Path, rel: str):
    header, norm, records = read_table(path)
    required = ["ten", "gia_tri", "don_vi"]
    for c in required:
        if c not in norm:
            raise RegistryError(f"{rel}: missing required column {c!r}")
    out = []
    for rec_no, row in records:
        ten = row[norm["ten"]].strip()
        gia_tri_raw = row[norm["gia_tri"]]
        don_vi = row[norm["don_vi"]].strip()
        value, raw = parse_number(gia_tri_raw, rel, rec_no, "gia_tri")
        out.append({
            "result_set": "R4",
            "scenario": "R4",
            "quantity": ten,
            "statistic": "value",
            "value": value,
            "unit": don_vi,
            "source_file": rel,
            "source_row": rec_no,
            "source_column": "gia_tri",
            "source_cell": f"{col_letter(norm['gia_tri'])}{rec_no}",
            "raw_value": raw,
            "reviewer": "",
            "review_date": "",
        })
    return out


def parse_r5(path: Path, rel: str):
    header, norm, records = read_table(path)
    required = ["bo", "T0", "dai_luong", "P10", "P50", "P90"]
    for c in required:
        if c not in norm:
            raise RegistryError(f"{rel}: missing required column {c!r}")
    valid_bo = {"1", "2"}
    valid_T0 = {"A", "B"}
    out = []
    for rec_no, row in records:
        bo = row[norm["bo"]].strip()
        T0 = row[norm["T0"]].strip()
        if bo not in valid_bo:
            raise RegistryError(f"{rel}: record {rec_no}: unexpected bo={bo!r}, expected {valid_bo}")
        if T0 not in valid_T0:
            raise RegistryError(f"{rel}: record {rec_no}: unexpected T0={T0!r}, expected {valid_T0}")
        dai_luong = row[norm["dai_luong"]].strip()
        scenario = f"bo={bo};T0={T0}"
        for stat in ("P10", "P50", "P90"):
            idx = norm[stat]
            value, raw = parse_number(row[idx], rel, rec_no, stat)
            out.append({
                "result_set": "R5",
                "scenario": scenario,
                "quantity": dai_luong,
                "statistic": stat,
                "value": value,
                "unit": infer_unit(dai_luong),
                "source_file": rel,
                "source_row": rec_no,
                "source_column": stat,
                "source_cell": f"{col_letter(idx)}{rec_no}",
                "raw_value": raw,
                "reviewer": "",
                "review_date": "",
            })
    return out


def parse_r6(path: Path, rel: str):
    header, norm, records = read_table(path)
    required = ["kich_ban", "dai_luong", "P10", "P50", "P90"]
    for c in required:
        if c not in norm:
            raise RegistryError(f"{rel}: missing required column {c!r}")
    valid_kb = {"A", "B", "C"}
    out = []
    for rec_no, row in records:
        kich_ban = row[norm["kich_ban"]].strip()
        if kich_ban not in valid_kb:
            raise RegistryError(f"{rel}: record {rec_no}: unexpected kich_ban={kich_ban!r}, expected {valid_kb}")
        dai_luong = row[norm["dai_luong"]].strip()
        scenario = f"kich_ban={kich_ban}"
        for stat in ("P10", "P50", "P90"):
            idx = norm[stat]
            value, raw = parse_number(row[idx], rel, rec_no, stat)
            out.append({
                "result_set": "R6",
                "scenario": scenario,
                "quantity": dai_luong,
                "statistic": stat,
                "value": value,
                "unit": infer_unit(dai_luong),
                "source_file": rel,
                "source_row": rec_no,
                "source_column": stat,
                "source_cell": f"{col_letter(idx)}{rec_no}",
                "raw_value": raw,
                "reviewer": "",
                "review_date": "",
            })
    return out


def parse_r7(path: Path, rel: str):
    header, norm, records = read_table(path)

    # Identify method column
    method_col = None
    for cand in ("cb", "cach_tinh_cb", "co_ba", "phuong_phap", "method"):
        if cand in norm:
            method_col = cand
            break
    if method_col is None:
        raise RegistryError(f"{rel}: missing method column (expected cb/cach_tinh_cb/co_ba/phuong_phap/method)")

    # Identify scenario column
    scen_col = None
    for cand in ("kich_ban", "scenario", "kịch_bản", "kb"):
        if cand in norm:
            scen_col = cand
            break
    if scen_col is None:
        raise RegistryError(f"{rel}: missing scenario column (expected kich_ban/scenario/kịch_bản/kb)")

    # Optional count columns
    mau_giu_idx = norm.get("mau_giu")
    mau_co_idx = norm.get("mau_co_nhiet_ke")

    # Quantile columns: detect med_* and max_* (case-insensitive, allows plain P10 etc.)
    quant_specs = {}  # (kind, P) -> idx
    for h, idx in norm.items():
        hl = h.strip().lower()
        for p in ("p10", "p50", "p90"):
            if hl.endswith(p):
                kind = "max" if "max" in hl else "med"
                key = (kind, p.upper())
                if key in quant_specs and quant_specs[key][0] != idx:
                    raise RegistryError(f"{rel}: ambiguous quantile column for {key}: {h!r} vs existing")
                quant_specs[key] = (idx, h)
                break

    kinds_present = set()
    for kind in ("med", "max"):
        if all((kind, p) in quant_specs for p in ("P10", "P50", "P90")):
            kinds_present.add(kind)
    if not kinds_present:
        raise RegistryError(f"{rel}: no complete quantile set found (need med_* or max_* for P10,P50,P90)")

    out = []
    for rec_no, row in records:
        cb = row[norm[method_col]].strip()
        kich = row[norm[scen_col]].strip()
        if not cb or not kich:
            raise RegistryError(f"{rel}: record {rec_no}: empty method/scenario")
        scenario = f"cb={cb};kich_ban={kich}"
        if mau_giu_idx is not None:
            scenario += f";mau_giu={row[mau_giu_idx].strip()}"
        if mau_co_idx is not None:
            scenario += f";mau_co_nhiet_ke={row[mau_co_idx].strip()}"

        for kind in sorted(kinds_present):
            quantity = "Trung vị" if kind == "med" else "Cực đại"
            for stat in ("P10", "P50", "P90"):
                idx, source_column = quant_specs[(kind, stat)]
                value, raw = parse_number(row[idx], rel, rec_no, source_column)
                out.append({
                    "result_set": "R7",
                    "scenario": scenario,
                    "quantity": quantity,
                    "statistic": stat,
                    "value": value,
                    "unit": "°C",
                    "source_file": rel,
                    "source_row": rec_no,
                    "source_column": source_column,
                    "source_cell": f"{col_letter(idx)}{rec_no}",
                    "raw_value": raw,
                    "reviewer": "",
                    "review_date": "",
                })
    return out


R3_TEMPERATURE_COLUMNS = {
    "chalcedony_conductive": "°C",
    "quartz_conductive": "°C",
    "quartz_adiabatic": "°C",
    "Na_K_Ca_hieu_chinh_Mg": "°C",
    "NaK_Fournier1979": "°C",
    "NaK_Truesdell1976": "°C",
    "NaK_Giggenbach1988": "°C",
    "NaK_Tonani1980": "°C",
    "NaK_NievaNieva1987": "°C",
    "NaK_Arnorsson1983": "°C",
    "KMg_Giggenbach1986": "°C",
}

R3_TERNARY_COLUMNS = {
    "pct_Na_CS": "%",
    "pct_K_CT": "%",
    "pct_sqrtMg_CU": "%",
}

R3_CHARGE_BALANCE_COLUMNS = {
    "tong_cation_BM_meq": "meq",
    "tong_anion_BN_meq": "meq",
    "CB_bang_tinh_pct": "%",
}


def parse_r3_columns(path: Path, rel: str, columns: dict[str, str]):
    """Register selected R3 outputs without inventing values for missing silica."""
    header, norm, records = read_table(path)
    for column in ("mau", *columns):
        if column not in norm:
            raise RegistryError(f"{rel}: missing required column {column!r}")

    out = []
    for rec_no, row in records:
        sample = row[norm["mau"]].strip()
        if not sample:
            raise RegistryError(f"{rel}: record {rec_no}: empty sample identifier")
        for column, unit in columns.items():
            idx = norm[column]
            raw = row[idx] if idx < len(row) else ""
            if raw.strip() in {"", "không có silica"}:
                continue
            value, raw_value = parse_number(raw, rel, rec_no, column)
            out.append({
                "result_set": "R3",
                "scenario": f"mau={sample}",
                "quantity": column,
                "statistic": "value",
                "value": value,
                "unit": unit,
                "source_file": rel,
                "source_row": rec_no,
                "source_column": column,
                "source_cell": f"{col_letter(idx)}{rec_no}",
                "raw_value": raw_value,
                "reviewer": "",
                "review_date": "",
            })
    return out


def parse_r3_temperatures(path: Path, rel: str):
    return parse_r3_columns(path, rel, R3_TEMPERATURE_COLUMNS)


def parse_r3_na_k_mg(path: Path, rel: str):
    return parse_r3_columns(path, rel, R3_TERNARY_COLUMNS)


def parse_r3_charge_balance(path: Path, rel: str):
    return parse_r3_columns(path, rel, R3_CHARGE_BALANCE_COLUMNS)


SOBOL_INDEX_COLUMNS = {
    "analytic_S1": "analytic_S1",
    "analytic_ST": "analytic_ST",
    "mc_S1": "mc_S1",
    "mc_ST": "mc_ST",
    "abs_diff_S1": "abs_diff_S1",
    "abs_diff_ST": "abs_diff_ST",
}

SOBOL_SUMMARY_COLUMNS = {
    "sum_analytic_S1": "value",
    "sum_analytic_ST": "value",
    "max_abs_diff_S1": "value",
    "max_abs_diff_ST": "value",
}


def parse_sobol_columns(path: Path, rel: str, columns: dict[str, str], indexed: bool):
    header, norm, records = read_table(path)
    required = ["scenario", *columns]
    if indexed:
        required.append("parameter")
    for column in required:
        if column not in norm:
            raise RegistryError(f"{rel}: missing required column {column!r}")

    out = []
    for rec_no, row in records:
        scenario = row[norm["scenario"]].strip()
        if not scenario:
            raise RegistryError(f"{rel}: record {rec_no}: empty scenario")
        for column, statistic in columns.items():
            idx = norm[column]
            value, raw_value = parse_number(row[idx], rel, rec_no, column)
            out.append({
                "result_set": "Sobol",
                "scenario": scenario,
                "quantity": row[norm["parameter"]].strip() if indexed else column,
                "statistic": statistic,
                "value": value,
                "unit": "1",
                "source_file": rel,
                "source_row": rec_no,
                "source_column": column,
                "source_cell": f"{col_letter(idx)}{rec_no}",
                "raw_value": raw_value,
                "reviewer": "",
                "review_date": "",
            })
    return out


def parse_sobol_indices(path: Path, rel: str):
    return parse_sobol_columns(path, rel, SOBOL_INDEX_COLUMNS, indexed=True)


def parse_sobol_summary(path: Path, rel: str):
    return parse_sobol_columns(path, rel, SOBOL_SUMMARY_COLUMNS, indexed=False)


FIELDS = [
    "result_set", "scenario", "quantity", "statistic", "value", "unit",
    "source_file", "source_row", "source_column", "source_cell", "raw_value",
    "reviewer", "review_date",
]

STAT_ORDER = {"P10": 0, "P50": 1, "P90": 2, "value": 0}


def collect(root: Path, required_sources: list, optional_sources: list):
    all_rows = []
    for name, rel, parser, required in required_sources + optional_sources:
        p = root / rel
        if not p.exists():
            if required:
                raise RegistryError(f"Required source not found: {p}")
            else:
                print(f"Warning: optional source not found, skipping: {rel}", file=sys.stderr)
                continue
        print(f"Parsing {rel}...")
        rows = parser(p, rel)
        all_rows.extend(rows)
        print(f"  -> {len(rows)} registry rows")
    return all_rows


def validate_registry(rows, root: Path):
    # Cache source tables
    cache = {}
    for r in rows:
        rel = r["source_file"]
        if rel not in cache:
            p = root / rel
            header, norm, records = read_table(p)
            # Build rec_no -> row map
            rec_map = {rec_no: row for rec_no, row in records}
            cache[rel] = (header, norm, rec_map)

    errors = 0
    checked = 0
    for r in rows:
        rel = r["source_file"]
        header, norm, rec_map = cache[rel]
        rec_no = r["source_row"]
        if rec_no not in rec_map:
            print(f"Validation error: {rel} record {rec_no} not found in source", file=sys.stderr)
            errors += 1
            continue
        src_row = rec_map[rec_no]
        col = r["source_column"]
        if col not in norm:
            print(f"Validation error: {rel} record {rec_no} column {col!r} not in header", file=sys.stderr)
            errors += 1
            continue
        cell = src_row[norm[col]] if norm[col] < len(src_row) else ""
        expected_raw = r["raw_value"]
        if cell != expected_raw:
            # Try numeric comparison
            try:
                if math.isfinite(float(cell)) and math.isfinite(float(expected_raw)):
                    if abs(float(cell) - float(expected_raw)) > 1e-12:
                        print(f"Validation error: {rel} record {rec_no} col {col}: cell={cell!r} != raw={expected_raw!r}", file=sys.stderr)
                        errors += 1
                        continue
            except ValueError:
                print(f"Validation error: {rel} record {rec_no} col {col}: cell={cell!r} != raw={expected_raw!r}", file=sys.stderr)
                errors += 1
                continue
        checked += 1
    return checked, errors


def main():
    parser = argparse.ArgumentParser(description="Build registry.csv from canonical result CSVs")
    parser.add_argument("--root", type=Path, help="Workspace root (default: auto-detected)")
    parser.add_argument("--out", type=Path, help="Output CSV path (default: <root>/ma-tinh-so/registry/registry.csv)")
    parser.add_argument("--no-validate", action="store_true", help="Skip source-coordinate validation")
    args = parser.parse_args()

    # Auto-detect root from script location
    if args.root is None:
        script_path = Path(__file__).resolve()
        root = script_path.parents[2]  # .../FLSS-ISEF
    else:
        root = args.root.resolve()

    if not (root / "ma-tinh-so").exists():
        raise RegistryError(f"Workspace root not found: {root}")

    # Source definitions: (name, rel_path, parser, required)
    required_sources = [
        ("R3 temperatures", "ma-tinh-so/results/R3/tinh2/ket-qua/nhiet-do.csv", parse_r3_temperatures, True),
        ("R3 Na-K-Mg", "ma-tinh-so/results/R3/tinh2/ket-qua/na-k-mg.csv", parse_r3_na_k_mg, True),
        ("R3 charge balance", "ma-tinh-so/results/R3/tinh2/ket-qua/can-bang-dien-tich.csv", parse_r3_charge_balance, True),
        ("R5", "ma-tinh-so/results/R5-nhiet-tich-tru-bang/ket-qua-monte-carlo.csv", parse_r5, True),
        ("R6", "ma-tinh-so/results/R6-nhiet-tich-tru-quynh-phu-hung-ha/ket-qua-monte-carlo.csv", parse_r6, True),
        ("R7", "ma-tinh-so/results/R7-viec-chua-lam/mc-kich-ban/mc-kich-ban.csv", parse_r7, True),
        ("Sobol indices", "ma-tinh-so/sobol/out/sobol_indices.csv", parse_sobol_indices, True),
        ("Sobol summary", "ma-tinh-so/sobol/out/sobol_summary.csv", parse_sobol_summary, True),
    ]
    optional_sources = [
        ("R4", "ma-tinh-so/results/R4/ket-qua.csv", parse_r4, False),
    ]

    all_rows = collect(root, required_sources, optional_sources)

    # Deterministic sort: by result_set, scenario, quantity, statistic, then source coords
    all_rows.sort(key=lambda r: (
        r["result_set"],
        r["scenario"],
        r["quantity"],
        STAT_ORDER.get(r["statistic"], 9),
        r["source_file"],
        r["source_row"],
        r["source_column"],
    ))

    out_path = args.out if args.out else root / "ma-tinh-so" / "registry" / "registry.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(FIELDS)
        for r in all_rows:
            # value: use repr for full precision round-trip
            val_repr = repr(r["value"])
            w.writerow([r[f] if f != "value" else val_repr for f in FIELDS])

    print(f"Written {len(all_rows)} rows to {out_path}")

    if not args.no_validate:
        print("Validating source-coordinate resolvability...")
        checked, errors = validate_registry(all_rows, root)
        print(f"  Checked {checked} cells, {errors} mismatches")
        if errors:
            sys.exit(2)

    # SHA-256 for determinism reporting
    data = out_path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    print(f"SHA-256: {sha}")

    # Summary by result_set
    from collections import Counter
    cnt = Counter(r["result_set"] for r in all_rows)
    for rs in sorted(cnt):
        print(f"  {rs}: {cnt[rs]} rows")


if __name__ == "__main__":
    try:
        main()
    except RegistryError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(2)