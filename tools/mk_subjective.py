"""Build subjective chapter paper + marking scheme PDFs.
Usage: python tools/mk_subjective.py 1   (reads docs/subjective/ch01.json)"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import NextPageTemplate, BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether, Image
from reportlab.pdfgen import canvas as cv
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import pdf_fonts as _pdf_fonts
from pdf_fonts import BASE as _ARIAL, SYMSET as _SYM
NAVY=colors.HexColor('#190A05'); BLUE=colors.HexColor('#870000'); GOLD=colors.HexColor('#9a8478'); GREY=colors.HexColor('#6b5b55')
LOGO=ROOT+'/assets/img/logo-full-brown.png'
W,H=A4; M=15*mm; HEAD=26*mm; FOOT=18*mm

def fx(s):
    s=s.replace('⇒','→').replace('⇔','↔').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    s=''.join(('<font name="SYM">%s</font>'%c) if (ord(c)>127 and ord(c) not in _ARIAL and ord(c) in _SYM) else c for c in s)
    s=re.sub(r'_\{([^}]*)\}',lambda m:'<sub>'+m.group(1)+'</sub>',s)
    s=re.sub(r'log_(\w)(?![\w])',lambda m:'log<sub>'+m.group(1)+'</sub>',s)
    s=re.sub(r'\^\(([^)]*)\)',lambda m:'<super>'+m.group(1)+'</super>',s)
    s=re.sub(r'\^(-?\d+)',lambda m:'<super>'+m.group(1)+'</super>',s)
    return re.sub(r'\^([a-zA-Z])',lambda m:'<super>'+m.group(1)+'</super>',s)
def P(n,**k): return ParagraphStyle(n,fontName=k.pop('fontName','A'),**k)
Q=P('q',fontSize=10.5,leading=13.6)
QS=P('qs',fontSize=10.5,leading=13.6,leftIndent=26,firstLineIndent=-26)
SUB=P('sub',fontSize=10.5,leading=13.6,leftIndent=44,firstLineIndent=-18)
SEC=P('sec',fontName='AB',fontSize=11,leading=14,textColor=colors.white)
NOTE=P('note',fontSize=9.2,leading=12,textColor=colors.HexColor('#333333'))
ANS=P('ans',fontSize=9.4,leading=12.4,leftIndent=26,textColor=colors.HexColor('#4a1510'))
PT=P('pt',fontSize=10.5,leading=13.6,leftIndent=26,firstLineIndent=-26)
URD=P('urd',fontName='UR',fontSize=11.5,leading=19,alignment=TA_RIGHT,textColor=colors.HexColor('#4a1510'))
try: pdfmetrics.registerFont(TTFont('UR',ROOT+'/tools/fonts/NotoNaskhArabic.ttf'))
except Exception as _e: print('Urdu font missing:',_e)
def urdu_lines(text,width_pt,size):
    """Shape + wrap Urdu (RTL) text into visual-order lines, one right-aligned Paragraph each."""
    import arabic_reshaper
    from bidi.algorithm import get_display
    words=arabic_reshaper.reshape(text).split(' '); out=[]; cur=[]
    for w in words:
        t=' '.join(cur+[w])
        if cur and pdfmetrics.stringWidth(t,'UR',size)>width_pt: out.append(cur); cur=[w]
        else: cur.append(w)
    if cur: out.append(cur)
    return [Paragraph(get_display(' '.join(l)).replace('&','&amp;'),URD) for l in out]

class NumCanvas(cv.Canvas):
    def __init__(s,*a,**k): super().__init__(*a,**k); s._p=[]
    def showPage(s): s._p.append(dict(s.__dict__)); s._startPage()
    def save(s):
        n=len(s._p)
        for st in s._p: s.__dict__.update(st); s.drawFooter(n); super().showPage()
        super().save()
    def drawFooter(s,n):
        s.setStrokeColor(NAVY); s.setLineWidth(1); s.line(M,FOOT-1*mm,W-M,FOOT-1*mm)
        s.setStrokeColor(GOLD); s.setLineWidth(2); s.line(M,FOOT-1.8*mm,M+40*mm,FOOT-1.8*mm)
        s.setFillColor(NAVY); s.setFont('AB',7.5)
        s.drawString(M,FOOT-6*mm,'© 2026 Prepify. All rights reserved.')
        s.setFont('A',7); s.setFillColor(GREY)
        s.drawString(M,FOOT-9.6*mm,'Practice paper prepared on the BISE Rawalpindi paper pattern. Not an official board publication;')
        s.drawString(M,FOOT-12.6*mm,'the board is not affiliated with Prepify. Reproduction or redistribution without written permission is prohibited.')
        s.setFont('AB',8); s.setFillColor(NAVY); s.drawRightString(W-M,FOOT-6*mm,'Page %d of %d'%(s._pageNumber,n))
        s.setFont('A',7); s.setFillColor(GREY); s.drawRightString(W-M,FOOT-9.6*mm,'prepify  |  Prepare Smarter. Perform Better.')
        s.setFont('AB',7.5); s.setFillColor(NAVY); s.drawRightString(W-M,FOOT-12.6*mm,'Prepared By: Inam Malik')

def page_deco(title_l,title_r):
    def f(c,d):
        _pdf_fonts.watermark(c,W,H,'AB')
        c.saveState()
        c.drawImage(LOGO,M,H-HEAD+2*mm,width=34*mm,height=34*mm*430/1360,mask='auto')
        c.setFillColor(NAVY); c.setFont('AB',11); c.drawRightString(W-M,H-11*mm,title_l)
        c.setFont('A',9); c.setFillColor(GREY); c.drawRightString(W-M,H-16*mm,title_r)
        c.setStrokeColor(NAVY); c.setLineWidth(1.2); c.line(M,H-HEAD+1*mm,W-M,H-HEAD+1*mm)
        c.setStrokeColor(GOLD); c.setLineWidth(2.4); c.line(M,H-HEAD+0.2*mm,M+40*mm,H-HEAD+0.2*mm)
        c.restoreState()
    return f

HEAD1=44*mm
SUBJ_TITLE='PHYSICS  (CLASS 9th)'
CFG={'src':ROOT+'/docs/subjective/ch%02d.json','out':ROOT+'/assets/papers/9-physics/','name':'Physics','unit':'Chapter','fn':'ch%02d'}
def first_deco(kind):
    def f(c,d):
        _pdf_fonts.watermark(c,W,H,'AB')
        c.saveState()
        c.setFillColor(NAVY); c.rect(0,H-9*mm,W,9*mm,stroke=0,fill=1)
        c.setFillColor(GOLD); c.rect(0,H-10.2*mm,W,1.2*mm,stroke=0,fill=1)
        c.setFillColor(colors.white); c.setFont('AB',8.5)
        c.drawCentredString(W/2,H-5.65*mm,'P R A C T I C E   P A P E R   ·   B I S E   R A W A L P I N D I   P A T T E R N   ·   A N N U A L   2 0 2 6')
        c.drawImage(LOGO,W/2-18*mm,H-29*mm,width=36*mm,height=36*mm*430/1360,mask='auto')
        c.setFillColor(NAVY); c.setFont('AB',17); c.drawCentredString(W/2,H-35*mm,SUBJ_TITLE)
        c.setFont('A',10); c.setFillColor(GREY); c.drawCentredString(W/2,H-40.5*mm,kind)
        c.restoreState()
    return f
def build(path,title,sub_right,story,kind='Subjective Paper'):
    d=BaseDocTemplate(path,pagesize=A4,title=title,author='Prepify',leftMargin=M,rightMargin=M)
    fr=Frame(M,FOOT+2*mm,W-2*M,H-HEAD-FOOT-5*mm,leftPadding=0,rightPadding=0,topPadding=4,bottomPadding=0)
    fr1=Frame(M,FOOT+2*mm,W-2*M,H-HEAD1-FOOT-3*mm,leftPadding=0,rightPadding=0,topPadding=2,bottomPadding=0)
    d.addPageTemplates([PageTemplate(id='first',frames=[fr1],onPage=first_deco(kind),autoNextPageTemplate='later'),PageTemplate(id='later',frames=[fr],onPage=page_deco(title,sub_right))])
    d.build(story,canvasmaker=NumCanvas)

def bar(text,right=''):
    t=Table([[Paragraph(text,SEC),Paragraph(right,P('r',fontName='AB',fontSize=10,leading=13,textColor=colors.white,alignment=TA_RIGHT))]],colWidths=[130*mm,50*mm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7)]))
    return t

def lines(txt,style): return [Paragraph(fx(l),style) for l in txt.split('\n')]

ROM='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv'.split()
BASE={}
def scale(k):
    for st in (Q,QS,SUB,NOTE,ANS,PT,URD):
        if st not in BASE: BASE[st]=(st.fontSize,st.leading,st.leftIndent,st.firstLineIndent)
        fs,ld,li,fi=BASE[st]; st.fontSize=fs*k; st.leading=ld*k
    return lambda x:x*k

def make(n):
    for k in (1.0,.97,.94,.91,.88,.85,.82,.79):
        pages=_make(n,k)
        if pages==1: break
    print('ch%02d ok, paper pages %d (scale %.2f)'%(n,pages,k))

def _make(n,k):
    sp=scale(k)
    d=json.load(open(CFG['src']%n,encoding='utf-8'))
    out=CFG['out']
    ttl='%s Class 9 - %s %d: %s'%(CFG['name'],CFG['unit'],n,d['title'])
    short,long_,num=d['short'],d.get('long',[]),d.get('numerical',[]); para=d.get('para',[]); sq='Q.2' if para else 'Q.1'
    ns=len(short); take_s=d.get('take',6 if ns==8 else ns)
    marks_s=2*take_s; marks_l=sum(p['m'] for p in long_[0]['parts'])*2 if long_ else 0; marks_n=sum(x['m'] for x in num); marks_p=8 if para else 0
    total=marks_s+marks_l+marks_n+marks_p
    qno=2
    def hdr(key):
        L9=P('l9',fontName='AB',fontSize=7.5,leading=9,textColor=GREY); V9=P('v9',fontName='AB',fontSize=10.5,leading=13,textColor=NAVY)
        cell=lambda l,v:[Paragraph(l,L9),Paragraph(v,V9)]
        ch=Paragraph('<b>%s %d:</b> %s'%(CFG['unit'],n,fx(d['title'])),P('ch',fontSize=11,leading=14,textColor=NAVY,alignment=TA_CENTER))
        kinds='Short · Translation / Rewriting' if para else ('Short · Long · Numerical' if (num or has_np) else 'Short · Long')
        info=Table([[cell('TIME ALLOWED',d['time']),cell('MAXIMUM MARKS',str(total)),cell('PAPER',('Marking Scheme' if key else kinds)),cell('SESSION','2026')]],colWidths=[40*mm,36*mm,64*mm,40*mm])
        info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,NAVY),('INNERGRID',(0,0),(-1,-1),.5,colors.HexColor('#d9c8c2')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),7)]))
        el=[ch,Spacer(1,5),info]
        if not key:
            el.append(Spacer(1,sp(6)))
            rb=Table([['']*8],colWidths=[6.2*mm]*8,rowHeights=[6.5*mm]); rb.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.7,NAVY)])); rb.hAlign='RIGHT'
            left=Table([[Paragraph('<b>Candidate Name:</b>',P('c',fontSize=9.5,leading=12)),''],[Paragraph('<b>School:</b>',P('c',fontSize=9.5,leading=12)),'']],colWidths=[38*mm,76*mm],rowHeights=[8*mm,8*mm]); left.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.8,NAVY),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#faf5f3')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
            right=[Paragraph('<b>Roll No.</b>',P('r',fontSize=8.5,leading=10,textColor=NAVY,alignment=0)),rb]
            box=Table([[left,right]],colWidths=[130.4*mm,49.6*mm]); box.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(1,0),(1,0),0),('ALIGN',(1,0),(1,0),'RIGHT')]))
            el+=[box,Spacer(1,4),Paragraph('<b>Instructions:</b> Write your answers on separate answer sheets. Attempt all questions as directed. '+('Write correct SI units with every numerical answer and show all steps. ' if CFG['name'] in ('Physics',) else ('Show all steps in numerical problems. ' if (num or has_np) else ''))+'Marks are shown against each question.',NOTE)]
        return el+[Spacer(1,sp(6))]
    def long_block(i,L,key):
        blk=[Paragraph('<b>Q.2 (%s)</b>'%'ABC'[i],Q)]
        for j,p in enumerate(L['parts']):
            lab='' if len(L['parts'])==1 else '<b>(%s)</b>&nbsp;&nbsp;'%'ab'[j]
            ql=p['q'].split('\n')
            blk.append(Paragraph('%s%s&nbsp;&nbsp;<b>[%d]</b>'%(lab,fx(ql[0]),p['m']),SUB))
            for l in ql[1:]: blk.append(Paragraph(fx(l),ParagraphStyle('np',parent=Q,leftIndent=44)))
            if key:
                if p.get('num'): blk.append(Paragraph('<b>Solution.</b> <font color="#6b5b55">[%s]</font>'%p['src'],ANS)); blk+=lines(p['a'],ANS)
                else: blk.append(Paragraph('<b>Ans.</b> '+fx(p['a']),ANS))
                blk.append(Spacer(1,3))
        blk.append(Spacer(1,sp(5) if not key else 5)); return KeepTogether(blk)
    has_np=any(p.get('num') for L in long_ for p in L['parts'])
    # ---------- question paper
    S=hdr(False)
    S.append(bar(sq+'  Short Questions – attempt any %d out of %d'%(take_s,ns),'%d × 2 = %d'%(take_s,marks_s))); S.append(Spacer(1,sp(5)))
    for i,q in enumerate(short,1): S.append(Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%(ROM[i-1],fx(q['q'])),QS)); S.append(Spacer(1,sp(3)))
    if long_: S.append(Spacer(1,sp(4))); S.append(bar('Q.2  Long Questions – any 2 of %d%s'%(len(long_),' (a theory, b numerical)' if has_np else ''),'2 × %d = %d'%(marks_l//2,marks_l))); S.append(Spacer(1,sp(5)))
    for i,L in enumerate(long_): S.append(long_block(i,L,False))
    if para:
        S.append(Spacer(1,sp(6))); S.append(bar('Q.3  Translate any two of the following paragraphs into Urdu.','4 × 2 = 8')); S.append(Spacer(1,sp(5)))
        for i,x in enumerate(para): S.append(Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%('abc'[i],fx(x['text'])),PT)); S.append(Spacer(1,sp(5)))
        S.append(bar('(OR)  Rewrite any two of the above paragraphs into simple English.','4 × 2 = 8')); S.append(Spacer(1,sp(4)))
    if num:
        uni=len(set(x['m'] for x in num))==1
        S.append(Spacer(1,sp(3))); S.append(bar('Q.3  Numerical Problems – attempt ALL',('%d × %d = %d'%(len(num),num[0]['m'],marks_n)) if uni else str(marks_n))); S.append(Spacer(1,sp(5)))
        for i,x in enumerate(num,1):
            L=x['q'].split('\n'); blk=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[%d]</b>'%(ROM[i-1],fx(L[0]),x['m']),QS)]
            for l in L[1:]: blk.append(Paragraph(fx(l),ParagraphStyle('np',parent=Q,leftIndent=44)))
            blk.append(Spacer(1,sp(5))); S.append(KeepTogether(blk))
    S.append(Spacer(1,sp(5))); S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
    build(out+CFG['fn']%n+'-subjective.pdf',ttl,'Subjective Test · Paper',S,'Subjective Paper')
    import pymupdf; pages=len(pymupdf.open(out+CFG['fn']%n+'-subjective.pdf'))
    # ---------- marking scheme
    K=hdr(True)
    K.append(bar(sq+'  Short Questions (any %d)'%take_s,'2 marks each')); K.append(Spacer(1,5))
    for i,q in enumerate(short,1):
        K.append(KeepTogether([Paragraph('<b>(%d)</b>&nbsp;&nbsp;%s'%(i,fx(q['q'])),QS)]+([Paragraph('<b>Ans.</b>',ANS)]+lines(q['a'],ANS) if '\n' in q['a'] else [Paragraph('<b>Ans.</b> '+fx(q['a']),ANS)])+[Spacer(1,6)]))
    lh=[bar('Q.2  Long Questions (any 2)','%d marks each'%(marks_l//2)),Spacer(1,5)] if long_ else []
    for i,L in enumerate(long_): K.append(KeepTogether(lh+[long_block(i,L,True)]) if i==0 else long_block(i,L,True))
    if para:
        hd=[Spacer(1,4),bar('Q.3  Paragraphs – Urdu OR simple English (any 2)','8 marks'),Spacer(1,5)]
        for i,x in enumerate(para):
            blk=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s <font color="#6b5b55">[%s]</font>'%('abc'[i],fx(x['text']),x.get('src','')),PT),Paragraph('<b>Urdu translation:</b>',ANS)]
            blk+=urdu_lines(x['urdu'],(W-2*M)-30*mm,URD.fontSize)
            blk+=[Paragraph('<b>Simple English:</b> '+fx(x['simple']),ANS),Spacer(1,8)]
            K.append(KeepTogether(hd+blk if i==0 else blk))
    if num:
        K.append(bar('Q.3  Numerical Problems (all) – solutions','%d marks'%marks_n)); K.append(Spacer(1,5))
        for i,x in enumerate(num,1):
            L=x['q'].split('\n'); blk=[Paragraph('<b>(%d)</b>&nbsp;&nbsp;%s <font color="#6b5b55">[%s · %d marks]</font>'%(i,fx(L[0]),x['src'],x['m']),QS)]
            for l in L[1:]: blk.append(Paragraph(fx(l),ParagraphStyle('np',parent=Q,leftIndent=44)))
            blk.append(Paragraph('<b>Solution.</b>',ANS)); blk+= lines(x['a'],ANS); blk.append(Spacer(1,7)); K.append(KeepTogether(blk))
    build(out+CFG['fn']%n+'-subjective-key.pdf',ttl,'Marking Scheme · Teacher copy',K,'Marking Scheme · Teacher copy')
    return pages
if __name__=='__main__':
    for a in sys.argv[1:]: make(int(a))
