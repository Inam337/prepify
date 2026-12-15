"""Chemistry-9 chapter MCQs. Usage: python tools/mk_chem_mcq.py 1
Reads docs/chem/chem_chNN_src.py (list S of (q, correct, [3 distractors], src, why)), balances answer
positions, writes docs/chem/chem_chNN.json, _mcqs.md, _import.txt, _forms_import.docx"""
import json, sys, random, importlib.util
from collections import Counter
from docx import Document

n = int(sys.argv[1])
base = 'docs/chem/chem_ch%02d' % n
spec = importlib.util.spec_from_file_location('s', base + '_src.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
S = m.S
N = len(S)
assert N == 20, N
rnd = random.Random(1900 + n)
while True:
    pos = [i % 4 for i in range(N)]
    rnd.shuffle(pos)
    if all(len(set(pos[i:i + 3])) > 1 for i in range(N - 2)):
        break
qs = []
for (q, c, d, src, why), p in zip(S, pos):
    o = list(d)
    o.insert(p, c)
    assert len(o) == 4 and len(set(o)) == 4, q
    qs.append(dict(q=q, o=o, a=p, src=src, why=why))
json.dump(dict(chapter=n, title=m.TITLE, questions=qs), open(base + '.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
L = 'ABCD'
with open(base + '_mcqs.md', 'w', encoding='utf-8') as f:
    f.write('# Chemistry 9 Chapter %d: %s - MCQs (20)\n\n' % (n, m.TITLE))
    for i, q in enumerate(qs, 1):
        f.write('**Q%d.** %s\n\n' % (i, q['q']))
        for j, o in enumerate(q['o']):
            f.write('- %s) %s\n' % (L[j], o))
        f.write('\n')
    f.write('---\n## Answer key\n\n| Q | Ans | Source | Why |\n|---|---|---|---|\n')
    for i, q in enumerate(qs, 1):
        f.write('| %d | %s | %s | %s |\n' % (i, L[q['a']], q['src'], q['why']))
with open(base + '_import.txt', 'w', encoding='utf-8') as f:
    for i, q in enumerate(qs, 1):
        f.write('%d. %s\n' % (i, q['q']))
        for j, o in enumerate(q['o']):
            f.write('%s. %s\n' % (L[j], o))
        f.write('Answer: %s\n\n' % L[q['a']])
doc = Document()
# no heading: Forms merges it into Q1; the form title is set by hand
for i, q in enumerate(qs, 1):
    for s in ['%d. %s' % (i, q['q'])] + ['%s) %s' % (L[j].lower(), o) for j, o in enumerate(q['o'])]:
        doc.add_paragraph(s).paragraph_format.keep_with_next = True
    doc.add_paragraph('Answer: %s' % L[q['a']].lower())
doc.save(base + '_forms_import.docx')
print(Counter(L[q['a']] for q in qs))
