# Regenerate md key, Forms import txt and docx for the Physics chapters touched by the ALP clean-up
import json,sys
from docx import Document
for n in [int(a) for a in sys.argv[1:]]:
    d=json.load(open('docs/mcqs/ch%02d.json'%n,encoding='utf-8')); qs=d['questions']; t=d['title']
    assert len(qs)==40
    with open('docs/mcqs/ch%02d_mcqs.md'%n,'w',encoding='utf-8') as f:
        f.write('# Chapter %d: %s - MCQs (40)\n\n'%(n,t))
        for i,q in enumerate(qs,1):
            f.write('**Q%d.** %s\n\n'%(i,q['q']))
            for j,o in enumerate(q['o']): f.write('- %s) %s\n'%('ABCD'[j],o))
            f.write('\n')
        f.write('---\n## Answer key (do not share before the test)\n\n| Q | Ans | Source | Why |\n|---|---|---|---|\n')
        for i,q in enumerate(qs,1): f.write('| %d | %s | %s | %s |\n'%(i,'ABCD'[q['a']],q['src'],q['why']))
    with open('docs/mcqs/ch%02d_import.txt'%n,'w',encoding='utf-8') as f:
        for i,q in enumerate(qs,1):
            f.write('%d. %s\n'%(i,q['q']))
            for j,o in enumerate(q['o']): f.write('%s. %s\n'%('ABCD'[j],o))
            f.write('Answer: %s\n\n'%'ABCD'[q['a']])
    doc=Document(); doc.add_heading('9th Physics - Chapter %d: %s (BISERWP)'%(n,t),1)
    for i,q in enumerate(qs,1):
        for s in ['%d. %s'%(i,q['q'])]+['%s) %s'%('abcd'[j],o) for j,o in enumerate(q['o'])]:
            doc.add_paragraph(s).paragraph_format.keep_with_next=True
        doc.add_paragraph('Answer: %s'%'abcd'[q['a']])
    doc.save('docs/mcqs/ch%02d_forms_import.docx'%n)
    print(n,'ok')
