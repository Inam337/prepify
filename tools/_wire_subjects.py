# One-off: wire 9th Chemistry / Biology / English into assets/js/data.js
import json,re
def links(path):
    d={}
    for l in open(path,encoding='utf-8'):
        m=re.match(r'\|\s*(\d+)\s*\|.*(https://forms\.cloud\.microsoft/r/\w+)',l)
        if m: d[int(m.group(1))]=m.group(2)
    return d
def marks(d): return 12+(8 if d.get('para') else 16)+sum(x['m'] for x in d.get('numerical',[]))
def block(sid,name,icon,unit,book,size,btitle,dirn,pre,ids,lk,folder,mcqs):
    ch=[]
    for n in ids:
        t=json.load(open('docs/%s/%s%02d.json'%(dirn,pre,n),encoding='utf-8'))['title']
        sd=json.load(open('docs/%s/subj/%s%02d.json'%(dirn,'u' if sid=='english' else 'ch',n),encoding='utf-8'))
        b='assets/papers/%s/ch%02d'%(folder,n)
        ch.append('              { n: %d, title: %s, mcqs: %d, form: "%s", paper: "%s-test.pdf", key: "%s-key.pdf", subj: "%s-subjective.pdf", subjKey: "%s-subjective-key.pdf", subjMarks: %d }'%(n,json.dumps(t,ensure_ascii=False),mcqs,lk[n],b,b,b,b,marks(sd)))
    s='          {\n            id: "%s", name: "%s", icon: "%s", status: "live", subjNote: "short and long questions"%s,\n'%(sid,name,icon,', unit: "Unit"' if unit else '')
    s+='            book: { title: %s, publisher: "Punjab Textbook Board (2025-26)", file: "%s", size: "%s" },\n            chapters: [\n'%(json.dumps(btitle),book,size)
    return s+',\n'.join(ch)+'\n            ]\n          }'
bio=block('biology','Biology','🧬',False,'assets/books/9 Biology EM BISEPAKISTAN.pdf','30 MB','Biology 9','bio','bio_ch',range(1,11),links('docs/bio/bio_form_links.md'),'9-biology',30)
chem=block('chemistry','Chemistry','🧪',False,'assets/books/9 Chemistry EM BISEPAKISTAN (1).pdf','54 MB','Chemistry 9','chem','chem_ch',range(1,12),links('docs/chem/chem_form_links.md'),'9-chemistry',20)
eng=block('english','English','📖',True,'assets/books/9 English BISEPAKISTAN.pdf','19 MB','English 9','eng','eng_u',[1,2,3,4,6,7,9,11],links('docs/eng/eng_form_links.md'),'9-english',19)
p='assets/js/data.js'; s=open(p,encoding='utf-8').read()
a='          { id: "chemistry", name: "Chemistry", icon: "🧪", status: "soon", chapters: [] },\n          { id: "biology", name: "Biology", icon: "🧬", status: "soon", chapters: [] },'
s=s.replace(a,chem+',\n'+bio+',',1)
e='          { id: "english", name: "English", icon: "📖", status: "soon", chapters: [] }\n        ]\n      },\n      {\n        id: "10"'
assert s.count(e)==1
s=s.replace(e,eng+'\n        ]\n      },\n      {\n        id: "10"')
open(p,'w',encoding='utf-8').write(s)
