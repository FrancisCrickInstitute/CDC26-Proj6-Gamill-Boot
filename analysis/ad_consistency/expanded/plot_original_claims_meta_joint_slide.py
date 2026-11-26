"""Slide version of plot_original_claims_meta_joint.py, in the style of meta_vs_joint_eoad.py.

Same six claims and the same saved estimates; no model is fitted and no study rows are drawn.
One shared axis, one row per claim: meta-analysis (diamond) above the joint model (circle), in the
status colours of plot_style. Intervals beyond the axis limit are truncated and marked with an
arrowhead; nominal P is printed beside each estimate.
"""
from pathlib import Path
import sys, json, hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
sys.path.insert(0, str(ROOT.parent / 'added_claims'))
from plot_style import apply, COLORS
from scoring import score

apply()
matplotlib.rcParams.update({'font.family': 'Arial', 'text.color': '#000000', 'axes.labelcolor': '#000000',
                            'xtick.color': '#000000', 'ytick.color': '#000000'})
OUT = ROOT / 'results/original_claims_meta_joint'
mp = ROOT / 'results/meta_sensitivity.csv'
jp = ROOT.parent / 'combined/results/method_comparison.csv'
m, joint = pd.read_csv(mp), pd.read_csv(jp)
CLAIMS = ['grubman2019_C03', 'chia2025_C02', 'grubman2019_C04', 'grubman2019_C05', 'grubman2019_C09', 'chia2025_C01']
SCENARIOS = [('AD_plus_EOAD_preclinical', 'EOAD'), ('AD_plus_DSAD_preclinical', 'DSAD')]
LIM, OFF = 3.0, 0.19
X_M, X_P = 3.42, 4.95
MUTED = '#5F6B76'


def pfmt(p):
    return f'{p:.3f}' if p >= .001 else f'{p:.4f}' if p >= .0001 else f'{p:.0e}'


def draw(ax, y, est, lo, hi, color, marker, lw):
    a, b = max(lo, -LIM), min(hi, LIM)
    ax.plot([a, b], [y, y], color=color, lw=lw, solid_capstyle='butt', zorder=2)
    for edge, raw, arrow in [(a, lo, '<'), (b, hi, '>')]:
        if abs(raw) > LIM:
            ax.plot(edge, y, marker=arrow, color=color, ms=11, mew=0, clip_on=False, zorder=2)
    ax.plot(est, y, marker=marker, color=color, ms=14, mec='white', mew=1.6, zorder=3)


n = len(CLAIMS)
for scenario, tag in SCENARIOS:
    fig, ax = plt.subplots(figsize=(16.4, 7.5))
    fig.subplots_adjust(left=.19, right=.985, top=.92, bottom=.2)
    out = []
    for i, claim in enumerate(CLAIMS):
        meta = m[(m.scenario == scenario) & (m.claim_id == claim)].iloc[0]
        jr = joint[(joint.scenario == scenario.replace('_plus', '')) & (joint.claim_id == claim) & (joint.method == 'joint')]
        assert len(jr) == 1 and meta.state == 'estimated'
        jr = jr.iloc[0]
        y = n - 1 - i
        if i:
            ax.plot([-5.05, 5.35], [y + .5, y + .5], color='#D9DEE3', lw=1, clip_on=False, zorder=0)
        ax.text(-3.5, y + .1, meta.gene, ha='right', va='center', fontsize=23, weight='bold')
        ax.text(-3.5, y - .24, meta.cell_type.replace('Endothelial cell', 'Endothelium').replace('Oligodendrocyte', 'Oligodendrocytes'),
                ha='right', va='center', fontsize=15, color=MUTED)
        ms_, js_ = score(meta.logFC, meta.P, meta.expected_direction), score(jr.logFC, jr.P, meta.expected_direction)
        for yy, name, row, status, marker, lw in [(y + OFF, 'Meta', meta, ms_, 'D', 2.5), (y - OFF, 'Joint', jr, js_, 'o', 5)]:
            strong = status == 'supported_nominal'
            draw(ax, yy, row.logFC, row.CI_low, row.CI_high, COLORS[status], marker, lw)
            ax.text(X_M, yy, name, ha='left', va='center', fontsize=16, color='#000000' if strong else MUTED,
                    weight='bold' if strong else 'normal')
            ax.text(X_P, yy, pfmt(row.P), ha='right', va='center', fontsize=16, color=COLORS[status] if strong else MUTED,
                    weight='bold' if strong else 'normal')
            out.append(dict(scenario=scenario, claim_id=claim, gene=meta.gene, cell_type=meta.cell_type, estimator=name.lower(),
                            k=int(row.k), logFC=row.logFC, CI_low=row.CI_low, CI_high=row.CI_high, P=row.P,
                            FDR=row.BH_FDR_tested_claims if name == 'Meta' else row.FDR, status=status))
    ax.plot([0, 0], [-.5, n - .5], color='#000000', lw=1.2, zorder=1)
    for x, label, ha in [(X_M, 'Method', 'left'), (X_P, 'P', 'right')]:
        ax.text(x, n - .38, label, ha=ha, va='bottom', fontsize=15, weight='bold')
    ax.set_xlim(-3.25, 5.05)
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_ylim(-.5, n - .5)
    ax.set_yticks([])
    ax.tick_params(axis='x', labelsize=16, length=6, width=1.2)
    for edge in ['top', 'right', 'left']:
        ax.spines[edge].set_visible(False)
    ax.spines['bottom'].set_color('#000000')
    ax.spines['bottom'].set_linewidth(1.2)
    ax.spines['bottom'].set_bounds(-3, 3)
    ax.set_xlabel('log$_2$ fold change, AD-related against control  ·  95% confidence interval', labelpad=10, fontsize=16, x=.376)
    handles = [
        Line2D([], [], marker='D', color='#000000', ls='', ms=12, mec='white', mew=1.4, label='Meta-analysis'),
        Line2D([], [], marker='o', color='#000000', ls='', ms=13, mec='white', mew=1.4, label='Joint model'),
        Line2D([], [], color=COLORS['supported_nominal'], lw=5, label='Expected direction, P < 0.05'),
        Line2D([], [], color=COLORS['direction_only'], lw=5, label='Expected direction, P ≥ 0.05'),
        Line2D([], [], marker='>', color=COLORS['direction_only'], ls='', ms=11, label='Continues past ±3'),
    ]
    fig.legend(handles=handles, loc='lower left', ncol=5, frameon=False, fontsize=15, bbox_to_anchor=(.06, .0),
               handletextpad=.5, columnspacing=1.8, handlelength=1.8)
    for ext in ['png', 'pdf', 'svg']:
        fig.savefig(OUT / f'original_claims_meta_joint_{tag}_slide.{ext}', dpi=200, transparent=True)
    plt.close(fig)
    pd.DataFrame(out).to_csv(OUT / f'slide_estimates_{tag}.csv', index=False)
    print(pd.DataFrame(out).drop(columns=['scenario', 'claim_id', 'cell_type']).round(4).to_string())
paths = [mp, jp, Path(__file__), ROOT.parent / 'plot_style.py', ROOT.parent / 'added_claims/scoring.py']
(OUT / 'PROVENANCE_slide.json').write_text(json.dumps({
    'inputs': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
    'claims': CLAIMS, 'models_fitted': 0, 'axis_limit': LIM,
    'note': 'Restyle of plot_original_claims_meta_joint.py to match meta_vs_joint_eoad.py; study rows omitted.'}, indent=2) + '\n')
