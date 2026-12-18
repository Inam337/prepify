"""English glossary (last item of the English resources): idiomatic comparisons, collective nouns, sound words, commonly misspelled words.
Source: PCTB 'English Grammar & Composition IX-X', Ch.1 Vocabulary, section K and L (OCR: docs/books/grammar-ocr).  Usage: python tools/mk_eng_glossary.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mk_subjective as ms
from mk_subjective import *
import eng_book_grammar as G
ms.SUBJ_TITLE = 'ENGLISH  (CLASS 9th)'
def uniq(rows): 
    seen = set(); out = []
    for r in sorted(rows, key=lambda x: x[0].lower()):
        if r[0] + r[1] not in seen: seen.add(r[0] + r[1]); out.append(r)
    return out
def table(rows, head, widths):
    H = ParagraphStyle('gh', fontName='AB', fontSize=9.5, textColor=colors.white)
    C = ParagraphStyle('gc', fontName='A', fontSize=10, leading=13)
    data = [[Paragraph(h, H) for h in head]] + [[Paragraph(fx(c), C) for c in r] for r in rows]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), NAVY), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#faf5f3')]), ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#d9c8c2')),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    return t
S = [Paragraph('<b>English Glossary – Idioms, Expressive Words and Spellings</b>', P('t', fontSize=13, leading=17, textColor=NAVY, alignment=TA_CENTER)), Spacer(1, 3),
     Paragraph('Source: PCTB <i>English Grammar and Composition IX–X</i>, Chapter 1 (Vocabulary), sections K and L. Learn these lists, then attempt the Idioms tests.', NOTE), Spacer(1, 8)]
cmp_ = uniq([('as %s as' % a, b) for a, b in G.COMPARE])
S += [bar('A.  Idiomatic Comparisons', '%d items' % len(cmp_)), Spacer(1, 4), table(cmp_, ['Expression', 'Completed with'], [80, 100]), Spacer(1, 10)]
col_ = uniq([('a %s of' % a, b) for a, b in G.COLLECT])
S += [bar('B.  Collective Nouns', '%d items' % len(col_)), Spacer(1, 4), table(col_, ['Collective noun', 'Used with'], [70, 110]), Spacer(1, 10)]
snd_ = uniq([(a, b) for a, b in G.SOUNDS])
S += [bar('C.  Words Indicative of Sounds', '%d items' % len(snd_)), Spacer(1, 4), table(snd_, ['Animal / thing', 'Sound'], [90, 90]), Spacer(1, 10)]
sp = sorted(G.SPELL, key=str.lower); rows = [[sp[i + j] if i + j < len(sp) else '' for j in range(0, 4 * 10, 10)] for i in range(10)]
S += [bar('D.  Words often Mis-spelled', '%d words' % len(sp)), Spacer(1, 4), table(rows, ['', '', '', ''], [45, 45, 45, 45])]
build(ROOT + '/assets/papers/9-english/glossary.pdf', 'English Glossary', 'Glossary', S, 'Glossary')
import pymupdf; print('glossary pages', len(pymupdf.open(ROOT + '/assets/papers/9-english/glossary.pdf')))
