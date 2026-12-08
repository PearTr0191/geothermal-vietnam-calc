#!/usr/bin/env python
"""
Generate Figure 3 (Bang power estimates, log scale) and Figure 4
(modeled MWth vs natural heat flow) from frozen local numerical outputs.

Data sources (all recovered from local files):
- Figure 3: D:\Projects\FLSS-ISEF\ĐỀ CƯƠNG NCKH.md (Hình 3, §VIII); R5/ket-qua.md (Monte Carlo, T0=25°C)
- Figure 4: R7/ket-qua-r7.md (§E phép kiểm (e)); R6/ket-qua.md (Quỳnh Phu–Hưng Hà model P50)

Output directory: ma-tinh-so/results/hinh-3-4/ (PNG + SVG for each figure)
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

OUTDIR = Path(__file__).parent
OUTDIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# Figure 3 data: Bang power estimates (MWe), log axis
# ============================================================

# Published estimates (grey) — Đề CƯƠNG NCKH.md "So với các đánh giá đã công bố"
published_estimates = [
    {
        'label': 'Tran Anh Vu et al. 2017\n(graphical; 40 l/s)',
        'low': 3.0,
        'high': 4.0,
        'source': 'Đề CƯƠNG NCKH.md; R5/ket-qua.md "So với các đánh giá đã công bố"',
        'type': 'range',
    },
    {
        'label': 'Nguyen Tien Hung et al. 2008\n(volumetric; 4.129 = 90% prob, 13.678 = 50% prob)',
        'low': 4.129,
        'high': 13.678,
        'source': 'R5/ket-qua.md table "So với các đánh giá đã công bố"',
        'type': 'range_prob',
    },
    {
        'label': 'Nguyen Thac Cuong & Nguyen Tuan Anh 2008\n(volumetric; base 120°C)',
        'low': 22.0,
        'high': 63.0,
        'source': 'R5/ket-qua.md table "So với các đánh giá đã công bố"',
        'type': 'range',
    },
    {
        'label': 'Tran Trong Thang & Nguyen Thac Cuong 2020\n(Muffler & Cataldi 1978)',
        'low': 23.7,
        'high': 23.7,
        'source': 'R5/ket-qua.md table "So với các đánh giá đã công bố"',
        'type': 'point',
    },
]

# Group Monte Carlo P10-P50-P90 with 10% efficiency (nc=10%, F=95%), T0=25°C
# From R5/ket-qua.md Monte Carlo table (T0 = 25 °C, "Công suất điện chỉ thị (MWe)")
group_mc = [
    {
        'label': 'Bộ 1: Geophysical input\n(Monte Carlo, T0=25°C, 10% eff.)',
        'p10': 14.8,
        'p50': 29.7,
        'p90': 53.2,
        'source': 'R5/ket-qua.md Monte Carlo table (T0=25°C)',
        'color': '#1f77b4',
    },
    {
        'label': 'Bộ 2: Hung et al. 2008 params\n(Monte Carlo, T0=25°C, 10% eff.)',
        'p10': 3.7,
        'p50': 6.7,
        'p90': 11.5,
        'source': 'R5/ket-qua.md Monte Carlo table (T0=25°C)',
        'color': '#2ca02c',
    },
]

# ============================================================
# Figure 4 data: Model MWth vs natural heat flow (log axis)
# ============================================================

# Model thermal power (MWth) P10-P50-P90 at T0=25°C
# From R7/ket-qua-r7.md §A (T0=25°C), rows "Công suất nhiệt TB (MWth)".
model_mwth = [
    {
        'label': 'Bộ 1: Geophysical input\n(Monte Carlo, T0=25°C)',
        'p10': 141.1,
        'p50': 282.2,
        'p90': 505.8,
        'source': 'R7/ket-qua-r7.md §A Table, row "Công suất nhiệt TB (MWth)" (T0=25°C)',
        'color': '#1f77b4',
    },
    {
        'label': 'Bộ 2: Hung et al. 2008 params\n(Monte Carlo, T0=25°C)',
        'p10': 34.9,
        'p50': 63.4,
        'p90': 109.7,
        'source': 'R7/ket-qua-r7.md §A Table, row "Công suất nhiệt TB (MWth)" (T0=25°C)',
        'color': '#2ca02c',
    },
]

# Natural heat flow at the spring (red, upper bound) — R7 §E table, T0=25°C ONLY
natural_flow = [
    {
        'label': 'Natural: 40 l/s, Tsp=105°C, T0=25°C',
        'value': 12.8,
        'source': 'R7/ket-qua-r7.md §E table (ṁ=40 l/s)',
    },
    {
        'label': 'Natural: 50 l/s, Tsp=105°C, T0=25°C',
        'value': 16.0,
        'source': 'R7/ket-qua-r7.md §E table (ṁ=50 l/s)',
    },
]

# Quynh Phu–Hưng Hà actual-use comparison (distinct from natural-flow measurement)
# R7 §E: "mức dùng thực tế khoảng 0,53 MWt (sử dụng nhiệt trực tiếp ở Thái Bình)"
# R6/ket-qua.md: P50 = 9.1 MWth at T0=23.4°C
qphh_actual_use_mwth = 0.53
qphh_model_p50_mwth = 9.1
qphh_model_p50_t0 = 23.4


# ============================================================
# Plotting helpers
# ============================================================

def setup_scientific_style():
    plt.rcParams.update({
        'font.family': 'DejaVu Sans',
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 13,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'legend.fontsize': 10,
        'figure.dpi': 300,
        'savefig.dpi': 300,
        'savefig.bbox': 'tight',
        'savefig.pad_inches': 0.1,
        'svg.hashsalt': 'flss-isef',
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'grid.alpha': 0.3,
        'grid.linewidth': 0.5,
    })


def _log_xticks(ax, lo, hi, steps):
    """Set log x ticks to a clean subset within [lo, hi]."""
    ticks = sorted(set(t for t in steps if lo <= t <= hi))
    ax.set_xticks(ticks)
    ax.set_xticklabels([('%g' % t) if t in ticks else '' for t in ticks])


def plot_figure3():
    """Figure 3: Bang power estimates (MWe), logarithmic x axis."""
    fig, ax = plt.subplots(figsize=(10, 6))
    setup_scientific_style()

    # Y positions: published estimates first (rows 0..3), then group MC (rows 4,5)
    y_rows = []
    y_pos = list(range(len(published_estimates))) + [len(published_estimates) + 0.7, len(published_estimates) + 1.7]

    for i, est in enumerate(published_estimates):
        y = y_pos[i]
        if est['type'] == 'point':
            ax.plot(est['low'], y, 's', color='#555555', markersize=9, zorder=5)
        else:
            ax.hlines(y, est['low'], est['high'], color='#555555', linewidth=2.5, zorder=4)
            ax.plot(est['low'], y, '|', color='#555555', markersize=11, markeredgewidth=1.8, zorder=5)
            ax.plot(est['high'], y, '|', color='#555555', markersize=11, markeredgewidth=1.8, zorder=5)

    for i, mc in enumerate(group_mc):
        y = y_pos[len(published_estimates) + i]
        ax.hlines(y, mc['p10'], mc['p90'], color=mc['color'], linewidth=3, alpha=0.55, zorder=4)
        ax.plot(mc['p50'], y, 'D', color=mc['color'], markersize=9, zorder=5)
        ax.plot(mc['p10'], y, '|', color=mc['color'], markersize=13, markeredgewidth=2, zorder=5)
        ax.plot(mc['p90'], y, '|', color=mc['color'], markersize=13, markeredgewidth=2, zorder=5)

    # Log axis
    ax.set_xscale('log')
    ax.set_xlim(1, 100)
    _log_xticks(ax, 1, 100, [1, 2, 2.5, 5, 10, 20, 25, 50, 100])
    ax.xaxis.set_minor_locator(matplotlib.ticker.LogLocator())

    # Y labels
    y_labels = [est['label'] for est in published_estimates] + [mc['label'] for mc in group_mc]
    ax.set_yticks(y_pos)
    ax.set_yticklabels(y_labels)
    ax.invert_yaxis()
    ax.set_ylim(-0.6, max(y_pos) + 0.6)

    ax.set_xlabel('Công suất điện (MWe)')
    ax.set_title('Hình 3. Các ước tính công suất điện cho mạch Bang\n(thang logarit)', pad=12)

    # Legend
    legend_elements = [
        Patch(facecolor='#555555', alpha=0.6, label='Đánh giá đã công bố'),
        Line2D([0], [0], color='#1f77b4', linewidth=3, alpha=0.55, marker='D', markersize=6,
               label='Bộ 1: Địa vật lý (P10–P90)'),
        Line2D([0], [0], color='#2ca02c', linewidth=3, alpha=0.55, marker='D', markersize=6,
               label='Bộ 2: Hung 2008 (P10–P90)'),
    ]
    ax.legend(handles=legend_elements, loc='lower right', framealpha=0.9)

    for ext in ('png', 'svg'):
        outpath = OUTDIR / f'figure3_bang_power_estimates.{ext}'
        fig.savefig(outpath, format=ext, metadata={'Date': None} if ext == 'svg' else {})
        print(f'Saved: {outpath}')

    data = {
        'figure': 'Figure 3',
        'description': 'Bang power estimates (MWe) on logarithmic scale',
        'published_estimates': published_estimates,
        'group_monte_carlo': group_mc,
        'notes': 'Group series: Monte Carlo, seed 20261114, 100k runs, uniform sampling between the two cận, T0=25°C, 10% efficiency (nc=10%, F=95%). Narrowest interpretation: T0=25°C, matching the comparison "Đặt cạnh nhau (T0 = 25 °C, Monte Carlo)" in R5/ket-qua.md.',
    }
    with open(OUTDIR / 'figure3_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    plt.close(fig)
    return data


def plot_figure4():
    """Figure 4: Model MWth vs natural heat flow (log axis)."""
    fig, ax = plt.subplots(figsize=(10, 6))
    setup_scientific_style()

    # Rows: model MC rows 0,1; natural flow rows 2,3; QPHH actual use row 4; QPHH model P50 row 5
    y_positions = [0, 1, 2, 3, 4, 5]
    y_labels = []

    for i, mm in enumerate(model_mwth):
        y = y_positions[i]
        y_labels.append(mm['label'])
        ax.hlines(y, mm['p10'], mm['p90'], color=mm['color'], linewidth=3, alpha=0.55, zorder=4)
        ax.plot(mm['p50'], y, 'D', color=mm['color'], markersize=9, zorder=5)
        ax.plot(mm['p10'], y, '|', color=mm['color'], markersize=13, markeredgewidth=2, zorder=5)
        ax.plot(mm['p90'], y, '|', color=mm['color'], markersize=13, markeredgewidth=2, zorder=5)

    for i, nf in enumerate(natural_flow):
        y = y_positions[2 + i]
        y_labels.append(nf['label'])
        ax.plot(nf['value'], y, 's', color='#d62728', markersize=9, zorder=5)
        ax.text(nf['value'] * 1.06, y, f'{nf["value"]:.1f}', color='#d62728', va='center',
                ha='left', fontsize=9)

    # QPHH actual use (violet diamond)
    y = y_positions[4]
    y_labels.append('Quynh Phu–Hưng Hà: sử dụng thực tế\n(0.53 MWt, Thái Bình)')
    ax.plot(qphh_actual_use_mwth, y, '^', color='#9467bd', markersize=10, zorder=5)
    ax.text(qphh_actual_use_mwth * 1.06, y, f'{qphh_actual_use_mwth:.2f}', color='#9467bd',
            va='center', ha='left', fontsize=9)

    # QPHH model P50 (violet, smaller marker, for reference)
    y = y_positions[5]
    y_labels.append('Quynh Phu–Hưng Hà: mô hình P50\n(9.1 MWth, T0=23.4°C)')
    ax.plot(qphh_model_p50_mwth, y, '^', color='#9467bd', markersize=8, alpha=0.5, zorder=5)
    ax.text(qphh_model_p50_mwth * 1.06, y, f'{qphh_model_p50_mwth:.1f}', color='#9467bd',
            va='center', ha='left', fontsize=9, alpha=0.5)

    # Log axis
    ax.set_xscale('log')
    ax.set_xlim(0.3, 800)
    _log_xticks(ax, 0.3, 800, [0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500])
    ax.xaxis.set_minor_locator(matplotlib.ticker.LogLocator())

    ax.set_yticks(y_positions)
    ax.set_yticklabels(y_labels)
    ax.invert_yaxis()
    ax.set_ylim(-0.6, max(y_positions) + 0.6)

    ax.set_xlabel('Công suất nhiệt (MWth)')
    ax.set_title('Hình 4. Công suất nhiệt mô hình (P10–P90) so với dòng tự nhiên & mức sử dụng thực tế\nMWth trực tiếp từ R7, T0=25 °C (thang logarit)', pad=12)

    # Legend — placed below axes (ncol=2) to avoid overlap with any data markers.
    legend_elements = [
        Line2D([0], [0], color='#1f77b4', linewidth=3, alpha=0.55, marker='D', markersize=6,
               label='Bộ 1: Địa vật lý (P10–P90)'),
        Line2D([0], [0], color='#2ca02c', linewidth=3, alpha=0.55, marker='D', markersize=6,
               label='Bộ 2: Hung 2008 (P10–P90)'),
        Line2D([0], [0], marker='s', color='#d62728', linestyle='', markersize=8,
               label='Lưu lượng nhiệt tự nhiên (cận trên, đỏ)'),
        Line2D([0], [0], marker='^', color='#9467bd', linestyle='', markersize=8,
               label='Quỳnh Phu–Hưng Hà (sử dụng thực tế / mô hình P50)'),
    ]
    ax.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, -0.18),
              ncol=2, framealpha=0.9)

    for ext in ('png', 'svg'):
        outpath = OUTDIR / f'figure4_mwth_vs_natural_flow.{ext}'
        fig.savefig(outpath, format=ext, metadata={'Date': None} if ext == 'svg' else {})
        print(f'Saved: {outpath}')

    data = {
        'figure': 'Figure 4',
        'description': 'Modeled MWth vs natural heat flow (log scale)',
        'model_mwth': model_mwth,
        'natural_heat_flow': natural_flow,
        'qphh_actual_use_mwth': qphh_actual_use_mwth,
        'qphh_model_p50_mwth': qphh_model_p50_mwth,
        'qphh_model_p50_t0': qphh_model_p50_t0,
        'notes': ('Model MWth: R7/ket-qua-r7.md §A Table, row "Công suất nhiệt TB (MWth)", Monte Carlo, seed 20261114, 100k runs, T0=25°C. '
                  'Natural flow: R7/ket-qua-r7.md §E (ṁ·(h(Tsp)−h(T0)), Tsp=105°C, upper bound, T0=25°C only, no surface spring temperature). '
                  'QPHH actual use (0.53 MWth): direct-use in Thái Bình, Tran & Nguyen 2020. '
                  'QPHH model P50 (9.1 MWth, T0=23.4°C): R6/ket-qua.md.'),
    }
    with open(OUTDIR / 'figure4_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    plt.close(fig)
    return data


def main():
    print('Generating Figure 3...')
    plot_figure3()
    print('Generating Figure 4...')
    plot_figure4()
    print('Done.')

    print('\n=== FIGURE 3 PLOTTED VALUES ===')
    for e in published_estimates:
        if e['type'] == 'point':
            print(f"  {e['label'].splitlines()[0]}: {e['low']} MWe  [{e['source']}]")
        else:
            print(f"  {e['label'].splitlines()[0]}: {e['low']}–{e['high']} MWe  [{e['source']}]")
    for mc in group_mc:
        print(f"  {mc['label'].splitlines()[0]}: P10={mc['p10']}, P50={mc['p50']}, P90={mc['p90']} MWe  [{mc['source']}]")
    print('\n=== FIGURE 4 PLOTTED VALUES ===')
    for mm in model_mwth:
        print(f"  {mm['label'].splitlines()[0]}: P10={mm['p10']}, P50={mm['p50']}, P90={mm['p90']} MWth  [{mm['source']}]")
    for nf in natural_flow:
        print(f"  {nf['label']}: {nf['value']} MWth  [{nf['source']}]")
    print(f"  QPHH actual use: {qphh_actual_use_mwth} MWth [R7 §E / R6]")
    print(f"  QPHH model P50: {qphh_model_p50_mwth} MWth, T0={qphh_model_p50_t0}°C [R6/ket-qua.md]")


if __name__ == '__main__':
    main()