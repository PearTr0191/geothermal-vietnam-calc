"""Tornado one-at-a-time sensitivity analysis for FLSS-ISEF R5/R6 input sets.

Implements IMPLEMENTATION-PLAN.md §2.1:
- One tornado per input set: R5 bộ 1 (địa vật lý), R5 bộ 2 (Hung), R6 (Quỳnh Phụ–Hưng Hà).
- Parameters are ranked by the swing in thermal-power P50 (MWth) when the
  parameter is fixed at its low/high sampling bound while the other
  parameters keep their baseline (Monte Carlo) draws (common random numbers,
  same seed 20261114).
- T0 is never a tornado bar; its existing scenarios are reported separately.
Outputs: 3 PNG tornado charts + machine-readable CSV tables
(tornado-params.csv, tornado-t0.csv, tornado-summary.csv).
"""
import csv
import os
import random
import textwrap

import matplotlib
matplotlib.use('Agg')  # headless-safe backend; PNG output only
import matplotlib.pyplot as plt
import numpy as np

# ---------- Fixed constants (match R5/R6 tinh.py) ----------
SEED, N = 20261114, 100000
GIAY_NAM = 365.25 * 86400  # seconds in a tropical year

# ---------- Input CSV reading ----------
def read_input_csv(csv_path):
    with open(csv_path, encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    return {r['nhan']: (float(r['min']), float(r['max'])) for r in rows}

# ---------- Thermal-power (MWth) computations ----------
def compute_mwth_set1(sample, t0, P):
    """R5 bộ 1: q1(A_dai*A_rong, h_day-h_dinh, T_R, T0); MWth = Rg*q/(t*GIAY_NAM)/1e6."""
    A_dai = sample['A_dai']
    A_rong = sample['A_rong']
    h_day = sample['h_day']
    h_dinh = sample['h_dinh']
    TR = sample['T_R']
    Rg = sample['Rg']

    A_km2 = A_dai * A_rong        # km^2
    h_km = h_day - h_dinh       # km (6-3=3 .. 7-2=5)
    rho_c = P['rho_c'][0] * 1e6  # J/(m^3.K), 2.7e6

    q = rho_c * (A_km2 * 1e6) * (h_km * 1e3) * (TR - t0)  # J
    return Rg * q / (P['t_khai_thac'][0] * GIAY_NAM) / 1e6  # MWth

def compute_mwth_set2(sample, t0, P):
    """R5 bộ 2: q2(b2_A, b2_h, b2_T_R, T0, b2_phi); MWth = Rg*q/(t*GIAY_NAM)/1e6."""
    A_km2 = sample['b2_A']       # km^2
    h_m = sample['b2_h']        # m
    TR = sample['b2_T_R']       # degC
    phi = sample['b2_phi']
    Rg = sample['b2_Rg']

    rc2 = P['b2_rho_r'][0] * P['b2_Cr'][0] * 1e3  # J/(m^3.K) of limestone, 2.43e6
    q = rc2 * (1 - phi) * (A_km2 * 1e6) * h_m * (TR - t0)  # J
    return Rg * q / (P['t_khai_thac'][0] * GIAY_NAM) / 1e6  # MWth

def compute_mwth_set6(sample, t0, P):
    """R6: q_r(h, T_R, T0); MWth = Rg*q/(t*GIAY_NAM)/1e6."""
    h_m = sample['h']           # m
    TR = sample['T_R']         # degC
    Rg = sample['Rg']
    rho = P['rho_c'][0] * 1e6  # J/(m^3.K), 2.7e6
    A = P['A'][0] * 1e6        # m^2, 25e6
    q = rho * A * h_m * (TR - t0)  # J
    return Rg * q / (P['t_khai_thac'][0] * GIAY_NAM) / 1e6  # MWth

# ---------- Per-sample generation (replicates original MC draw order) ----------
def gen_samples_set1(P, N, seed):
    """Order: A_dai, A_rong, h_day, h_dinh, T_R, Rg (as in f1)."""
    rnd = random.Random(seed)
    out = []
    for _ in range(N):
        a_dai = rnd.uniform(P['A_dai'][0], P['A_dai'][1])
        a_rong = rnd.uniform(P['A_rong'][0], P['A_rong'][1])
        h_day = rnd.uniform(P['h_day'][0], P['h_day'][1])
        h_dinh = rnd.uniform(P['h_dinh'][0], P['h_dinh'][1])
        TR = rnd.uniform(P['T_R'][0], P['T_R'][1])
        Rg = rnd.uniform(P['Rg'][0], P['Rg'][1])
        out.append({'A_dai': a_dai, 'A_rong': a_rong, 'h_day': h_day,
                     'h_dinh': h_dinh, 'T_R': TR, 'Rg': Rg})
    return out

def gen_samples_set2(P, N, seed):
    """Order: b2_A, b2_h, b2_T_R, b2_phi, b2_Rg (as in f2)."""
    rnd = random.Random(seed)
    out = []
    for _ in range(N):
        a = rnd.uniform(P['b2_A'][0], P['b2_A'][1])
        h = rnd.uniform(P['b2_h'][0], P['b2_h'][1])
        TR = rnd.uniform(P['b2_T_R'][0], P['b2_T_R'][1])
        phi = rnd.uniform(P['b2_phi'][0], P['b2_phi'][1])
        Rg = rnd.uniform(P['b2_Rg'][0], P['b2_Rg'][1])
        out.append({'b2_A': a, 'b2_h': h, 'b2_T_R': TR, 'b2_phi': phi, 'b2_Rg': Rg})
    return out

def gen_samples_set6(P, N, seed):
    """Order: h, T_R, Rg (as in R6 MC)."""
    rnd = random.Random(seed)
    out = []
    for _ in range(N):
        h = rnd.uniform(P['h'][0], P['h'][1])
        TR = rnd.uniform(P['T_R'][0], P['T_R'][1])
        Rg = rnd.uniform(P['Rg'][0], P['Rg'][1])
        out.append({'h': h, 'T_R': TR, 'Rg': Rg})
    return out

# ---------- Tornado analysis for one set ----------
def run_tornado_for_set(cfg):
    P = read_input_csv(cfg['csv_path'])
    samples = cfg['gen_samples_fn'](P, N, SEED)

    # T0 fixed at the primary scenario for the tornado runs (§VI.5 of ĐỀ CƯƠNG NCKH.md):
    # primary T0 = 25 °C for Bang sets, 23.4 °C for Red River basin set.
    t0_base = cfg['t0_primary']

    # Baseline: all parameters sampled
    baseline_mwth = [cfg['compute_fn'](s, t0_base, P) for s in samples]
    baseline_p50 = median(baseline_mwth)

    # Per-parameter low/high fixes (CRN: only the target parameter is overridden)
    param_names = cfg['param_names']  # non-degenerate parameters only
    bounds = cfg['bounds']
    results = []
    for pname in param_names:
        lo, hi = bounds[pname]
        # low fix
        low_mwth = []
        for s in samples:
            mod = dict(s)
            mod[pname] = lo
            low_mwth.append(cfg['compute_fn'](mod, t0_base, P))
        p50_low = median(low_mwth)
        # high fix
        high_mwth = []
        for s in samples:
            mod = dict(s)
            mod[pname] = hi
            high_mwth.append(cfg['compute_fn'](mod, t0_base, P))
        p50_high = median(high_mwth)
        swing = abs(p50_high - p50_low)
        results.append({
            'parameter': pname,
            'baseline_P50': baseline_p50,
            'low_P50': p50_low,
            'high_P50': p50_high,
            'swing': swing,
        })

    # Rank by swing descending
    results.sort(key=lambda r: r['swing'], reverse=True)
    for i, r in enumerate(results):
        r['rank'] = i + 1

    # T0 scenario P50s
    t0_results = []
    for label, t0_val in cfg['t0_scenarios']:
        mwths = [cfg['compute_fn'](s, t0_val, P) for s in samples]
        t0_results.append({'label': label, 't0': t0_val, 'P50_MWth': median(mwths)})

    return {
        'name': cfg['display_name'],
        'baseline_P50': baseline_p50,
        't0_primary': cfg['t0_primary'],
        'param_results': results,
        't0_results': t0_results,
        'param_display': cfg.get('param_display', {}),
    }

def median(xs):
    xs = sorted(xs)
    return xs[int(0.50 * len(xs))]

# ---------- Tornado chart ----------
def draw_tornado_chart(result, out_path):
    rs = result['param_results']
    n = len(rs)
    param_display = result.get('param_display', {r['parameter']: r['parameter'] for r in rs})
    names = [param_display[r['parameter']] for r in rs]
    lows = [r['low_P50'] for r in rs]
    highs = [r['high_P50'] for r in rs]
    baseline = result['baseline_P50']

    # Overall span across all bars plus baseline, with headroom so no bar clips at either edge.
    all_vals = lows + highs + [baseline]
    vmin, vmax = min(all_vals), max(all_vals)
    pad = 0.08 * (vmax - vmin) if vmax > vmin else 1.0

    fig, ax = plt.subplots(figsize=(8, max(2.5, 0.6 * n)))
    y = np.arange(n)

    for i in range(n):
        ax.barh(y[i], highs[i] - lows[i], left=lows[i], height=0.6,
                color='tab:blue', edgecolor='black')

    ax.axvline(baseline, color='red', linestyle='--', linewidth=1.5,
                label=f'Baseline P50 = {baseline:.1f} MWth')
    ax.set_yticks(y)
    ax.set_yticklabels(names)
    ax.set_xlabel('Thermal power P50 (MWth)')
    ax.set_xlim(max(0, vmin - pad), vmax + pad)
    ax.set_title(f'Tornado sensitivity — {result["name"]}\nprimary T0 = {result["t0_primary"]} °C')
    ax.legend(loc='upper right', fontsize=8)

    # Add wrapped T0 scenario notes below the axes (separate table, never bars).
    t0_lines = 'T0 scenarios (P50, MWth): ' + '; '.join(
        f'{r["label"]}={r["P50_MWth"]:.1f}' for r in result['t0_results'])
    fig.text(0.02, 0.01, textwrap.fill(t0_lines, width=110),
             fontsize=8, va='bottom', ha='left')

    plt.tight_layout(rect=(0, 0.10, 1, 1))
    plt.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f'  Chart saved: {out_path}')

# ---------- Main ----------
def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    results_dir = os.path.abspath(os.path.join(base_dir, '..', 'results'))
    out_dir = os.path.join(base_dir, 'out')
    os.makedirs(out_dir, exist_ok=True)

    # ---- Set definitions ----
    # Set 1: R5 bộ 1 (địa vật lý)
    set1_cfg = {
        'csv_path': os.path.join(results_dir, 'R5-nhiet-tich-tru-bang', 'input', 'thong-so.csv'),
        'gen_samples_fn': gen_samples_set1,
        'compute_fn': compute_mwth_set1,
        # non-degenerate sampled parameters (A_dai is constant 1.5)
        'param_names': ['A_rong', 'h_day', 'h_dinh', 'T_R', 'Rg'],
        'bounds': {
            'A_rong': (0.5, 1.3),
            'h_day': (6, 7),
            'h_dinh': (2, 3),
            'T_R': (167, 200),
            'Rg': (0.05, 0.20),
        },
        't0_scenarios': [
            ('T0 = 15 °C (USGS Circular 790)', 15.0),
            ('T0 = 25 °C (Hung et al. 2008)', 25.0),
        ],
        't0_primary': 25.0,
        'param_display': {
            'A_rong': 'A_rong (rộng, km)',
            'h_day': 'h_day (đáy, km; ↑chiều dày)',
            'h_dinh': 'h_dinh (đỉnh, km; ↑giảm h_day−h_dinh)',
            'T_R': 'T_R (°C)',
            'Rg': 'Rg',
        },
        'display_name': 'R5 bộ 1 (địa vật lý)',
    }

    # Set 2: R5 bộ 2 (Hung)
    set2_cfg = {
        'csv_path': os.path.join(results_dir, 'R5-nhiet-tich-tru-bang', 'input', 'thong-so.csv'),
        'gen_samples_fn': gen_samples_set2,
        'compute_fn': compute_mwth_set2,
        'param_names': ['b2_A', 'b2_h', 'b2_T_R', 'b2_phi', 'b2_Rg'],
        'bounds': {
            'b2_A': (0.76, 2.28),
            'b2_h': (600, 800),
            'b2_T_R': (138.1, 214.0),
            'b2_phi': (0.03, 0.07),
            'b2_Rg': (0.10, 0.25),
        },
        't0_scenarios': [
            ('T0 = 15 °C (USGS Circular 790)', 15.0),
            ('T0 = 25 °C (Hung et al. 2008)', 25.0),
        ],
        't0_primary': 25.0,
        'param_display': {
            'b2_A': 'b2_A (diện tích, km²)',
            'b2_h': 'b2_h (chiều dày, m; ↑chiều dày)',
            'b2_T_R': 'b2_T_R (°C)',
            'b2_phi': 'b2_phi (độ rỗng)',
            'b2_Rg': 'b2_Rg',
        },
        'display_name': 'R5 bộ 2 (Hung)',
    }

    # Set 3: R6 (Quỳnh Phụ–Hưng Hà)
    set6_cfg = {
        'csv_path': os.path.join(results_dir, 'R6-nhiet-tich-tru-quynh-phu-hung-ha', 'input', 'thong-so.csv'),
        'gen_samples_fn': gen_samples_set6,
        'compute_fn': compute_mwth_set6,
        'param_names': ['h', 'T_R', 'Rg'],
        'bounds': {
            'h': (50, 55),
            'T_R': (37, 50),
            'Rg': (0.05, 0.20),
        },
        't0_scenarios': [
            ('T0 = 15 °C (USGS Circular 790)', 15.0),
            ('T0 = 23.4 °C (Doan et al. 2010)', 23.4),
            ('T0 = 27 °C (Tran & Nguyen 2020)', 27.0),
        ],
        't0_primary': 23.4,
        'param_display': {
            'h': 'h (chiều dày, m; ↑chiều dày)',
            'T_R': 'T_R (°C)',
            'Rg': 'Rg',
        },
        'display_name': 'R6 (Quỳnh Phụ–Hưng Hà)',
    }

    sets = [set1_cfg, set2_cfg, set6_cfg]

    all_param_rows = []
    all_t0_rows = []
    summary_rows = []

    for cfg in sets:
        print(f'Running tornado for: {cfg["display_name"]}')
        result = run_tornado_for_set(cfg)

        # Parameter rows (for tornado-params.csv)
        for r in result['param_results']:
            all_param_rows.append({
                'set': result['name'],
                'parameter': r['parameter'],
                'baseline_P50_MWth': f'{r["baseline_P50"]:.2f}',
                'low_P50_MWth': f'{r["low_P50"]:.2f}',
                'high_P50_MWth': f'{r["high_P50"]:.2f}',
                'swing_MWth': f'{r["swing"]:.2f}',
                'rank': r['rank'],
            })

        # T0 scenario rows (for tornado-t0.csv)
        for t in result['t0_results']:
            all_t0_rows.append({
                'set': result['name'],
                'T0_scenario': t['label'],
                'P50_MWth': f'{t["P50_MWth"]:.2f}',
            })

        # Leading parameter (rank 1)
        top = result['param_results'][0]
        summary_rows.append({
            'set': result['name'],
            'leading_parameter': top['parameter'],
            'leading_swing_MWth': f'{top["swing"]:.2f}',
            'leading_rank': top['rank'],
            'leading_baseline_P50_MWth': f'{top["baseline_P50"]:.2f}',
        })

        # Tornado chart
        safe_name = result['name'].replace(' ', '_').replace('/', '_')
        chart_path = os.path.join(out_dir, f'tornado_{safe_name}.png')
        draw_tornado_chart(result, chart_path)

    # Write tornado-params.csv
    fieldnames = ['set', 'parameter', 'baseline_P50_MWth', 'low_P50_MWth',
                  'high_P50_MWth', 'swing_MWth', 'rank']
    with open(os.path.join(out_dir, 'tornado-params.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in all_param_rows:
            w.writerow(row)

    # Write tornado-t0.csv
    with open(os.path.join(out_dir, 'tornado-t0.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['set', 'T0_scenario', 'P50_MWth'])
        w.writeheader()
        for row in all_t0_rows:
            w.writerow(row)

    # Write tornado-summary.csv
    with open(os.path.join(out_dir, 'tornado-summary.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['set', 'leading_parameter', 'leading_swing_MWth',
                                           'leading_rank', 'leading_baseline_P50_MWth'])
        w.writeheader()
        for row in summary_rows:
            w.writerow(row)

    print(f'\nOutputs written to: {out_dir}')
    print('  tornado-params.csv')
    print('  tornado-t0.csv')
    print('  tornado-summary.csv')
    for cfg in sets:
        safe = cfg['display_name'].replace(' ', '_').replace('/', '_')
        print(f'  tornado_{safe}.png')

if __name__ == '__main__':
    main()
