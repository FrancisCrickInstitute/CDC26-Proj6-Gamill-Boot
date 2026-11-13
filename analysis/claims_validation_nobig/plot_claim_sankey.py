"""Plot registered claim flow across input layers; never substitute historical results."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAYERS = [('original', 'Original paper data'),
          ('retained', 'Integrated: same study'),
          ('pooled', 'Integrated: pooled')]
PAPERS = [('nguyen2020', 'Nguyen 2020'), ('grubman2019', 'Grubman 2019'),
          ('chia2025', 'Chia 2025'), ('rodriguez2025', 'Rodriguez 2025'),
          ('farrell2025', 'Farrell 2025'), ('estrella2026', 'Estrella 2026')]
COLORS = {'pending': '#597C9B', 'method_limitation': '#BE8B48'}
LABELS = {'pending': 'Awaiting validation', 'method_limitation': 'Method limitation'}


def build_statuses():
    with (ROOT/'claims.csv').open() as handle:
        claims = list(csv.DictReader(handle))
    rows = []
    for claim in claims:
        config = json.loads((ROOT/'papers'/f"{claim['paper']}.json").read_text())
        status = 'method_limitation' if config['primary_method'] is None else 'pending'
        for layer, _ in LAYERS:
            rows.append({'claim_id': claim['claim_id'], 'paper': claim['paper'],
                         'study': claim['study'], 'layer': layer, 'status': status,
                         'evidence': 'pre-run configuration; not a computed verdict',
                         'reason': config['primary_unavailable_reason'] or 'No verified production result'})
    assert len(rows) == 177 and len({r['claim_id'] for r in rows}) == 59
    return claims, rows


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.path import Path as PlotPath
    from matplotlib.patches import PathPatch, Rectangle

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT/'figures')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    claims, rows = build_statuses()
    with (args.out/'claim_layer_status.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    statuses = {r['claim_id']: r['status'] for r in rows}
    counts = {status: sum(statuses[c['claim_id']] == status for c in claims)
              for status in COLORS}
    fig, ax = plt.subplots(figsize=(17, 9), facecolor='#FAFBFD')
    ax.set_facecolor('#FAFBFD')
    fig.subplots_adjust(left=.035, right=.97, top=.82, bottom=.21)
    ax.set_xlim(-.05, 12.1)
    ax.set_ylim(-1, 74)
    ax.axis('off')
    xs = [2.0, 4.9, 7.8, 10.7]
    width = .16
    nodes = {}
    top = 68
    palette = ['#547F9F', '#748DAA', '#608F95', '#7C83A3', '#B48B5C', '#CA9F6A']
    for (paper, label), color in zip(PAPERS, palette):
        count = sum(c['paper'] == paper for c in claims)
        nodes[(0, paper)] = (top-count, top, color)
        ax.text(xs[0]-.13, top-count/2, f'{label}  ·  {count}', ha='right', va='center',
                fontsize=12, color='#24364A')
        top -= count + 1.6
    # Equal claim widths in every column. Gaps carry no claim count.
    for column in range(1, 4):
        top = 68
        for status in COLORS:
            count = counts[status]
            nodes[(column, status)] = (top-count, top, COLORS[status])
            ax.text(xs[column]+.32, top-1.8, f'{LABELS[status]}\n{count} claims',
                    ha='left', va='top', fontsize=11, color='#24364A', linespacing=1.5,
                    bbox=dict(facecolor='#FAFBFD', edgecolor='none', alpha=.93, pad=3))
            top -= count + 6
    incoming = {(column, status): nodes[(column, status)][1]
                for column in range(1, 4) for status in COLORS}

    def ribbon(x0, x1, sy, ty, count, color):
        bend = (x1-x0)*.45
        verts = [(x0, sy), (x0+bend, sy), (x1-bend, ty), (x1, ty),
                 (x1, ty-count), (x1-bend, ty-count), (x0+bend, sy-count),
                 (x0, sy-count), (x0, sy)]
        codes = [PlotPath.MOVETO, PlotPath.CURVE4, PlotPath.CURVE4, PlotPath.CURVE4,
                 PlotPath.LINETO, PlotPath.CURVE4, PlotPath.CURVE4, PlotPath.CURVE4,
                 PlotPath.CLOSEPOLY]
        ax.add_patch(PathPatch(PlotPath(verts, codes), facecolor=color, alpha=.18,
                               edgecolor='none', zorder=1))

    for paper, _ in PAPERS:
        bottom, top, color = nodes[(0, paper)]
        status = next(statuses[c['claim_id']] for c in claims if c['paper'] == paper)
        count = top-bottom
        ribbon(xs[0]+width, xs[1], top, incoming[(1, status)], count, color)
        incoming[(1, status)] -= count
    for column in [1, 2]:
        for status in COLORS:
            bottom, top, color = nodes[(column, status)]
            ribbon(xs[column]+width, xs[column+1], top,
                   nodes[(column+1, status)][1], top-bottom, color)
    for (column, _), (bottom, top, color) in nodes.items():
        ax.add_patch(Rectangle((xs[column], bottom), width, top-bottom,
                               facecolor=color, edgecolor='none', zorder=3))
    for column, title in enumerate(['Registered claims']+[name for _, name in LAYERS]):
        ax.text(xs[column], 72.5, title, fontsize=13, weight='bold', ha='center', color='#24364A')
    fig.text(.04, .94, 'Claim validation across data layers', fontsize=25,
             weight='bold', color='#1B2B3D')
    fig.text(.04, .895, '59 candidate claims · 6 papers · GSE263468 excluded',
             fontsize=14, color='#526375')
    fig.text(.04, .145, 'PRE-RUN STATUS — no reproduction outcomes are shown',
             fontsize=13, weight='bold', color='#8B5C29')
    fig.text(.04, .105, 'Method limitations: Farrell, 5 claims (exact subtypes unavailable); '
             'Estrella, 14 claims (published fixed-donor model confounds diagnosis).',
             fontsize=11, color='#526375')
    fig.text(.04, .035, 'Ribbon width = number of claims. The same claims recur across layers; '
             'they are not 177 independent claims.\nPooled tests require matching labels and regions '
             'and do not establish agreement across studies.', fontsize=11,
             color='#526375', linespacing=1.6)
    for extension in ['png', 'svg', 'pdf']:
        fig.savefig(args.out/f'claim_layers_sankey.{extension}', dpi=180, facecolor=fig.get_facecolor())
    svg = args.out/'claim_layers_sankey.svg'
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
    plt.close(fig)
    print(f'Saved Sankey and 177 claim-layer status rows to {args.out}')


if __name__ == '__main__':
    main()
