"""English Class 9 model papers (Morning / Evening): 75 marks = objective 19 MCQs + subjective 56.
Usage: python tools/mk_eng_model.py
Subjective pattern (56): Q.2 short Qs units 1-4 (5 of 8 x2 =10) | Q.3 short Qs units 6,7,9,11 (5 of 8 x2 =10) | Q.4 translation Urdu->English (10 of 12 =10)
 | Q.5 change the voice (5 of 8 =5) | Q.6 letter / application (8) | Q.7 story from outline + moral (8) | Q.8 passage comprehension (5 x1 =5)
Grammar/composition parts follow the PCTB 'English Grammar & Composition IX-X' book (see docs/books/grammar-ocr)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mk_maths as mm
from mk_maths import *
import mk_subjective as ms
import mk_physics_model_papers as pm
from mk_model_papers import head, GR
import eng_book_writing as W
import eng_book_grammar as G
import mk_model_other as mo
ROOT = ms.ROOT; DOCS = ROOT + '/docs/eng/'; OUTD = ROOT + '/assets/papers/9-english/'
ms.SUBJ_TITLE = 'ENGLISH  (CLASS 9th)'
UNITS_MCQ = {1: 3, 2: 2, 3: 2, 4: 2, 6: 2, 7: 2, 9: 3, 11: 3}   # 19
Q2_UNITS = [1, 2, 3, 4]; Q3_UNITS = [6, 7, 9, 11]
ROM8 = 'i ii iii iv v vi vii viii ix x xi xii'.split()

# two unseen-style passages from the book's Ch.8 exercises (not used in the skill tests)
PASS = {
 'morning': dict(title='The Monkey and the Vessel', q=1, text="There lived a monkey in a forest. One day he was going about in search of food as he was very hungry. At last he entered the house of a farmer. There was nobody in the house. The monkey found a hard vessel with a narrow opening. He put his hand into it. It had grains in it. He took a handful of these and tried to pull his hand out but he could not do so with his closed fist. After some time the owner of the house came up. His dog was also with him. The dog fell upon the monkey and tore him to pieces. Thus, the monkey met his fate due to his greed.",
   qa=[("Where did the monkey live?", "The monkey lived in a forest."), ("Why did he enter the house of a farmer?", "He entered it in search of food as he was very hungry."),
       ("What was in the vessel?", "There were grains in the vessel."), ("Why could he not pull his hand out of the vessel?", "He could not pull his hand out with his closed fist full of grains."),
       ("How did the monkey meet his fate?", "The farmer's dog fell upon him and tore him to pieces; he met his fate due to his greed.")]),
 'evening': dict(title='The Servant and the Medicine', q=1, text="There was once a man whose doctor gave him medicine which was quite black. His servant, who was illiterate, made a mistake and poured out a dose of ink in place of the drug. He gave it to his master who drank it. After the patient had taken the dose of ink, the servant somehow realised his mistake. He ran back to his master and said, \"Sir, I have given you a dose of ink instead of the medicine as both were equally black. What should be done now?\" The master replied softly, \"Now give me a piece of blotting paper to swallow.\"",
   qa=[("What was the colour of the medicine?", "The medicine was black."), ("What did the servant give his master?", "He gave him a dose of ink instead of the medicine."),
       ("When did the servant come to know of his mistake?", "He realised it after the master had drunk the ink."),
       ("What did the servant do then?", "He ran back to his master and told him about the mistake."), ("What did the master say to his servant?", "He said softly, \"Now give me a piece of blotting paper to swallow.\"")]),
}
def load_q(n): return json.load(open(DOCS + 'eng_u%02d.json' % n, encoding='utf-8'))['questions']
def load_s(n): return json.load(open(DOCS + 'subj/u%02d.json' % n, encoding='utf-8'))

def pick(session):
    ev = session == 'evening'; mq = []
    for n, k in UNITS_MCQ.items():
        q = load_q(n)
        for j in range(k):
            i = (n * 3 + 4 * j) % 9 + (9 if ev else 0); x = dict(q[i]); x['ch'] = n; mq.append(x)
    sq = []
    for qn, units in (('Q.2', Q2_UNITS), ('Q.3', Q3_UNITS)):
        grp = []
        for n in units:
            s = load_s(n)['short']
            for j in range(2):
                x = dict(s[(2 if ev else 0) + j]); x['ch'] = n; grp.append(x)
        sq.append((qn, grp))
    off = 2 if ev else 0
    tr = [G.TRANS[(5 * k + off) % len(G.TRANS)] for k in range(12)]
    vo = [G.VOICE[8 + (8 if ev else 0) + k] for k in range(8)]
    lt = (W.LETTERS[4], W.LETTERS_EXTRA[1]) if ev else (W.LETTERS[0], W.LETTERS[3])
    st = (W.STORIES[3], W.STORIES[6]) if ev else (W.STORIES[0], W.STORIES[4])
    return mq, sq, tr, vo, lt, st, PASS[session]

def objective(session, mq, key):
    pm.OUT = OUTD
    src = __import__('inspect').getsource(pm.objective).replace("'Physics Class 9 – Model Paper (%s)'%session.title()", "'English Class 9 – Model Paper (%s)'%session.title()").replace("'15 Minutes'", "'20 Minutes'")
    g = dict(pm.__dict__); exec(src, g); g['objective'](session, mq, key)

def subjective(session, sq, tr, vo, lt, st, ps, key):
    ttl = 'English Class 9 – Model Paper (%s)' % session.title()
    S = head(session, '2 Hours 10 Minutes', '56', 'Marking Scheme' if key else 'Subjective · Paper')
    if not key: S += id_box() + [Paragraph('<b>Instructions:</b> Write your answers on the answer-book. Attempt the questions as directed. Marks are shown against each question.', pm.NOTE9), Spacer(1, 6)]
    # Q2, Q3 short questions
    S += [bar('Subjective Type – Part I (Short Questions)', '2 × 10 = 20'), Spacer(1, 5)]
    for qn, grp in sq:
        S += [Paragraph('<b>%s</b>&nbsp;&nbsp;Write short answers to any <b>five (05)</b> of the following eight questions:&nbsp;&nbsp;<b>[5 × 2 = 10]</b>' % qn, QS), Spacer(1, 3)]
        for i, q in enumerate(grp, 1):
            b = [Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s' % (ROM8[i - 1], fx(q['q'])), QS)]
            if key: b += [Paragraph('<b>Ans.</b> ' + fx(q['a']).replace('\n', '<br/>'), ANS), GR('[Unit %d]' % q['ch'])]
            b.append(Spacer(1, 5)); S.append(KeepTogether(b))
        S.append(Spacer(1, 5))
    # Q4 translation
    S += [bar('Subjective Type – Part II (Grammar and Composition)', '36'), Spacer(1, 5)]
    S += [Paragraph('<b>Q.4</b>&nbsp;&nbsp;Translate any <b>ten (10)</b> of the following sentences into English:&nbsp;&nbsp;<b>[10 × 1 = 10]</b>', QS), Spacer(1, 3)]
    for i, t in enumerate(tr, 1):
        if key: b = [Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s' % (ROM8[i - 1], fx(t['a'])), QS), Spacer(1, 2)]
        else:
            tb = Table([[Paragraph('<b>(%s)</b>' % ROM8[i - 1], QS), ms.urdu_lines(t['q'], W_ - 2 * M_ - 14 * mm_, ms.URD.fontSize)]], colWidths=[14 * mm_, W_ - 2 * M_ - 14 * mm_])
            tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0)])); b = [tb, Spacer(1, 2)]
        S.append(KeepTogether(b))
    S.append(Spacer(1, 5))
    # Q5 voice
    S += [Paragraph('<b>Q.5</b>&nbsp;&nbsp;Change the voice of any <b>five (05)</b> of the following sentences:&nbsp;&nbsp;<b>[5 × 1 = 5]</b>', QS), Spacer(1, 3)]
    for i, v in enumerate(vo, 1):
        b = [Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s' % (ROM8[i - 1], fx(v['q'])), QS)]
        if key: b += [Paragraph('<b>Ans.</b> ' + fx(v['a']), ANS)]
        b.append(Spacer(1, 2)); S.append(KeepTogether(b))
    S.append(Spacer(1, 5))
    # Q6 letter, Q7 story
    for qn, ttl2, pair, mk in (('Q.6', 'Write a letter / application on <b>any one</b> of the following:', lt, 'Letter / Application'), ('Q.7', 'Develop <b>any one</b> of the following outlines into a story and write its moral:', st, 'Story')):
        S += [Paragraph('<b>%s</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[8]</b>' % (qn, ttl2), QS), Spacer(1, 3)]
        for i, p in enumerate(pair):
            if i: S += [Paragraph('<b>(OR)</b>', P('or', fontName='AB', fontSize=10, alignment=TA_CENTER, textColor=NAVY)), Spacer(1, 2)]
            b = [Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s' % ('ab'[i], fx(p['q'])), QS)]
            if key: b += [Paragraph('<b>Model answer.</b>', ANS)] + [Paragraph(fx(l), ANS) if l.strip() else Spacer(1, 4) for l in p['a'].split('\n')]
            b.append(Spacer(1, 6 if key else 14)); S.append(KeepTogether(b) if not key else b[0]); S += b[1:] if key else []
        S.append(Spacer(1, 4))
    # Q8 passage
    S += [Paragraph('<b>Q.8</b>&nbsp;&nbsp;Read the passage carefully and answer the questions at the end:&nbsp;&nbsp;<b>[5 × 1 = 5]</b>', QS), Spacer(1, 3),
          Paragraph('<b>%s</b>' % fx(ps['title']), P('pt2', fontName='AB', fontSize=10.5, leading=13, alignment=TA_CENTER)), Paragraph(fx(ps['text']), ParagraphStyle('pp', parent=Q, leftIndent=12, rightIndent=12, alignment=4)), Spacer(1, 4)]
    for i, (q, a) in enumerate(ps['qa'], 1):
        b = [Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s' % (ROM8[i - 1], fx(q)), QS)]
        if key: b.append(Paragraph('<b>Ans.</b> ' + fx(a), ANS))
        S.append(KeepTogether(b + [Spacer(1, 2)]))
    S += [Spacer(1, 6), Paragraph('<b>Good Luck!</b>', P('e', fontSize=9, alignment=TA_CENTER, textColor=GREY))]
    build(OUTD + 'model-%s-subjective%s.pdf' % (session, '-key' if key else ''), ttl, 'Marking Scheme · Teacher copy' if key else 'Subjective · Paper', S, 'Marking Scheme · Teacher copy' if key else 'Subjective Paper')

from mk_subjective import W as W_, M as M_
from reportlab.lib.units import mm as mm_
if __name__ == '__main__':
    import pymupdf
    for session in ('morning', 'evening'):
        mq, sq, tr, vo, lt, st, ps = pick(session)
        assert len(mq) == 19 and all(len(g) == 8 for _, g in sq) and len(tr) == 12 and len(vo) == 8
        for key in (False, True): objective(session, mq, key); subjective(session, sq, tr, vo, lt, st, ps, key)
        print(session, {f: len(pymupdf.open(OUTD + 'model-%s-%s.pdf' % (session, f))) for f in ('objective', 'objective-key', 'subjective', 'subjective-key')})
