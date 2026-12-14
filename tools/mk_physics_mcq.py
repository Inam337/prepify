"""Physics 9 MCQ tests, keys and model sets. Usage: python tools/mk_physics_mcq.py"""
import json, re, random, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdf_fonts
NAVY=colors.HexColor('#190A05'); BLUE=colors.HexColor('#870000')
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=ROOT+'/docs/mcqs/'; OUT=ROOT+'/assets/papers/9-physics/'
LOGO=ROOT+'/assets/img/logo-full-brown.png'
def fx(s):
    s=s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    s=''.join(('<font name="SYM">%s</font>'%c) if (ord(c)>127 and ord(c) not in pdf_fonts.BASE and ord(c) in pdf_fonts.SYMSET) else c for c in s)
    s=re.sub(r'\^\{?(-?[\w+\-/]+?)\}?(?=\W|$)',lambda m:'<super>'+m.group(1)+'</super>',s)
    return s
st=lambda n,**k:ParagraphStyle(n,fontName=k.pop('fontName','A'),**k)
Q=st('q',fontSize=10.5,leading=13.5,spaceBefore=0,leftIndent=22,firstLineIndent=-22)
O=st('o',fontSize=10,leading=12.5)
H=st('h',fontSize=15,leading=18,alignment=TA_CENTER,fontName='AB',textColor=NAVY)
S=st('s',fontSize=10,leading=13,alignment=TA_CENTER,textColor=colors.HexColor('#444444'))
N=st('n',fontSize=9,leading=11.5,textColor=colors.HexColor('#444444'))
def footer(title):
    def f(c,d):
        pdf_fonts.watermark(c,A4[0],A4[1],'AB')
        c.saveState(); c.setFont('A',8); c.setFillColor(colors.grey)
        c.drawString(15*mm,9*mm,'Prepify – Prepare Smarter. Perform Better.  |  '+title)
        c.drawRightString(A4[0]-15*mm,9*mm,'Page %d'%d.page)
        c.setFont('AB',8); c.setFillColor(NAVY); c.drawString(15*mm,5.2*mm,'Prepared By: Inam Malik'); c.restoreState()
    return f
def head(title,sub,meta,key=False):
    from reportlab.platypus import Image
    el=[Image(LOGO,width=36*mm,height=36*mm*430/1360),Spacer(1,3),Paragraph(title,H),Paragraph(sub,S),Spacer(1,5)]
    t=Table([[meta[0],meta[1],meta[2]]],colWidths=[60*mm,60*mm,60*mm])
    t.setStyle(TableStyle([('FONT',(0,0),(-1,-1),'AB',9.5),('ALIGN',(0,0),(0,0),'LEFT'),('ALIGN',(1,0),(1,0),'CENTER'),('ALIGN',(2,0),(2,0),'RIGHT'),('LINEBELOW',(0,0),(-1,0),1,NAVY),('LINEABOVE',(0,0),(-1,0),1,NAVY),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    el.append(t)
    if not key:
        el.append(Spacer(1,5))
        b=Table([['Candidate Name:','','Roll No:','','School:','']],colWidths=[34*mm,36*mm,17*mm,21*mm,16*mm,36*mm],rowHeights=[8*mm])
        b.setStyle(TableStyle([('FONT',(0,0),(-1,-1),'AB',9.5),('GRID',(0,0),(-1,-1),.8,NAVY),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,0),(0,0),colors.HexColor('#faf5f3')),('BACKGROUND',(2,0),(2,0),colors.HexColor('#faf5f3')),('BACKGROUND',(4,0),(4,0),colors.HexColor('#faf5f3'))])); el.append(b)
        el.append(Spacer(1,4))
        el.append(Paragraph('<b>Note:</b> Four options are given for each question. Circle the correct option (A, B, C or D) with a black/blue pen. Cutting or overwriting is not allowed. Each question carries 1 mark.',N))
    el.append(Spacer(1,7)); return el
def qblock(i,q):
    L='ABCD'
    rows=[[Paragraph('(%s) %s'%(L[0],fx(q['o'][0])),O),Paragraph('(%s) %s'%(L[1],fx(q['o'][1])),O)],
          [Paragraph('(%s) %s'%(L[2],fx(q['o'][2])),O),Paragraph('(%s) %s'%(L[3],fx(q['o'][3])),O)]]
    t=Table(rows,colWidths=[88*mm,88*mm]); t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),22),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return KeepTogether([Paragraph('<b>%d.</b>&nbsp;&nbsp;%s'%(i,fx(q['q'])),Q),t,Spacer(1,3)])
def paper(fn,title,sub,meta,qs,tag):
    d=SimpleDocTemplate(OUT+fn,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=8*mm,bottomMargin=14*mm,title=title,author='Prepify')
    el=head(title,sub,meta)
    for i,q in enumerate(qs,1): el.append(qblock(i,q))
    d.build(el,onFirstPage=footer(tag),onLaterPages=footer(tag))
def key(fn,title,sub,qs,tag,total):
    d=SimpleDocTemplate(OUT+fn,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=8*mm,bottomMargin=14*mm,title=title,author='Prepify')
    el=head(title,sub,('Answer Key','','Total: %d marks'%total),key=True)
    L='ABCD'; cols=5; rows=[]; cells=[Paragraph('<b>%d</b> – %s'%(i,L[q['a']]),O) for i,q in enumerate(qs,1)]
    while len(cells)%cols: cells.append('')
    for r in range(0,len(cells),cols): rows.append(cells[r:r+cols])
    t=Table(rows,colWidths=[35*mm]*cols); t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,colors.HexColor('#e4d5cf')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    el.append(t); el.append(Spacer(1,10)); el.append(Paragraph('<b>Explanations</b>',st('x',fontSize=11,fontName='AB',textColor=NAVY,spaceAfter=4)))
    for i,q in enumerate(qs,1):
        el.append(Paragraph('<b>%d. (%s)</b> %s'%(i,L[q['a']],fx(q.get('why',''))),st('e',fontSize=9,leading=11.5,spaceAfter=3,leftIndent=16,firstLineIndent=-16)))
    d.build(el,onFirstPage=footer(tag),onLaterPages=footer(tag))
chs={}
for n in range(1,10):
    chs[n]=json.load(open(SRC+'ch%02d.json'%n,encoding='utf-8'))
for n,c in chs.items():
    qs=c['questions']; assert len(qs)==40
    t='Physics Class 9 - Chapter %d: %s'%(n,c['title'])
    paper('ch%02d-test.pdf'%n,t,'Chapter-wise Objective Test · BISE Rawalpindi pattern',('Time: 40 Minutes','MCQs: 40','Marks: 40'),qs,'Ch %d Test'%n)
    key('ch%02d-key.pdf'%n,t,'Answer Key',qs,'Ch %d Key'%n,40)
# model papers: board distribution 2 each from 3,4,6 and 1 each from others
dist={1:1,2:1,3:2,4:2,5:1,6:2,7:1,8:1,9:1}
pools={n:list(range(40)) for n in chs}
for si,s in enumerate('ABC'):
    rnd=random.Random(2026+si); sel=[]
    for n,k in dist.items():
        pick=rnd.sample(range(40),k)
        sel+= [chs[n]['questions'][p] for p in pick]
    # order by chapter as in board paper (already chapter order)
    t='Physics Class 9 - Model Paper (Objective) - Set %s'%s
    paper('model-set-%s.pdf'%s.lower(),t,'BISE Rawalpindi Annual Pattern · Q.1 Choose the correct answer',('Time: 15 Minutes','MCQs: 12','Marks: 12'),sel,'Model Set '+s)
    key('model-set-%s-key.pdf'%s.lower(),t,'Answer Key',sel,'Model Set '+s+' Key',12)
print('ok')

