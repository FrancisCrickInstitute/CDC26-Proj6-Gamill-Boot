"""Figures for the sensitivity report. Reads only the deliverable tables.

Usage: python 07_figures.py <results_dir>

Colour carries one job per figure and is always doubled by marker shape or cell text. The three
series colours are the first three slots of the dataviz reference palette, the subset documented
as separable for all pairs, including under colour-vision deficiency. Text stays in ink.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

SURFACE, INK, MUTED, GRID, NEUTRAL = '#fcfcfb', '#0b0b0b', '#52514e', '#e6e5e0', '#dddcd6'
BLUE, ORANGE, AQUA = '#2a78d6', '#eb6834', '#1baf7a'
STUDY_NAME = {'GSE263468': 'GSE263468\nDharshini', 'GSE243292': 'GSE243292\nNguyen', 'GSE303823': 'GSE303823\nChia', 'GSE284141': 'GSE284141\nFarrell',
              'GSE327289': 'GSE327289\nEstrella', 'GSE138852': 'GSE138852\nGrubman', 'GSE287652': 'GSE287652\nRodriguez'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': GRID, 'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': INK,
                     'text.color': INK, 'figure.facecolor': SURFACE, 'axes.facecolor': SURFACE, 'savefig.facecolor': SURFACE, 'axes.titlesize': 10,
                     'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'svg.fonttype': 'none'})


def style(ax, zero=True):
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.grid(axis='x', color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    if zero:
        ax.axvline(0, color=MUTED, linewidth=1)


def save(fig, out, name):
    for ext in ('png', 'svg'):
        fig.savefig(out / f'{name}.{ext}', dpi=200, bbox_inches='tight')
    plt.close(fig)


def fig_design(res, out):
    m = pd.read_csv(res / 'design' / 'study_factor_matrix.csv')
    rank = {'varies_within_study': 2, 'constant_within_study': 1}
    m['rank'] = m.classification.map(rank).fillna(0)
    best = m.sort_values('rank', ascending=False).drop_duplicates(['study', 'factor'])
    factors = [f for f in m.factor.drop_duplicates() if f not in ('diagnosis_original', 'disease_group', 'brain_region_broad')]
    family = m.drop_duplicates('factor').set_index('factor').family
    studies = list(STUDY_NAME)
    grid = best.pivot(index='factor', columns='study', values='rank').reindex(index=factors, columns=studies).fillna(0)
    fig, ax = plt.subplots(figsize=(9.4, 0.33 * len(factors) + 1.6))
    colours = {2: BLUE, 1: NEUTRAL, 0: SURFACE}
    text = {2: 'varies', 1: 'fixed', 0: '–'}
    for i, factor in enumerate(factors):
        for j, study in enumerate(studies):
            v = int(grid.loc[factor, study])
            ax.add_patch(plt.Rectangle((j + 0.04, i + 0.08), 0.92, 0.84, color=colours[v], linewidth=0))
            ax.text(j + 0.5, i + 0.5, text[v], ha='center', va='center', fontsize=8, color='white' if v == 2 else MUTED, fontweight='bold' if v == 2 else 'normal')
    ax.set_xlim(0, len(studies))
    ax.set_ylim(len(factors), 0)
    ax.set_xticks(np.arange(len(studies)) + 0.5, [STUDY_NAME[s] for s in studies], fontsize=8)
    ax.set_yticks(np.arange(len(factors)) + 0.5, [f'{f.replace("_", " ")}  ({family[f]})' for f in factors], fontsize=8)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.legend(handles=[Patch(color=BLUE, label='varies between donors or libraries within the study'), Patch(color=NEUTRAL, label='fixed: one value for the whole study'),
                       Patch(facecolor=SURFACE, edgecolor=GRID, label='not recorded')], loc='upper center', bbox_to_anchor=(0.42, -0.02), ncol=3, frameon=False, fontsize=8)
    fig.suptitle('Sorting, chemistry and region vary within a study only in GSE263468', x=0.02, ha='left', fontsize=11, fontweight='bold')
    save(fig, out, 'fig1_design_matrix')


def fig_panels(res, out):
    rows = pd.read_csv(res / 'deliverables' / 'sensitivity_long.csv')
    summary = pd.read_csv(res / 'deliverables' / 'claim_robustness_summary.csv').set_index('claim_id')
    rows = rows[rows.state.eq('complete') & rows.logFC.notna()]
    papers = [p for p in ['nguyen2020', 'grubman2019', 'chia2025'] if p in set(rows.paper)]
    sizes = [rows[rows.paper.eq(p)].claim_id.nunique() for p in papers]
    fig, axes = plt.subplots(len(papers), 1, figsize=(8.6, 0.36 * sum(sizes) + 1.3 * len(papers)), gridspec_kw={'height_ratios': sizes}, squeeze=False)
    series = [('cells_retained', BLUE, 'o', 'only the cells each pipeline run kept'), ('leave_one_out', ORANGE, '^', 'one donor or pool left out'),
              ('model', AQUA, 's', 'model or quality-covariate change')]
    titles = {'nguyen2020': 'Nguyen 2020 — microglial state markers vs homeostatic (cell-level Wilcoxon)',
              'grubman2019': 'Grubman 2019 — AD vs control, entorhinal cortex (cell-level edgeR)',
              'chia2025': 'Chia 2025 — MSR1 in microglia, HSPA1A in oligodendrocytes (donor pseudobulk DESeq2)'}
    for ax, paper in zip(axes[:, 0], papers):
        r = rows[rows.paper.eq(paper)]
        claims = list(r.claim_id.drop_duplicates())
        for y, claim in enumerate(claims):
            c = r[r.claim_id.eq(claim)]
            ax.axhline(y, color=GRID, linewidth=0.6)
            for k, (family, colour, marker, _) in enumerate(series):
                fam = ['model', 'adjust_quality', 'adjust_metadata'] if family == 'model' else [family]
                pts = c[c.family.isin(fam)]
                ax.scatter(pts.logFC, np.full(len(pts), y + (k - 1) * 0.2), s=26, marker=marker, color=colour, edgecolor=SURFACE, linewidth=0.8, zorder=3)
            base = c[c.condition_id.eq('baseline')]
            ax.scatter(base.logFC, [y] * len(base), s=70, marker='D', color=INK, edgecolor=SURFACE, linewidth=1, zorder=4)
        labels = []
        for claim in claims:
            first = r[r.claim_id.eq(claim)].iloc[0]
            cls = summary.robustness_class.get(claim, '').replace('_', ' ')
            where = first.contrast.split(':')[0] if ':' in first.contrast else first.case
            versus = f', {first.case} vs {first.control}' if paper == 'chia2025' else ''
            labels.append(f'{first.gene} · {where}{versus}   [{cls}]')
        ax.set_yticks(range(len(claims)), labels, fontsize=8)
        ax.set_ylim(len(claims) - 0.5, -0.5)
        ax.set_title(titles.get(paper, paper))
        style(ax)
    axes[-1, 0].set_xlabel('log2 fold change (paper method)')
    handles = [Line2D([], [], marker='D', color=INK, linestyle='', markersize=7, label='baseline: paper method, deposited cells')]
    handles += [Line2D([], [], marker=m, color=c, linestyle='', markersize=6, label=l) for _, c, m, l in series]
    fig.legend(handles=handles, loc='lower center', ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.5, -0.045))
    fig.suptitle('Each claim re-estimated with one thing changed at a time', x=0.02, ha='left', fontsize=11, fontweight='bold', y=1.0)
    fig.tight_layout()
    save(fig, out, 'fig2_claim_sensitivity')


def fig_arm_pool(res, out):
    path = res / 'deliverables' / 'arm_pool_comparison.csv'
    if not path.exists():
        return
    a = pd.read_csv(path)
    a = a[a.runs_testable.ge(2)].reset_index(drop=True)
    if a.empty:
        return
    fig, ax = plt.subplots(figsize=(9.2, 0.3 * len(a) + 1.8), layout='constrained')
    runs = [('fable', BLUE, 'o', 'Best practices'), ('custom', ORANGE, '^', 'Custom'), ('clawbio', AQUA, 's', 'ClawBio')]
    for y, row in a.iterrows():
        ax.axhline(y, color=GRID, linewidth=0.6)
        for k, (arm, colour, marker, _) in enumerate(runs):
            for pool, filled in (('nobig', True), ('full', False)):
                value = row.get(f'{arm}_{pool}')
                if pd.notna(value):
                    ax.scatter(value, y + (k - 1) * 0.2, s=34, marker=marker, facecolor=colour if filled else SURFACE, edgecolor=colour, linewidth=1.4, zorder=3)
    short = {'Preclinical AD neuropathology': 'preclinical', 'Control': 'control'}
    ax.set_yticks(range(len(a)), [f'{r.gene} · {r.label} · {short.get(r.case_dx, r.case_dx)} vs {short.get(r.control_dx, r.control_dx)}  ({r.paper[:-4].capitalize()})'
                                  for r in a.itertuples()], fontsize=8)
    ax.set_ylim(len(a) - 0.5, -0.5)
    style(ax)
    ax.set_xlabel('log2 fold change (donor-level limma-voom, same donors in every run)')
    handles = [Line2D([], [], marker=m, color=c, linestyle='', markersize=6, label=l) for _, c, m, l in runs]
    handles += [Line2D([], [], marker='o', color=MUTED, linestyle='', markersize=6, label='pool without GSE263468 (filled)'),
                Line2D([], [], marker='o', markerfacecolor=SURFACE, markeredgecolor=MUTED, linestyle='', markersize=6, label='full pool (open)')]
    fig.legend(handles=handles, loc='outside lower center', ncol=5, frameon=False, fontsize=8)
    fig.suptitle('The same claim in six pipeline runs: three skill sets, with and without the large dataset', x=0.01, ha='left', fontsize=11, fontweight='bold')
    save(fig, out, 'fig3_arm_pool')


def fig_cross(res, out):
    path = res / 'deliverables' / 'cross_paper_agreement.csv'
    if not path.exists():
        return
    c = pd.read_csv(path)
    c = c[c.state.eq('complete') & c.logFC.notna()]
    keep = c.groupby('claim_id').study.nunique()
    c = c[c.claim_id.isin(keep[keep >= 2].index)].sort_values(['label', 'gene', 'claim_id', 'is_source_study'], ascending=[True, True, True, False])
    if c.empty:
        return
    c = c.reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(9.2, 0.24 * len(c) + 1.8), layout='constrained')
    last, labels = None, []
    for y, r in c.iterrows():
        if r.claim_id != last:
            ax.axhline(y - 0.5, color=GRID, linewidth=0.8)
            last = r.claim_id
        ax.plot([r.ci_low, r.ci_high], [y, y], color=BLUE, linewidth=2, solid_capstyle='round', zorder=2)
        ax.scatter(r.logFC, y, s=42, marker='o', facecolor=BLUE if r.is_source_study else SURFACE, edgecolor=BLUE, linewidth=1.5, zorder=3)
        arrow = '↑' if r.direction == 'up' else '↓'
        labels.append(f'{r.gene} {arrow} {r.label} · {r.study}  ({int(r.n_case)} vs {int(r.n_control)})')
    ax.set_yticks(range(len(c)), labels, fontsize=7.5)
    ax.set_ylim(len(c) - 0.5, -0.5)
    style(ax)
    ax.set_xlabel('log2 fold change, case vs control, with 95% interval (donor-level)')
    fig.legend(handles=[Line2D([], [], marker='o', color=BLUE, linestyle='', markersize=6, label='study that made the claim'),
                        Line2D([], [], marker='o', markerfacecolor=SURFACE, markeredgecolor=BLUE, linestyle='', markersize=6, label='another study, same cell type and contrast')],
               loc='outside lower center', ncol=2, frameon=False, fontsize=8)
    fig.suptitle('Claimed genes estimated in every study with the same contrast (arrow = claimed direction)', x=0.01, ha='left', fontsize=11, fontweight='bold')
    save(fig, out, 'fig4_cross_study')


def fig_technical(res, out):
    path = res / 'deliverables' / 'technical_effects_GSE263468.csv'
    if not path.exists():
        return
    t = pd.read_csv(path)
    t = t[t.tag.eq('fable_full') & t.condition_id.eq('technical:joint') & t.state.eq('complete') & t.claim_gene_in_this_cell_type & t.logFC.notna()]
    if t.empty:
        return
    t['factor'] = t.coef.str.split('__').str[0]
    flip = t.coef.eq('sort_fraction__All_nuclei__vs__NeuN_sorted')  # report sorting always as NeuN-sorted vs all nuclei
    t.loc[flip, 'logFC'] = -t.loc[flip, 'logFC']
    t['row'] = t.gene + ' · ' + t.label
    rows = list(t.row.drop_duplicates())
    own = pd.read_csv(res / 'deliverables' / 'arm_pool_comparison.csv')
    fig, ax = plt.subplots(figsize=(9.2, 0.3 * len(rows) + 1.9), layout='constrained')
    series = [('sort_fraction', BLUE, 'o', 'sorting (NeuN+ vs all nuclei)'), ('technology', ORANGE, '^', 'chemistry (10x vs Drop-seq)'), ('brain_region', AQUA, 's', 'region (vs most-sampled region)')]
    for y, name in enumerate(rows):
        ax.axhline(y, color=GRID, linewidth=0.6)
        for k, (factor, colour, marker, _) in enumerate(series):
            pts = t[t.row.eq(name) & t.factor.eq(factor)]
            ax.scatter(pts.logFC, np.full(len(pts), y + (k - 1) * 0.2), s=30, marker=marker, color=colour, edgecolor=SURFACE, linewidth=0.8, zorder=3)
        gene, label = name.split(' · ')
        claimed = own[own.gene.eq(gene) & own.label.eq(label) & own.fable_nobig.notna()]
        ax.scatter(claimed.fable_nobig, [y] * len(claimed), s=60, marker='D', color=INK, edgecolor=SURFACE, linewidth=1, zorder=4)
    ax.set_yticks(range(len(rows)), rows, fontsize=8)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    style(ax)
    ax.set_xlabel('log2 fold change')
    handles = [Line2D([], [], marker=m, color=c, linestyle='', markersize=6, label=l) for _, c, m, l in series]
    handles.append(Line2D([], [], marker='D', color=INK, linestyle='', markersize=7, label='disease effect in the study that made the claim (donor-level)'))
    fig.legend(handles=handles, loc='outside lower center', ncol=2, frameon=False, fontsize=8)
    fig.suptitle('How far technical factors alone move the claimed genes (GSE263468, same donors, libraries as units)', x=0.01, ha='left', fontsize=11, fontweight='bold')
    save(fig, out, 'fig5_technical_effects')


def main():
    res = Path(sys.argv[1])
    out = res / 'deliverables' / 'figures'
    out.mkdir(parents=True, exist_ok=True)
    for make in (fig_design, fig_panels, fig_arm_pool, fig_cross, fig_technical):
        make(res, out)
        print(make.__name__, 'done')


if __name__ == '__main__':
    main()
