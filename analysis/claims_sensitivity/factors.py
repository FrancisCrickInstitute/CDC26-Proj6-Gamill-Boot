"""Factor registry: candidate confounders and artefacts, and where each arm x pool records them.

Fixed on 13 November 2026 after the read-only inventory (01_inventory.py) and before any claim
result was computed. `columns` maps an object tag to the obs column holding the factor; a tag
that is absent means that arm did not record the factor.
"""
import re

TAGS = ['fable_nobig', 'fable_full', 'custom_nobig', 'custom_full', 'clawbio_nobig']
ARM = {'fable_nobig': 'best_practices', 'fable_full': 'best_practices', 'custom_nobig': 'custom',
       'custom_full': 'custom', 'clawbio_nobig': 'clawbio', 'clawbio_full': 'clawbio'}
POOL = {'fable_nobig': 'no_GSE263468', 'fable_full': 'full', 'custom_nobig': 'no_GSE263468',
        'custom_full': 'full', 'clawbio_nobig': 'no_GSE263468', 'clawbio_full': 'full'}

STUDY = {'fable_nobig': 'study', 'fable_full': 'study', 'custom_nobig': 'study', 'custom_full': 'study', 'clawbio_nobig': 'dataset'}
DONOR = {'fable_nobig': 'donor_id', 'fable_full': 'donor_id', 'custom_nobig': 'donor_id', 'custom_full': 'donor_id', 'clawbio_nobig': 'donor'}
SAMPLE = {'fable_nobig': 'sample', 'fable_full': 'sample_id', 'custom_nobig': 'sample_id', 'custom_full': 'sample_id', 'clawbio_nobig': 'sample'}
LABEL = {'fable_nobig': 'cell_type_coarse', 'fable_full': 'cell_type_coarse', 'custom_nobig': 'cell_type', 'custom_full': 'cell_type', 'clawbio_nobig': 'cell_type'}
AUTHOR_LABEL = {'fable_nobig': 'author_cell_type', 'fable_full': 'author_cell_type', 'custom_nobig': 'author_cell_type'}
# Flag marking the cells each run kept for downstream analysis; tags without one keep every cell.
KEEP = {'fable_full': 'keep_downstream', 'custom_nobig': 'qc_recommended_keep'}
# Runs that mark excluded cells with a class value instead of a flag: (column, value).
KEEP_EXCLUDE = {'custom_full': ('cell_class', 'Exclude (QC)')}
# Broader class used when the arm's label is finer than the shared vocabulary (neuron subclasses).
LABEL_FALLBACK = {'custom_full': 'cell_class', 'custom_nobig': 'cell_class'}

# (factor, family, level, kind, {tag: column})
FACTORS = [
    ('technology', 'technical', 'study', 'cat', {'fable_nobig': 'technology', 'fable_full': 'technology', 'custom_nobig': 'technology', 'custom_full': 'technology'}),
    ('chemistry', 'technical', 'sample', 'cat', {'fable_nobig': 'chemistry', 'custom_nobig': 'chemistry', 'custom_full': 'chemistry'}),
    ('quantification', 'technical', 'study', 'cat', {'fable_nobig': 'cellranger_version', 'fable_full': 'quantification'}),
    ('intron_counting', 'technical', 'study', 'cat', {'fable_nobig': 'intron_counting'}),
    ('sequencer', 'technical', 'study', 'cat', {'fable_nobig': 'sequencer', 'custom_nobig': 'seq_platform'}),
    ('enrichment_sorting', 'technical', 'sample', 'cat', {'fable_nobig': 'enrichment', 'fable_full': 'sort_fraction', 'custom_nobig': 'nuclei_enrichment', 'custom_full': 'sort_fraction'}),
    ('seq_batch', 'technical', 'sample', 'cat', {'fable_nobig': 'batch_within_study', 'fable_full': 'seq_batch', 'custom_nobig': 'batch', 'custom_full': 'seq_batch'}),
    ('pmi_hours', 'technical', 'donor', 'num', {'fable_nobig': 'pmi_hours', 'fable_full': 'pmi_hours', 'custom_nobig': 'pmi_h', 'custom_full': 'pmi_h'}),
    ('rin', 'technical', 'donor', 'num', {'fable_full': 'rin', 'custom_full': 'rin'}),
    ('brain_region', 'design', 'sample', 'cat', {'fable_nobig': 'tissue_region', 'fable_full': 'brain_region', 'custom_nobig': 'brain_region', 'custom_full': 'region', 'clawbio_nobig': 'region'}),
    ('brain_region_broad', 'design', 'sample', 'cat', {'fable_nobig': 'region_group', 'fable_full': 'brain_region_broad', 'custom_nobig': 'brain_region_broad', 'custom_full': 'region_broad'}),
    ('donor_pooled', 'design', 'donor', 'cat', {'fable_nobig': 'donor_pooled', 'custom_nobig': 'donor_pooled', 'custom_full': 'donor_pooled'}),
    ('sex', 'design', 'donor', 'cat', {'fable_nobig': 'sex', 'fable_full': 'sex', 'custom_nobig': 'sex', 'custom_full': 'sex', 'clawbio_nobig': 'sex'}),
    ('age', 'design', 'donor', 'num', {'fable_nobig': 'age_at_death', 'fable_full': 'age', 'custom_nobig': 'age', 'custom_full': 'age', 'clawbio_nobig': 'age'}),
    ('race', 'design', 'donor', 'cat', {'fable_full': 'self_reported_race', 'custom_full': 'race'}),
    ('apoe', 'biological', 'donor', 'cat', {'fable_nobig': 'apoe_genotype', 'fable_full': 'apoe', 'custom_nobig': 'apoe_genotype', 'custom_full': 'apoe'}),
    ('trem2', 'biological', 'donor', 'cat', {'fable_nobig': 'trem2_genotype', 'fable_full': 'trem2', 'custom_nobig': 'trem2_genotype', 'custom_full': 'trem2'}),
    ('diagnosis', 'biological', 'donor', 'cat', {'fable_nobig': 'diagnosis', 'fable_full': 'diagnosis', 'custom_nobig': 'diagnosis', 'custom_full': 'diagnosis', 'clawbio_nobig': 'diagnosis_harmonised'}),
    ('diagnosis_original', 'biological', 'donor', 'cat', {'fable_nobig': 'diagnosis_original', 'fable_full': 'diagnosis_original', 'custom_nobig': 'diagnosis_original', 'custom_full': 'diagnosis_orig', 'clawbio_nobig': 'diagnosis'}),
    ('disease_group', 'biological', 'donor', 'cat', {'fable_nobig': 'ad_pathology_stage', 'fable_full': 'disease_group', 'custom_nobig': 'ad_stage', 'custom_full': 'disease_category'}),
    ('amyloid_status', 'biological', 'donor', 'cat', {'fable_nobig': 'amyloid_tau_status', 'fable_full': 'amyloid_status', 'custom_nobig': 'amyloid_status'}),
    ('braak', 'biological', 'donor', 'cat', {'fable_nobig': 'braak_stage', 'fable_full': 'braak_stage', 'custom_nobig': 'braak_stage', 'custom_full': 'braak_stage'}),
    ('cerad', 'biological', 'donor', 'cat', {'fable_nobig': 'cerad', 'fable_full': 'cerad', 'custom_nobig': 'cerad_score', 'custom_full': 'cerad'}),
    ('thal', 'biological', 'donor', 'cat', {'fable_nobig': 'thal_phase', 'fable_full': 'thal_phase', 'custom_nobig': 'thal_phase', 'custom_full': 'thal'}),
    ('cognitive_status', 'biological', 'donor', 'cat', {'fable_nobig': 'cognitive_status'}),
]

# Cell-level quality metrics, summarised per donor as artefact covariates.
QC = {
    'pct_counts_mt': {t: 'pct_counts_mt' for t in TAGS},
    'pct_counts_ribo': {'fable_nobig': 'pct_counts_ribo', 'fable_full': 'pct_counts_ribo', 'custom_nobig': 'pct_counts_ribo', 'custom_full': 'pct_counts_ribo'},
    'total_counts': {t: 'total_counts' for t in TAGS},
    'n_genes_by_counts': {t: 'n_genes_by_counts' for t in TAGS},
    'doublet_score': {'fable_nobig': 'scDblFinder_score', 'fable_full': 'doublet_score', 'custom_nobig': 'doublet_score', 'custom_full': 'doublet_score', 'clawbio_nobig': 'doublet_score'},
    'ambient_contamination': {'fable_nobig': 'decontX_contamination'},
    'stress_ieg_score': {'custom_nobig': 'score_Stress/IEG', 'custom_full': 'score_Stress_IEG'},
}

MISSING = {'', 'nan', 'na', 'none', 'unknown', 'not stated', 'not reported', 'n/a', '<na>'}


def clean(value):
    """Normalise one metadata value for comparison; None when missing."""
    if value is None:
        return None
    text = str(value).strip()
    if text.lower() in MISSING:
        return None
    try:
        number = float(text)
        return str(int(number)) if number == int(number) else f'{number:.4g}'
    except ValueError:
        pass
    low = text.lower()
    return {'female': 'F', 'f': 'F', 'male': 'M', 'm': 'M', 'true': 'True', 'false': 'False'}.get(low, text)


def harmonise_label(label):
    """Map each arm's coarse cell-type label onto one shared vocabulary."""
    if label is None:
        return 'Unlabelled'
    low = str(label).lower()
    if low in MISSING:
        return 'Unlabelled'
    if 'opc' in low or 'precursor' in low:
        return 'OPC'
    if 'oligo' in low:
        return 'Oligodendrocyte'
    if 'astro' in low:
        return 'Astrocyte'
    if re.search(r'micro|pvm|macroph|myeloid', low):
        return 'Microglia/PVM'
    if 'exc' in low or 'glutamat' in low:
        return 'Excitatory neuron'
    if 'inh' in low or 'gaba' in low:
        return 'Inhibitory neuron'
    if 'endo' in low:
        return 'Endothelial'
    if re.search(r'peri|smc|mural|smooth', low):
        return 'Mural cell'
    if re.search(r't[ _/]?nk|t cell|lymph|nk cell', low):
        return 'T/NK cell'
    if 'fibro' in low or 'vlmc' in low:
        return 'Fibroblast'
    if 'epend' in low or 'choroid' in low:
        return 'Ependymal'
    if 'neuron' in low:
        return 'Neuron (unresolved)'
    return 'Other'


def cell_key(tag, study, index):
    """Shared cell identifier `GSE:barcode` from each arm's own obs index convention."""
    study = str(study)
    index = str(index)
    for sep in (':', '|', '_'):
        if index.startswith(study + sep):
            return study + ':' + index[len(study) + 1:]
    return study + ':' + index
