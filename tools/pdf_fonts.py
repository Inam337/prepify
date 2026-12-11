"""Free-licence fonts for PDF generation (no Windows fonts).
Inter  - SIL OFL 1.1  (tools/fonts/Inter-OFL.txt)
DejaVu - free Bitstream Vera/DejaVu licence (tools/fonts/DejaVu-LICENSE.txt), used for math symbols Inter lacks."""
import os
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as _TT
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')
for n,f in (('A','Inter_400Regular'),('AB','Inter_700Bold'),('AI','Inter_400Regular_Italic'),('ABI','Inter_700Bold_Italic')):
    pdfmetrics.registerFont(TTFont(n,os.path.join(FD,f+'.ttf')))
pdfmetrics.registerFont(TTFont('SYM',os.path.join(FD,'DejaVuSans.ttf')))
pdfmetrics.registerFontFamily('A',normal='A',bold='AB',italic='AI',boldItalic='ABI')
BASE=set(_TT(os.path.join(FD,'Inter_400Regular.ttf')).getBestCmap()); SYMSET=set(_TT(os.path.join(FD,'DejaVuSans.ttf')).getBestCmap())
