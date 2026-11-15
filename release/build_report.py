"""Build the two-page summary; the full paper is STRUCTURAL_RESULTS.md (PDF via build_paper.py)."""
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,Preformatted,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'shifted_kaprekar_summary.pdf'
fonts=Path('/usr/share/fonts/truetype/dejavu')
for name,file in [('Body','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf'),('Serif','DejaVuSerif.ttf'),('Mono','DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
INK=colors.HexColor('#18252e');TEAL=colors.HexColor('#126b70');MUTED=colors.HexColor('#52626c');PALE=colors.HexColor('#edf5f5')
body=ParagraphStyle('body',fontName='Body',fontSize=9.2,leading=13.2,textColor=INK,spaceAfter=7)
small=ParagraphStyle('small',parent=body,fontSize=8.1,leading=11.5,spaceAfter=5)
title=ParagraphStyle('title',fontName='Serif',fontSize=21,leading=25,textColor=INK,spaceAfter=10)
h=ParagraphStyle('head',fontName='Bold',fontSize=10.2,leading=14,textColor=TEAL,spaceBefore=9,spaceAfter=5)
code=ParagraphStyle('code',fontName='Mono',fontSize=8.2,leading=11.7,textColor=INK,spaceAfter=7)
story=[]
def para(text,style=body):story.append(Paragraph(text,style))
def heading(text):para(text,h)
def mono(text):story.append(Preformatted(text,code))
def table(rows,widths,mono_column=None):
    data=[]
    for i,row in enumerate(rows):
        cells=[]
        for j,v in enumerate(row):
            st=ParagraphStyle('cell',parent=small,fontName='Bold' if i==0 else ('Mono' if j==mono_column else 'Body'),fontSize=8.3,leading=11.6,spaceAfter=0)
            cells.append(Paragraph(str(v),st))
        data.append(cells)
    t=Table(data,colWidths=widths,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),PALE),('LINEABOVE',(0,0),(-1,0),0.8,TEAL),('LINEBELOW',(0,0),(-1,0),0.4,TEAL),('LINEBELOW',(0,-1),(-1,-1),0.6,TEAL),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7)]))
    story.extend([t,Spacer(1,7)])

para('Complete classification of decimal<br/>repdigit-shifted Kaprekar maps',title)
para('Nicholas Perry | Independent Researcher | ORCID 0009-0006-4412-4445 | 15 November 2026',small)
para('Retain leading zeros. Let D<sub>n</sub> and A<sub>n</sub> sort the n digits descending and ascending. Put R<sub>n</sub>=(10<super>n</super>-1)/9 and define')
mono('F[n,c](x) = (D[n](x) - A[n](x) + c*R[n]) mod 10^n.')
para('<b>Theorem.</b> For every n ≥ 5 and c ∈ {0,...,9}, every non-repdigit start reaches the same non-repdigit fixed point <b>if and only if</b> (n,c) is one of the three pairs below.')
table([['Width n','Shift c','Fixed attractor','Sharp steps'],[7,4,'3974085',22],[13,7,'7642097543088',27],[22,7,'7654332108776443220988',49]],[57,55,239,105],2)
para('The bounds are attained by 1000000, 1111110000000, and 7777777775000000000000, respectively. For n ≤ 4 the only universal pairs are the classical (3,0) and (4,0), with attractors 495 and 6174.')
heading('Why the proof ends after finitely many cases')
para('The paired differences of sorted digits give an exact quotient. Their ten multiplicities z<sub>0</sub>,...,z<sub>9</sub> sum to m=⌊n/2⌋. Column carries followed by pairing output digits define a map on these counts that is uniform in width. Every admissible count vector has a realizing input.')
para('Two distinct fixed count vectors lift to two distinct numeric fixed points. Explicit families therefore exclude universality at every sufficiently large width. For the last two admissible shifts, the cutoffs are:')
table([['Shift','Even widths','Odd widths','Period in m'],[4,'n ≥ 124','n ≥ 131',7],[7,'n ≥ 182','n ≥ 173',5]],[65,130,130,131])
para('Competing fixed families exclude shifts 0,2,3,5,6,8,9 at every n ≥ 5, so a universal shift must be 1, 4, or 7. A two-parameter odd-width family closes shift 1; a persistent seven-cycle handles its even widths. Below the tail cutoffs, <b>375 explicit negative parameter witnesses</b> close every remaining case, excluding exactly the three positives.')
heading('Positive cases and sharpness')
para('Complete graphs on 219, 5,004, and 167,959 nonzero quotient states have one fixed root and no competing cycle or escape to repdigits. Their maximum hitting depths are 21, 26, and 48. Exact factorization gives numeric bounds one larger, and the stated starts attain them. No extrapolation from sampled orbits is used.')

story.append(PageBreak())
para('The fixed-point families',title)
para('Coordinates below are paired-difference multiplicities, not the digits of the attractor. Set e=n mod 2 and m=⌊n/2⌋. All parameters are integers.')
heading('Shift 1: a two-parameter family')
mono('z = (a,2,0,0,b+3,2a-b,2,0,b,2)\nm = 3a+b+9,   e=1,   a>=0,   0<=b<=2a.')
para('With s<sub>j</sub>=z<sub>j</sub>+z<sub>9-j</sub>, the exact output digit histogram is (2,2s<sub>0</sub>-2,s<sub>1</sub>+1,s<sub>2</sub>,s<sub>3</sub>,s<sub>4</sub>,s<sub>4</sub>,s<sub>3</sub>,s<sub>2</sub>,s<sub>1</sub>). Pairing extremes returns z. Combined with three further fixed rays, this gives two fixed points at every odd n ≥ 25; literal pairs cover n=19,21,23, and cycles cover the smaller odd widths.')
heading('Shift 4: both parities')
mono('d = 2a-b+1+e\nz = (a,2,b,d,b,d,b,0,2a-1+e,2)\nm = 7a+b+5+3e,   a>=1,   1<=b<=2a+e.')
para('Exact column arithmetic and digit pairing fix every vector in this cone. The parameter change (a,b) → (a-1,b+7) preserves m and changes z. Residues modulo 7 give two valid choices for every m ≥ 62 when e=0 and m ≥ 65 when e=1.')
heading('Shift 7: both parities')
mono('q = b-2a+1-e,   v = 2a-1+e\nz = (a,q+1,b,4,v,q,b,2,b,2)\nm = 5b-a+10-e,   a>=1-e,   b>=max(1,2a-1+e).')
para('Pairing the exact output histogram gives z again. The change (a,b) → (a+5,b+1) preserves m and changes z. Residues modulo 5 give two fixed points at every m ≥ 91 for e=0 and m ≥ 86 for e=1. The detailed arithmetic, all remaining families and witnesses, and references are in the full paper.')
heading('Reproducible proof and independent audit')
para('The standalone Python checker embeds all required code and certificates. It verifies <b>114 unbounded fixed identities</b>, seven unbounded cycle edges, 375 finite negative cases, and every state in all three positive graphs. It requires only the standard library and passed from an unrelated directory.')
mono('python3 standalone_results_verifier.py')
para('A separate encoding uses cumulative digit-count interval intersections in place of greedy pairing. All <b>199 unbounded counterexample queries</b> returned UNSAT with Z3 4.13.3.0; any initial carry-boundary parameters are checked with ordinary integers. These checks are reproducible verification, not external peer review.')
heading('Scope and status')
para('The classification is complete for this decimal repdigit-shift map, modulo 10<super>n</super>, with n ≥ 5. Other bases, arbitrary shifts, and other overflow conventions remain outside the theorem. A short analytic account of the three exceptional small pairs remains desirable. <b>Novelty and priority are unconfirmed.</b> AI assistance was used in the research and preparation.')

def footer(canvas,doc):
    canvas.setStrokeColor(colors.HexColor('#c4cfd3'));canvas.line(48,38,564,38)
    canvas.setFont('Body',7.5);canvas.setFillColor(MUTED)
    canvas.drawString(48,25,'Perry | Repdigit-shifted Kaprekar maps | Exact computer-assisted classification')
    canvas.drawRightString(564,25,str(doc.page))

SimpleDocTemplate(str(OUT),pagesize=(612,792),leftMargin=48,rightMargin=48,topMargin=43,bottomMargin=51,
                  title='Complete classification of decimal repdigit-shifted Kaprekar maps',author='Nicholas Perry').build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
