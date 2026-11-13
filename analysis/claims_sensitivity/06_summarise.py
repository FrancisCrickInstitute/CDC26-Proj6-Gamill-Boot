"""Collect panel outputs into the deliverable tables. No model is fitted here.

Usage: python 06_summarise.py <results_dir>   (a local copy of the run directory's small outputs)

The robustness class of a claim follows one fixed rule, applied to the paper-method panel:
  untestable                       the baseline itself is untestable
  direction_unstable               the estimate changes sign in a cell-set, leave-one-out or model condition
  depends_on_single_unit           leaving one donor or pool out moves the estimate by >= 50%, or changes
                                   the verdict with a >= 25% move
  sensitive_to_cell_filtering      the same, when only the cells an arm x pool run kept are used
  sensitive_to_model_or_covariate  the same, under a model or covariate change
  significance_only_change         a verdict changes but no estimate moves that far: significance, not effect
  robust_within_study              no verdict change in those conditions
Strata and replicate-unit adaptations are reported next to the class, never folded into it.

The rule was first written as "verdict change with a >= 25% move". After the Nguyen and Grubman
panels it was extended with the >= 50% clause, because an estimate that was already below the
paper's threshold can collapse without its verdict changing. The extension flags more claims as
fragile, never fewer, and was fixed before the Chia panel and the donor-level results were read.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from factors import ARM, POOL

CORE = ['cells_retained', 'leave_one_out', 'model', 'adjust_quality', 'adjust_metadata']
CLAIM_LABEL = {'Microglia': 'Microglia/PVM', 'Oligodendrocyte': 'Oligodendrocyte', 'Endothelial cell': 'Endothelial', 'Endothelial': 'Endothelial',
               'Capillary EC': 'Endothelial', 'Pericyte': 'Mural cell', 'Astrocyte': 'Astrocyte', 'Inhibitory neuron': 'Inhibitory neuron',
               'Excitatory neuron': 'Excitatory neuron'}
DX = {'AD': 'AD', 'Control': 'Control', 'DLB': 'DLB', 'PDD': 'PDD', 'DSAD': 'DSAD', 'EOAD': 'EOAD', 'Preclinical AD': 'Preclinical AD neuropathology'}


def paper_panels(res):
    rows = pd.concat([pd.read_csv(p) for p in sorted((res / 'panels').glob('*/sensitivity_rows.csv'))], ignore_index=True)
    base = rows[rows.condition_id.eq('baseline')].set_index('claim_id')
    rows['baseline_logFC'] = rows.claim_id.map(base.logFC)
    rows['baseline_verdict'] = rows.claim_id.map(base.verdict)
    rows['delta_logFC'] = rows.logFC - rows.baseline_logFC
    rows['relative_change'] = rows.delta_logFC.abs() / rows.baseline_logFC.abs()
    done = rows.state.eq('complete') & rows.logFC.notna() & rows.baseline_logFC.notna()
    rows['sign_changed'] = done & (np.sign(rows.logFC) != np.sign(rows.baseline_logFC))
    rows['verdict_changed'] = rows.state.eq('complete') & rows.verdict.ne(rows.baseline_verdict)
    rows['ci_low'] = rows.logFC - 1.96 * rows.SE
    rows['ci_high'] = rows.logFC + 1.96 * rows.SE
    tag = rows.condition_id.where(rows.family.eq('cells_retained')).str.split(':').str[1]
    rows['arm'], rows['pool'] = tag.map(ARM), tag.map(POOL)
    return rows


def classify(rows):
    out = []
    for claim_id, r in rows.groupby('claim_id', sort=False):
        b = r[r.condition_id.eq('baseline')].iloc[0]
        core = r[r.family.isin(CORE) & r.state.eq('complete')]
        changed = core[core.verdict_changed]
        big = core[(core.verdict_changed & (core.relative_change >= 0.25)) | (core.relative_change >= 0.5)]
        sign = core[core.sign_changed]
        if b.verdict == 'untestable':
            cls = 'untestable'
        elif len(sign):
            cls = 'direction_unstable'
        elif big.family.eq('leave_one_out').any():
            cls = 'depends_on_single_unit'
        elif big.family.eq('cells_retained').any():
            cls = 'sensitive_to_cell_filtering'
        elif len(big):
            cls = 'sensitive_to_model_or_covariate'
        elif len(changed):
            cls = 'significance_only_change'
        else:
            cls = 'robust_within_study'
        loo = r[r.family.eq('leave_one_out') & r.state.eq('complete')]
        worst = loo.loc[loo.delta_logFC.abs().idxmax()] if len(loo) and loo.delta_logFC.notna().any() else None
        cells = r[r.family.eq('cells_retained') & r.state.eq('complete')]
        strata = r[r.family.eq('stratum')]
        unit = r[r.family.eq('replicate_unit')]
        best_unit = unit[unit.state.eq('complete') & unit.logFC.notna()]
        if b.verdict == 'untestable':
            support = 'untestable'
        elif b.get('replicate_unit') == 'donor':
            support = 'baseline_is_already_donor_level'
        elif best_unit.empty:
            support = 'untestable_at_replicate_level'
        else:
            u = best_unit.iloc[0]
            same = np.sign(u.logFC) == np.sign(b.logFC)
            support = 'supported' if same and u.verdict == 'reproduced' else 'same_direction_not_significant' if same else 'opposite_direction'
        out.append({
            'paper': b.paper, 'study': b.study, 'claim_id': claim_id, 'gene': b.gene, 'cell_type': b.cell_type, 'contrast': b.contrast, 'direction': b.direction,
            'baseline_verdict': b.verdict, 'baseline_logFC': b.logFC, 'baseline_padj': b.get('padj'), 'baseline_n_case': b.get('n_case'), 'baseline_n_control': b.get('n_control'),
            'robustness_class': cls,
            'cell_sets_tested': len(cells), 'cell_sets_verdict_changed': int(cells.verdict_changed.sum()),
            'cell_sets_logFC_min': cells.logFC.min(), 'cell_sets_logFC_max': cells.logFC.max(),
            'leave_one_out_tested': len(loo), 'leave_one_out_verdict_changed': int(loo.verdict_changed.sum()),
            'most_influential_unit': None if worst is None else worst.detail, 'logFC_without_that_unit': None if worst is None else worst.logFC,
            'verdict_without_that_unit': None if worst is None else worst.verdict,
            'model_conditions_tested': int(core.family.isin(['model', 'adjust_quality', 'adjust_metadata']).sum()),
            'model_conditions_verdict_changed': int(core[core.family.isin(['model', 'adjust_quality', 'adjust_metadata'])].verdict_changed.sum()),
            'strata_tested': int(strata.state.eq('complete').sum()), 'strata_untestable': int(strata.state.ne('complete').sum()),
            'strata_same_direction': int((strata.state.eq('complete') & ~strata.sign_changed & strata.logFC.notna()).sum()),
            'strata_still_meeting_criterion': int((strata.verdict == b.verdict).sum()),
            'replicate_level_support': support,
            'replicate_level_logFC': None if best_unit.empty else best_unit.iloc[0].logFC, 'replicate_level_padj': None if best_unit.empty else best_unit.iloc[0].padj,
            'replicate_level_units_per_group': None if best_unit.empty else f'{best_unit.iloc[0].n_case:g} vs {best_unit.iloc[0].n_control:g}',
            'replicate_level_note': '; '.join(sorted(set(unit[unit.state.ne('complete')].reason.dropna()))),
        })
    return pd.DataFrame(out)


def pseudobulk(res, claims):
    latest = {}
    for f in sorted((res / 'pb_panels').glob('*/pb_results.csv')):  # a corrected rerun (<study>_v2) supersedes the first
        latest[f.parent.name.split('_v')[0]] = f
    files = list(latest.values())
    pb = pd.concat([pd.read_csv(f, low_memory=False) for f in files], ignore_index=True)
    status = pd.concat([pd.read_csv(f.with_name('pb_status.csv')) for f in files], ignore_index=True)
    c = claims.copy()
    c['label'] = c.cell_type.map(CLAIM_LABEL)
    c['case_dx'], c['control_dx'] = c.case.map(DX), c.control.map(DX)
    mapped = c.dropna(subset=['label', 'case_dx', 'control_dx'])
    disease = pb[pb.family.ne('technical_within_study') & pb.label_kind.eq('arm')]

    # Own-study donor-level estimate of every mappable claim in each arm x pool run.
    own = mapped.merge(disease[disease.family.eq('arm_pool')], left_on=['study', 'label', 'gene', 'case_dx', 'control_dx'],
                       right_on=['study', 'label', 'gene', 'case', 'control'], suffixes=('_claim', ''))
    own['matches_claim_direction'] = np.where(own.logFC.isna(), None, np.where(own.direction.eq('up'), own.logFC > 0, own.logFC < 0))
    arm = own.pivot_table(index=['paper', 'study', 'claim_id', 'gene', 'label', 'direction', 'case_dx', 'control_dx'], columns='tag', values='logFC', aggfunc='first').reset_index()
    tags = [t for t in ARM if t in arm.columns]
    arm['runs_testable'] = arm[tags].notna().sum(axis=1)
    arm['logFC_min'], arm['logFC_max'] = arm[tags].min(axis=1), arm[tags].max(axis=1)
    arm['same_sign_in_all_runs'] = (np.sign(arm[tags]).nunique(axis=1) <= 1) & arm.runs_testable.gt(0)
    pvals = own.pivot_table(index='claim_id', columns='tag', values='pval', aggfunc='first').add_prefix('p_').reset_index()
    arm = arm.merge(pvals, on='claim_id', how='left')

    # Metadata and quality adjustment on the canonical run: adjusted versus the matching unadjusted fit.
    canon = disease[disease.tag.eq('fable_nobig') | (disease.tag.eq('fable_full') & disease.study.eq('GSE263468'))]
    canon_own = mapped.merge(canon, left_on=['study', 'label', 'gene', 'case_dx', 'control_dx'], right_on=['study', 'label', 'gene', 'case', 'control'], suffixes=('_claim', ''))
    base = canon_own[canon_own.family.eq('arm_pool')].set_index('claim_id')
    adj = canon_own[canon_own.family.isin(['adjust_metadata', 'adjust_quality', 'leave_one_out', 'complete_case'])].copy()
    cc = adj[adj.family.eq('complete_case')].set_index(['claim_id', 'detail'])
    adj = adj[adj.family.ne('complete_case')]
    def reference(r, column):
        # Adjusted fits are compared with the unadjusted fit on the same donors: the complete-case
        # companion where donors were lost to missing metadata, otherwise the full-donor fit.
        if r.family == 'adjust_metadata' and (r.claim_id, r.detail) in cc.index:
            return cc[column].get((r.claim_id, r.detail), np.nan)
        return base[column].get(r.claim_id, np.nan)
    adj['reference_logFC'] = [reference(r, 'logFC') for r in adj.itertuples()]
    adj['reference_p'] = [reference(r, 'pval') for r in adj.itertuples()]
    adj['delta_logFC'] = adj.logFC - adj.reference_logFC
    both = adj.logFC.notna() & adj.reference_logFC.notna()
    adj['sign_changed'] = both & (np.sign(adj.logFC) != np.sign(adj.reference_logFC))
    adj['crosses_p05'] = both & ((adj.pval < 0.05) != (adj.reference_p < 0.05))
    adj['reference_available'] = both
    keep = ['paper', 'study', 'claim_id', 'gene', 'label', 'direction', 'case', 'control', 'family', 'detail', 'n_case', 'n_control', 'state', 'reason',
            'logFC', 'ci_low', 'ci_high', 'pval', 'padj', 'reference_logFC', 'reference_p', 'delta_logFC', 'sign_changed', 'crosses_p05', 'reference_available']
    adjustment = adj[keep]

    # Cross-paper agreement: each claimed gene x cell type, estimated in every study with the same contrast.
    cross = mapped[['paper', 'study', 'claim_id', 'gene', 'label', 'direction', 'case_dx', 'control_dx']].rename(columns={'study': 'source_study'})
    est = canon[canon.family.eq('arm_pool')][['study', 'label', 'gene', 'case', 'control', 'state', 'reason', 'n_case', 'n_control', 'logFC', 'ci_low', 'ci_high', 'pval', 'padj']]
    cross = cross.merge(est, left_on=['label', 'case_dx', 'control_dx'], right_on=['label', 'case', 'control'], suffixes=('', '_est'))
    cross = cross[cross.gene.eq(cross.gene_est) | cross.gene_est.isna()].drop(columns=['gene_est', 'case', 'control'])
    cross['is_source_study'] = cross.study.eq(cross.source_study)
    cross['matches_claim_direction'] = np.where(cross.logFC.isna(), None, np.where(cross.direction.eq('up'), cross.logFC > 0, cross.logFC < 0))
    cross['ci_excludes_zero'] = cross.ci_low.notna() & ((cross.ci_low > 0) | (cross.ci_high < 0))

    # Is a claimed change specific to the claimed cell type, or shared by every cell type of that study's cases?
    spec = canon[canon.family.eq('arm_pool') & canon.state.eq('complete') & canon.logFC.notna()]
    rows = []
    for r in mapped.itertuples():
        s_ = spec[spec.study.eq(r.study) & spec.gene.eq(r.gene) & spec.case.eq(r.case_dx) & spec.control.eq(r.control_dx)]
        here, other = s_[s_.label.eq(r.label)], s_[s_.label.ne(r.label)]
        if here.empty:
            continue
        rows.append({'paper': r.paper, 'study': r.study, 'claim_id': r.claim_id, 'gene': r.gene, 'claimed_label': r.label, 'direction': r.direction,
                     'logFC_claimed_cell_type': here.logFC.iloc[0], 'other_cell_types_tested': len(other), 'median_logFC_other_cell_types': other.logFC.median(),
                     'other_cell_types_same_direction': int((np.sign(other.logFC) == np.sign(here.logFC.iloc[0])).sum()),
                     'other_cell_types_at_least_half_the_effect': int(((other.logFC / here.logFC.iloc[0]) >= 0.5).sum()),
                     'other_cell_types': '; '.join(f'{l}={v:.2f}' for l, v in zip(other.label, other.logFC))})
    specificity = pd.DataFrame(rows)
    technical = pb[pb.family.eq('technical_within_study')].copy()
    flip = technical.coef.eq('sort_fraction__All_nuclei__vs__NeuN_sorted')
    technical['logFC_sorted_vs_all_or_as_named'] = np.where(flip, -technical.logFC, technical.logFC)
    technical['claim_gene_in_this_cell_type'] = [bool(((c.gene == g) & (c.label == l)).any()) for g, l in zip(technical.gene, technical.label)]
    dx = disease[disease.family.isin(['diagnosis_definition']) | (disease.study.eq('GSE287652') & disease.family.eq('arm_pool') & disease.tag.eq('fable_nobig'))]
    dx = mapped[mapped.study.eq('GSE287652')][['claim_id', 'gene', 'label', 'direction']].merge(dx, on=['gene', 'label'])
    return pb, status, arm, adjustment, cross, technical, dx, specificity


def main():
    res = Path(sys.argv[1])
    out = res / 'deliverables'
    out.mkdir(exist_ok=True)
    claims = pd.read_csv(Path(__file__).resolve().parents[1] / 'claims_validation_nobig' / 'claims.csv')
    rows = paper_panels(res)
    rows.to_csv(out / 'sensitivity_long.csv', index=False)
    summary = classify(rows)
    summary.to_csv(out / 'claim_robustness_summary.csv', index=False)
    key = {'paper_panels': {p: {'claims': int(len(s)), 'classes': s.robustness_class.value_counts().to_dict(), 'replicate_level': s.replicate_level_support.value_counts().to_dict()}
                            for p, s in summary.groupby('paper')},
           'conditions_run': int(rows.condition_id.nunique()), 'claim_condition_rows': int(len(rows))}
    if (res / 'pb_panels').exists() and any((res / 'pb_panels').glob('*/pb_results.csv')):
        pb, status, arm, adjustment, cross, technical, dx, specificity = pseudobulk(res, claims)
        specificity.to_csv(out / 'cell_type_specificity.csv', index=False)
        pb.to_csv(out / 'pb_sensitivity_long.csv.gz', index=False)
        status.to_csv(out / 'pb_model_status.csv', index=False)
        arm.to_csv(out / 'arm_pool_comparison.csv', index=False)
        adjustment.to_csv(out / 'metadata_and_quality_adjustment.csv', index=False)
        cross.to_csv(out / 'cross_paper_agreement.csv', index=False)
        technical.to_csv(out / 'technical_effects_GSE263468.csv', index=False)
        dx.to_csv(out / 'diagnosis_definition_GSE287652.csv', index=False)
        key['pseudobulk_models'] = status.groupby('family').state.value_counts().unstack(fill_value=0).to_dict('index')
        key['studies_with_pb_results'] = sorted(pb.study.unique())
    (out / 'key_numbers.json').write_text(json.dumps(key, indent=2, default=str))
    print(json.dumps(key, indent=2, default=str))


if __name__ == '__main__':
    main()
