"""Shared colours and typography for the final AD figures."""
import matplotlib as mpl
INK='#24364A'
COLORS={'supported_nominal':'#43836A','direction_only':'#6488AB','opposite_nominal':'#B75858','opposite_uncertain':'#C19B54','not_testable':'#A18B72','no_direction':'#B6BEC6'}
def apply():
 mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'svg.fonttype':'none','pdf.fonttype':42,'savefig.transparent':True})
