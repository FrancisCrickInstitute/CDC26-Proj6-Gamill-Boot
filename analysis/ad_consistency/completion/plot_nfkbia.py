"""Plot the registered NFKBIA claim and its study sensitivity."""
from pathlib import Path
import csv
import hashlib
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.transforms import blended_transform_factory

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'results/all_joint_effects.csv'
OUT = ROOT / 'results/nfkbia_focus'
OUT.mkdir(exist_ok=True)
with SOURCE.open() as handle:
    data = [r for r in csv.DictReader(handle) if r['claim_id'] == 'grubman2019_C03']

spec = [
    ('all_AD_related', 'all', 'All AD-related cases'),
    ('primary_AD', 'all', 'Clinical AD only'),
    ('all_AD_related', 'omit:GSE243292', 'Without GSE243292'),
    ('all_AD_related', 'omit:GSE284141', 'Without GSE284141'),
    ('all_AD_related', 'omit:GSE287652', 'Without GSE287652'),
    ('all_AD_related', 'omit:GSE303823', 'Without GSE303823'),
    ('all_AD_related', 'omit:GSE327289', 'Without GSE327289 (Estrella)'),
]
rows = []
for scenario, variant, label in spec:
    matches = [r for r in data if r['scenario'] == scenario and r['variant'] == variant]
    assert len(matches) == 1, (scenario, variant)
    rows.append(dict(matches[0], label=label))
with (OUT / 'plotted_estimates.csv').open('w') as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                     'pdf.fonttype': 42, 'svg.fonttype': 'none'})
fig = plt.figure(figsize=(12.8, 8.2), facecolor='white')
ax = fig.add_axes([.335, .255, .375, .49])
ink, green, gray = '#172C3C', '#087E80', '#7B8790'
ys = [7, 6, 4.5, 3.5, 2.5, 1.5, .5]
ax.axhspan(6.55, 7.45, color='#E9F5F3', zorder=0)
ax.axvline(0, color='#929DA5', ls=(0, (3, 3)), lw=1)
trans = blended_transform_factory(ax.transAxes, ax.transData)
for r, y in zip(rows, ys):
    effect, lo, hi, fdr = (float(r[k]) for k in ['logFC', 'CI_low', 'CI_high', 'FDR'])
    color = green if fdr < .05 else gray
    ax.errorbar(effect, y, xerr=[[effect-lo], [hi-effect]], fmt='o',
                ms=8, capsize=4, color=color, lw=2, zorder=3)
    ax.text(-.045, y, r['label'], transform=trans, ha='right', va='center',
            color=ink, weight='bold' if y == 7 else 'normal')
    ax.text(1.07, y, f"{int(r['k'])}", transform=trans, ha='center', va='center', color=ink)
    ax.text(1.35, y, f'{fdr:.5f}' if r['scenario'] == 'primary_AD' else f'{fdr:.3f}',
            transform=trans, ha='center', va='center', color=color,
            weight='bold' if fdr < .05 else 'normal')
ax.text(-.045, 5.25, 'REMOVE ONE STUDY AT A TIME', transform=trans,
        ha='right', va='center', fontsize=9, weight='bold', color=gray)
for xpos, label in [(1.07, 'Studies'), (1.35, 'FDR')]:
    ax.text(xpos, 7.85, label, transform=trans, ha='center', fontsize=10, weight='bold', color=ink)
ax.set(xlim=(-.15, 1.3), ylim=(-.15, 8), yticks=[], xticks=[0, .4, .8, 1.2])
ax.set_xlabel('Log₂ fold change versus control\nPoints: estimates · bars: 95% confidence intervals',
              labelpad=12, color=ink)
ax.tick_params(axis='x', colors=ink)
ax.grid(axis='x', color='#E6EBEE', lw=.7)
for spine in ['top', 'left', 'right']:
    ax.spines[spine].set_visible(False)
ax.spines['bottom'].set_color('#C6D0D6')
fig.text(.055, .925, 'NFKBIA increases in broad endothelial cells',
         fontsize=23, weight='bold', color=ink)
fig.text(.055, .883, 'One of 26 registered claims passes FDR in the expanded study-adjusted model',
         fontsize=12, color=gray)
fig.text(.055, .815, '+0.704 log₂ fold change  •  1.63× expression  •  FDR 0.014',
         fontsize=16, color=green, weight='bold')
fig.text(.055, .136, 'The direction stays positive, but FDR support is lost when Estrella is removed.',
         fontsize=12, weight='bold', color=ink)
fig.text(.055, .061,
         'Expanded cases: AD, early-onset AD, Down syndrome-associated AD and preclinical AD neuropathology.\n'
         'Donor/pool limma-voom models adjust for study–region. FDR uses all tested genes within each model.\n'
         'Teal: FDR < 0.05; grey: FDR ≥ 0.05. Exploratory association; independent replication is not established.',
         fontsize=9.5, color=gray, linespacing=1.5)
for ext in ['png', 'pdf', 'svg']:
    fig.savefig(OUT / f'nfkbia_endothelial.{ext}', dpi=220)
(OUT / 'provenance.json').write_text(json.dumps({
    'source': str(SOURCE.relative_to(ROOT)),
    'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'claim_id': 'grubman2019_C03', 'script': Path(__file__).name,
    'note': 'Existing estimates only; no models refitted.'
}, indent=2) + '\n')
print(OUT / 'nfkbia_endothelial.png')
