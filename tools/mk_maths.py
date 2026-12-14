"""Build Maths (9th) chapter PDFs: MCQ test + key, subjective paper + marking scheme.
Usage: python tools/mk_maths.py 1      (reads docs/maths/{mcqs,subjective}/ch01.json)"""
import json, sys, os
import mk_subjective as ms
from mk_subjective import *
from reportlab.platypus import SimpleDocTemplate
ms.SUBJ_TITLE='MATHEMATICS  (CLASS 9th)'
SRC=ROOT+'/docs/maths/'; OUT=ROOT+'/assets/papers/9-maths/'
os.makedirs(OUT,exist_ok=True)
ROM20='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx'.split()
NOTE9=P('n9',fontSize=9,leading=11.5,textColor=colors.HexColor('#444444'))
OPT=P('o',fontSize=10,leading=12.5)

# ---------------- MCQ paper / key (board style: same header as subjective)
def mcq_block(i,q):
    L='ABCD'; c=lambda j:Paragraph('(%s) %s'%(L[j],fx(q['o'][j])),OPT)
    t=Table([[c(0),c(1)],[c(2),c(3)]],colWidths=[88*mm,88*mm])
    t.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),22),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return KeepTogether([Paragraph('<b>%d.</b>&nbsp;&nbsp;%s'%(i,fx(q['q'])),QS),t,Spacer(1,4)])
def info_table(time,marks,paper,n,title):
    L9=P('l9',fontName='AB',fontSize=7.5,leading=9,textColor=GREY); V9=P('v9',fontName='AB',fontSize=10.5,leading=13,textColor=NAVY)
    cell=lambda l,v:[Paragraph(l,L9),Paragraph(v,V9)]
    ch=Paragraph('<b>Chapter %d:</b> %s'%(n,fx(title)),P('ch',fontSize=11,leading=14,textColor=NAVY,alignment=TA_CENTER))
    info=Table([[cell('TIME ALLOWED',time),cell('MAXIMUM MARKS',marks),cell('PAPER',paper),cell('SESSION','2026')]],colWidths=[40*mm,36*mm,64*mm,40*mm])
    info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,NAVY),('INNERGRID',(0,0),(-1,-1),.5,colors.HexColor('#d9c8c2')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),7)]))
    return [ch,Spacer(1,5),info,Spacer(1,6)]
def id_box():
    rb=Table([['']*8],colWidths=[6.2*mm]*8,rowHeights=[6.5*mm]); rb.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.7,NAVY)])); rb.hAlign='RIGHT'
    left=Table([[Paragraph('<b>Candidate Name:</b>',P('c',fontSize=9.5,leading=12)),''],[Paragraph('<b>School:</b>',P('c',fontSize=9.5,leading=12)),'']],colWidths=[38*mm,76*mm],rowHeights=[8*mm,8*mm]); left.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.8,NAVY),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#faf5f3')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
    right=[Paragraph('<b>Roll No.</b>',P('r',fontSize=8.5,leading=10,textColor=NAVY,alignment=0)),rb]
    box=Table([[left,right]],colWidths=[130.4*mm,49.6*mm]); box.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(1,0),(1,0),0),('ALIGN',(1,0),(1,0),'RIGHT')]))
    return [box,Spacer(1,4)]

def make_mcq(n):
    d=json.load(open(SRC+'mcqs/ch%02d.json'%n,encoding='utf-8')); qs=d['questions']; N=len(qs)
    ttl='Mathematics Class 9 - Chapter %d: %s'%(n,d['title'])
    S=info_table('40 Minutes',str(N),'Objective · MCQs',n,d['title'])+id_box()
    S+=[Paragraph('<b>Note:</b> Four options are given for each question. Circle the correct option (A, B, C or D) with a black/blue pen. Cutting or overwriting is not allowed. Each question carries 1 mark.',NOTE9),Spacer(1,6)]
    S.append(bar('Q.1  Choose the correct answer','%d × 1 = %d'%(N,N))); S.append(Spacer(1,6))
    for i,q in enumerate(qs,1): S.append(mcq_block(i,q))
    S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
    build(OUT+'ch%02d-test.pdf'%n,ttl,'Objective Test · Paper',S,'Objective Paper')
    L='ABCD'; cols=5; cells=[Paragraph('<b>%d</b> – %s'%(i,L[q['a']]),OPT) for i,q in enumerate(qs,1)]
    while len(cells)%cols: cells.append('')
    t=Table([cells[r:r+cols] for r in range(0,len(cells),cols)],colWidths=[36*mm]*cols)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,colors.HexColor('#e4d5cf')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    K=info_table('40 Minutes',str(N),'Answer Key',n,d['title'])+[bar('Answer Key','Total: %d marks'%N),Spacer(1,6),t,Spacer(1,10),Paragraph('<b>Explanations</b>',P('x',fontName='AB',fontSize=11,textColor=NAVY,spaceAfter=4))]
    for i,q in enumerate(qs,1):
        K.append(Paragraph('<b>%d. (%s)</b> %s <font color="#6b5b55">[%s]</font>'%(i,L[q['a']],fx(q['why']),fx(q['src'])),P('e',fontSize=9,leading=11.5,spaceAfter=3,leftIndent=16,firstLineIndent=-16)))
    build(OUT+'ch%02d-key.pdf'%n,ttl,'Answer Key · Teacher copy',K,'Answer Key · Teacher copy')

# ---------------- subjective paper / marking scheme
def make_subj(n):
    d=json.load(open(SRC+'subjective/ch%02d.json'%n,encoding='utf-8'))
    ttl='Mathematics Class 9 - Chapter %d: %s'%(n,d['title']); sh,lg=d['short'],d['long']; ts,tl=d['take_short'],d['take_long']
    tl=2; ms_,ml=ts*2,tl*8; total=ms_+ml; pairs=[lg[i:i+2] for i in range(0,len(lg),2)]
    def paper(key):
        S=info_table(d['time'],str(total),'Marking Scheme' if key else 'Short · Long',n,d['title'])
        if not key:
            S+=id_box()+[Paragraph('<b>Instructions:</b> Write your answers on separate answer sheets. Attempt the questions as directed. Show all steps of working. Marks are shown against each question.',NOTE9),Spacer(1,6)]
        S+=[bar('Q.1  Short Questions – attempt any %d out of %d'%(ts,len(sh)),'%d × 2 = %d'%(ts,ms_)),Spacer(1,5)]
        for i,q in enumerate(sh,1):
            b=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%(ROM20[i-1],fx(q['q'])),QS)]
            if key:
                b+= [Paragraph('<b>Ans.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),Paragraph('<font color="#6b5b55">[%s]</font>'%fx(q.get('src','')),ANS)]
            b.append(Spacer(1,4 if not key else 6)); S.append(KeepTogether(b))
        S+=[Spacer(1,4),bar('Q.2  Long Questions – attempt any %d out of %d'%(tl,len(pairs)),'%d × 8 = %d'%(tl,ml)),Spacer(1,5)]
        for i,pr in enumerate(pairs):
            b=[Paragraph('<b>Q.2 (%s)</b>&nbsp;&nbsp;<font color="#6b5b55">[8 marks]</font>'%'ABCD'[i],QS)]
            for j,q in enumerate(pr):
                b.append(Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[4]</b>'%('ab'[j],fx(q['q'])),QS))
                if key: b+= [Paragraph('<b>Solution.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),Paragraph('<font color="#6b5b55">[%s]</font>'%fx(q['src']),ANS)]
                else: b.append(Spacer(1,16))
            b.append(Spacer(1,6)); S.append(KeepTogether(b))
        S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
        return S
    build(OUT+'ch%02d-subjective.pdf'%n,ttl,'Subjective Test · Paper',paper(False),'Subjective Paper')
    build(OUT+'ch%02d-subjective-key.pdf'%n,ttl,'Marking Scheme · Teacher copy',paper(True),'Marking Scheme · Teacher copy')

if __name__=='__main__':
    import pymupdf
    for a in sys.argv[1:]:
        n=int(a); make_mcq(n); make_subj(n)
        print('ch%02d:'%n,{f:len(pymupdf.open(OUT+'ch%02d-%s.pdf'%(n,f))) for f in ('test','key','subjective','subjective-key')})
