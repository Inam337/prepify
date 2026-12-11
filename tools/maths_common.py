# -*- coding: utf-8 -*-
"""Shared writer for Maths chapter data (MCQs, subjective bank, Forms import text)."""
import json, os
from collections import Counter
POS=[2,0,3,1]
def write(n,title,M,short,long_,mcq_count=30):
    assert len(M)==mcq_count,len(M); assert len(short)==20,len(short); assert len(long_)==8,len(long_)
    qs=[]
    for i,(q,c,w,why,src) in enumerate(M):
        k=POS[(i+i//4)%4]; o=list(w); o.insert(k,c); qs.append({"q":q,"o":o,"a":k,"src":src,"why":why})
    os.makedirs("docs/maths/mcqs",exist_ok=True); os.makedirs("docs/maths/subjective",exist_ok=True)
    json.dump({"chapter":n,"title":title,"questions":qs},open("docs/maths/mcqs/ch%02d.json"%n,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    json.dump({"chapter":n,"title":title,"time":"1 Hour 30 Minutes","take_short":12,"take_long":2,
      "short":[{"q":t[0],"a":t[1],"src":(t[2] if len(t)>2 else "")} for t in short],
      "long":[{"q":q,"a":a,"m":4,"src":s} for q,a,s in long_]},open("docs/maths/subjective/ch%02d.json"%n,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    with open("docs/maths/mcqs/ch%02d_import.txt"%n,"w",encoding="utf-8") as f:
        for i,q in enumerate(qs,1):
            f.write("%d. %s\n"%(i,q["q"]))
            for j,o in enumerate(q["o"]): f.write("%s. %s\n"%("ABCD"[j],o))
            f.write("Answer: %s\n\n"%"ABCD"[q["a"]])
    from docx import Document
    doc=Document(); doc.add_heading('9th Maths - Chapter %d: %s (BISERWP)'%(n,title),1)
    for i,q in enumerate(qs,1):
        for t in ['%d. %s'%(i,q['q'])]+['%s) %s'%("abcd"[j],o) for j,o in enumerate(q['o'])]:
            doc.add_paragraph(t).paragraph_format.keep_with_next=True   # never split a question across a page break (breaks Forms import)
        doc.add_paragraph('Answer: %s'%"abcd"[q['a']])
    doc.save("docs/maths/mcqs/ch%02d_forms_import.docx"%n)
    print("ch%02d data ok"%n,dict(Counter(q["a"] for q in qs)))
