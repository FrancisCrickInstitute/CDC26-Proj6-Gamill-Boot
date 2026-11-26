"""Plot completed meta-analysis and joint-model estimates side by side.

No model is fitted here. Meta estimates come from expanded/results/meta_sensitivity.csv
and joint estimates from completion/results/scenario_comparison.csv, matched by scenario.
Intervals beyond the axis limit are truncated and marked with an arrowhead.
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
panel = ROOT / 'added_claims/claims.csv'
meta = pd.read_csv(meta_src)
joint = pd.read_csv(joint_src)
claims = pd.read_csv(panel).set_index('claim_id')

# (meta scenario key, joint scenario key, panel title)
SCENARIOS = [
    ('primary_AD', 'primary_AD', 'AD / control'),
    ('AD_plus_DSAD_preclinical', 'AD_DSAD_preclinical', 'AD + DSAD + preclinical / control'),
]
ids = [c for c in claims.index if c in set(meta.loc[meta.state.eq('estimated'), 'claim_id'])]
assert len(ids) == 11
labels = [claims.loc[c, 'gene'] + ' · ' + claims.loc[c, 'evaluation_cell_type'] for c in ids]
LIM, OFF = 4.0, 0.19
rows = []


def draw(ax, y, est, lo, hi, color, marker):
    a, b = max(lo, -LIM), min(hi, LIM)
    ax.plot([a, b], [y, y], color=color, lw=1.8, solid_capstyle='butt')
    for edge, raw, arrow in [(a, lo, '<'), (b, hi, '>')]:
        if abs(raw) > LIM:
            ax.plot(edge, y, marker=arrow, color=color, ms=7, clip_on=False)
        else:
            ax.plot([edge, edge], [y - .07, y + .07], color=color, lw=1.8)
    ax.plot(est, y, marker=marker, color=color, ms=7.5, mec='white', mew=.8, zorder=3)


fig, axes = plt.subplots(1, 2, figsize=(20, 8), sharey=True, sharex=True)
fig.subplots_adjust(left=.155, right=.985, top=.90, bottom=.20, wspace=.06)
for ax, (mkey, jkey, title) in zip(axes, SCENARIOS):
    ax.axvline(0, color='#9AA6B1', ls='--', lw=1, zorder=0)
    for i, cid in enumerate(ids):
        y = len(ids) - 1 - i
        m = meta[meta.scenario.eq(mkey) & meta.claim_id.eq(cid)]
        assert len(m) == 1
        m = m.iloc[0]
        direction = m.expected_direction
        j = joint[joint.scenario.eq(jkey) & joint.claim_id.eq(cid)]
        assert len(j) == 1
        j = j.iloc[0]
        if m.state == 'estimated':
            status = score(m.logFC, m.P, direction)
            draw(ax, y + OFF, m.logFC, m.CI_low, m.CI_high, COLORS[status], 'D')
            ax.text(5.15, y + OFF, f'k={int(m.k)}', ha='right', va='center', fontsize=10, color=INK)
            rows.append(dict(panel=title, claim_id=cid, gene=m.gene, cell_type=m.cell_type, estimator='meta',
                             k=int(m.k), logFC=m.logFC, CI_low=m.CI_low, CI_high=m.CI_high, P=m.P,
                             FDR=m.BH_FDR_tested_claims, status=status))
        else:
            ax.text(0, y + OFF, 'Fewer than 2 studies', ha='center', va='center', fontsize=10,
                    color=COLORS['not_testable'], bbox=dict(facecolor='white', edgecolor='none', pad=1))
        status = score(j.logFC, j['P.Value'], direction)
        draw(ax, y - OFF, j.logFC, j.CI_low, j.CI_high, COLORS[status], 'o')
        ax.text(5.15, y - OFF, f'k={int(j.k)}', ha='right', va='center', fontsize=10, color=INK)
        rows.append(dict(panel=title, claim_id=cid, gene=j.gene, cell_type=j.cell_type, estimator='joint',
                         k=int(j.k), logFC=j.logFC, CI_low=j.CI_low, CI_high=j.CI_high, P=j['P.Value'],
                         FDR=j.FDR, status=status))
    ax.set_title(title, fontsize=14, weight='bold', pad=14)
    ax.set_xlim(-4.3, 5.25)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_ylim(-.7, len(ids) - .3)
    ax.set_yticks(range(len(ids)), labels[::-1], fontsize=13)
    ax.tick_params(axis='y', length=0)
    ax.tick_params(axis='x', labelsize=12)
    for y in range(len(ids) - 1):
        ax.axhline(y + .5, color='#E3E8ED', lw=.6, zorder=0)
    for edge in ['top', 'right', 'left']:
        ax.spines[edge].set_visible(False)
    ax.spines['bottom'].set_color('#9AA6B1')
    ax.set_xlabel('log₂ fold change · 95% interval', labelpad=10, fontsize=12)

handles = [
    Line2D([], [], marker='D', color=INK, ls='-', lw=1.8, ms=7.5, label='Random-effects meta-analysis'),
    Line2D([], [], marker='o', color=INK, ls='-', lw=1.8, ms=7.5, label='Joint model, study-region adjusted'),
    Line2D([], [], marker='s', color=COLORS['supported_nominal'], ls='', ms=10, label='Expected direction, nominal P < 0.05'),
    Line2D([], [], marker='s', color=COLORS['direction_only'], ls='', ms=10, label='Expected direction only'),
    Line2D([], [], marker='s', color=COLORS['opposite_uncertain'], ls='', ms=10, label='Opposite direction, P ≥ 0.05'),
    Line2D([], [], marker='>', color=INK, ls='', ms=7, label='Interval continues past ±4'),
]
fig.legend(handles=handles, loc='lower center', ncol=3, frameon=False, fontsize=12, bbox_to_anchor=(.57, .0),
           handletextpad=.5, columnspacing=1.8)
for ext in ['png', 'pdf', 'svg']:
    fig.savefig(OUT / f'ad_meta_vs_joint.{ext}', dpi=200, transparent=True)
out = pd.DataFrame(rows)
assert set(out.status) <= {'supported_nominal', 'direction_only', 'opposite_uncertain'}, 'legend omits a plotted status'
out.to_csv(OUT / 'plotted_estimates.csv', index=False)
paths = [meta_src, joint_src, panel, Path(__file__), ROOT / 'plot_style.py', ROOT / 'added_claims/scoring.py']
(OUT / 'PROVENANCE.json').write_text(json.dumps({
    'inputs': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
    'scenarios': [dict(meta=m, joint=j, title=t) for m, j, t in SCENARIOS],
    'claims': len(ids), 'models_fitted': 0, 'axis_limit': LIM}, indent=2))
print(out.groupby(['panel', 'estimator', 'status']).size().to_string())
print(out[['panel', 'gene', 'estimator', 'k', 'logFC', 'CI_low', 'CI_high', 'P', 'FDR', 'status']].round(3).to_string())
