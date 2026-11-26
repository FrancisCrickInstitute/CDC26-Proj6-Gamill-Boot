"""Slide figure: claims whose nominal support differs between meta-analysis and the joint model.

Scenario: AD + EOAD + preclinical / control. No model is fitted here; estimates are read from
expanded/results/meta_sensitivity.csv and completion/results/scenario_comparison.csv.
Intervals beyond the axis limit are truncated and marked with an arrowhead; k and nominal P
are printed beside every estimate so the truncated values stay readable.
"""
from pathlib import Path
import sys, json, hashlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from plot_style import apply, COLORS, INK

apply()
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results/final_meta_vs_joint'
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / 'added_claims'))
from scoring import score

meta_src = ROOT / 'expanded/results/meta_sensitivity.csv'
joint_src = ROOT / 'completion/results/scenario_comparison.csv'
meta = pd.read_csv(meta_src)
meta = meta[meta.scenario.eq('AD_plus_EOAD_preclinical') & meta.state.eq('estimated')].set_index('claim_id')
joint = pd.read_csv(joint_src)
joint = joint[joint.scenario.eq('AD_EOAD_preclinical')].set_index('claim_id')

rows = []
for cid, m in meta.iterrows():
    j = joint.loc[cid]
    ms = score(m.logFC, m.P, m.expected_direction)
    js = score(j.logFC, j['P.Value'], m.expected_direction)
    if ms != js:
        rows.append((cid, m, j, ms, js))
assert len(rows) == 6 and all(ms == 'direction_only' and js == 'supported_nominal' for *_, ms, js in rows)

LIM, OFF = 3.0, 0.19
X_M, X_K, X_P = 3.42, 4.25, 4.95
# Deck style: Arial, black text, flat colour, no chart junk. Status colours stay those of plot_style.
matplotlib.rcParams.update({'font.family': 'Arial', 'text.color': '#000000', 'axes.labelcolor': '#000000',
                            'xtick.color': '#000000', 'ytick.color': '#000000'})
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


fig, ax = plt.subplots(figsize=(16.4, 7.5))
fig.subplots_adjust(left=.19, right=.985, top=.92, bottom=.2)
n = len(rows)
out = []
for i, (cid, m, j, ms, js) in enumerate(rows):
    y = n - 1 - i
    if i:
        ax.plot([-5.05, 5.35], [y + .5, y + .5], color='#D9DEE3', lw=1, clip_on=False, zorder=0)
    ax.text(-3.5, y + .1, m.gene, ha='right', va='center', fontsize=23, weight='bold')
    ax.text(-3.5, y - .24, m.cell_type.replace('Endothelial cell', 'Endothelium'), ha='right', va='center',
            fontsize=15, color=MUTED)
    draw(ax, y + OFF, m.logFC, m.CI_low, m.CI_high, COLORS[ms], 'D', 2.5)
    draw(ax, y - OFF, j.logFC, j.CI_low, j.CI_high, COLORS[js], 'o', 5)
    for yy, name, k, p, status in [(y + OFF, 'Meta', m.k, m.P, ms), (y - OFF, 'Joint', j.k, j['P.Value'], js)]:
        strong = status == 'supported_nominal'
        ax.text(X_M, yy, name, ha='left', va='center', fontsize=16, color='#000000' if strong else MUTED,
                weight='bold' if strong else 'normal')
        ax.text(X_K, yy, f'{int(k)}', ha='center', va='center', fontsize=16, color='#000000' if strong else MUTED)
        ax.text(X_P, yy, pfmt(p), ha='right', va='center', fontsize=16, color=COLORS[status] if strong else MUTED,
                weight='bold' if strong else 'normal')
    out.append(dict(claim_id=cid, gene=m.gene, cell_type=m.cell_type, estimator='meta', k=int(m.k), logFC=m.logFC,
                    CI_low=m.CI_low, CI_high=m.CI_high, P=m.P, status=ms))
    out.append(dict(claim_id=cid, gene=m.gene, cell_type=m.cell_type, estimator='joint', k=int(j.k), logFC=j.logFC,
                    CI_low=j.CI_low, CI_high=j.CI_high, P=j['P.Value'], FDR=j.FDR, status=js))
ax.plot([0, 0], [-.5, n - .5], color='#000000', lw=1.2, zorder=1)
for x, label, ha in [(X_M, 'Method', 'left'), (X_K, 'Studies', 'center'), (X_P, 'P', 'right')]:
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
ax.set_xlabel('log$_2$ fold change, AD-related against control  ·  95% confidence interval', labelpad=10, fontsize=16,
              x=.376)
handles = [
    Line2D([], [], marker='o', color=COLORS['supported_nominal'], lw=5, ms=13, mec='white', mew=1.4,
           label='Joint model: expected direction, P < 0.05'),
    Line2D([], [], marker='D', color=COLORS['direction_only'], lw=2.5, ms=13, mec='white', mew=1.4,
           label='Meta-analysis: expected direction, P ≥ 0.05'),
    Line2D([], [], marker='>', color=COLORS['direction_only'], ls='', ms=11, label='Interval continues past ±3'),
]
fig.legend(handles=handles, loc='lower left', ncol=3, frameon=False, fontsize=15, bbox_to_anchor=(.185, .0),
           handletextpad=.6, columnspacing=2.2, handlelength=2.4)
for ext in ['png', 'pdf', 'svg']:
    fig.savefig(OUT / f'ad_meta_vs_joint_EOAD_slide.{ext}', dpi=200, transparent=True)
pd.DataFrame(out).to_csv(OUT / 'EOAD_slide_estimates.csv', index=False)
paths = [meta_src, joint_src, Path(__file__), ROOT / 'plot_style.py', ROOT / 'added_claims/scoring.py']
(OUT / 'EOAD_slide_PROVENANCE.json').write_text(json.dumps({
    'inputs': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
    'scenario': {'meta': 'AD_plus_EOAD_preclinical', 'joint': 'AD_EOAD_preclinical'},
    'claims': n, 'models_fitted': 0, 'axis_limit': LIM}, indent=2))
print(pd.DataFrame(out).round(4).to_string())
