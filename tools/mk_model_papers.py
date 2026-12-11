"""Model papers (Morning / Evening) in the 2026 Rawalpindi Board pattern, built from the chapter banks.
Usage: python tools/mk_model_papers.py maths"""
import json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mk_maths as mm
from mk_maths import *
SRC=ROOT+'/docs/maths/'; OUT=ROOT+'/assets/papers/9-maths/'
CHS=[1,2,3,4,5,6,7,9,10,11,12,13]
# --- 2026 Rawalpindi Maths pattern
MCQ_N={1:1,2:1,3:2,4:2,5:1,6:2,7:1,9:1,10:1,11:1,12:1,13:1}                    # 15 MCQs
SHORT_Q=[('Q.2',{1:2,2:2,3:2,4:2,5:1}),('Q.3',{6:3,7:3,9:3}),('Q.4',{10:2,11:2,13:2,12:3})]  # 9 each, attempt 6
LONG_II=[('Q.5',(1,2)),('Q.6',(3,4)),('Q.7',(5,6))]; LONG_III=[('Q.8',(7,9)),('Q.9',(12,13))]
LIDX={'morning':{'Q.5':0,'Q.6':1,'Q.7':2,'Q.8':3,'Q.9':3},'evening':{'Q.5':4,'Q.6':5,'Q.7':6,'Q.8':7,'Q.9':7}}
def load(n):
    return (json.load(open(SRC+'mcqs/ch%02d.json'%n,encoding='utf-8'))['questions'],json.load(open(SRC+'subjective/ch%02d.json'%n,encoding='utf-8')))
def pick(session):
    ev=session=='evening'; mq=[];sq=[];lq={}
    for n in CHS:
        q,s=load(n)
        for j in range(MCQ_N[n]):
            i=(n*3+5*j)%15+(15 if ev else 0); x=dict(q[i]); x['ch']=n; mq.append(x)
    for qn,m in SHORT_Q:
        grp=[]
        for n,c in m.items():
            q,s=load(n)
            for j in range(c):
                i=(n*3+4*j)%10+(10 if ev else 0); x=dict(s['short'][i]); x['ch']=n; grp.append(x)
        sq.append((qn,grp))
    for qn,(a,b) in LONG_II+LONG_III:
        pr=[]
        for n in (a,b):
            q,s=load(n); x=dict(s['long'][LIDX[session][qn]]); x['ch']=n; pr.append(x)
        lq[qn]=pr
    return mq,sq,lq
def head(session,time,marks,paper):
    L9=P('l9',fontName='AB',fontSize=7.5,leading=9,textColor=GREY); V9=P('v9',fontName='AB',fontSize=10.5,leading=13,textColor=NAVY)
    cell=lambda l,v:[Paragraph(l,L9),Paragraph(v,V9)]
    ch=Paragraph('<b>Model Paper 2026 – %s Session</b>'%session.title(),P('ch',fontSize=12,leading=15,textColor=NAVY,alignment=TA_CENTER))
    info=Table([[cell('TIME ALLOWED',time),cell('MAXIMUM MARKS',marks),cell('PAPER',paper),cell('SESSION',session.title())]],colWidths=[40*mm,36*mm,64*mm,40*mm])
    info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,NAVY),('INNERGRID',(0,0),(-1,-1),.5,colors.HexColor('#d9c8c2')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),7)]))
    return [ch,Spacer(1,5),info,Spacer(1,6)]
GR=lambda s:Paragraph('<font color="#6b5b55">%s</font>'%s,ANS)
def objective(session,mq,key):
    ttl='Mathematics Class 9 – Model Paper (%s)'%session.title(); N=len(mq)
    S=head(session,'20 Minutes',str(N),'Answer Key' if key else 'Objective · MCQs')
    if not key:
        S+=id_box()+[Paragraph('<b>Note:</b> Four possible answers A, B, C and D to each question are given. Fill the circle of the correct answer with a marker or pen. Cutting or filling two or more circles will result in zero mark in that question.',NOTE9),Spacer(1,6),bar('Q.1  Choose the correct answer','%d × 1 = %d'%(N,N)),Spacer(1,6)]
        for i,q in enumerate(mq,1): S.append(mcq_block(i,q))
        S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
        build(OUT+'model-%s-objective.pdf'%session,ttl,'Objective · Paper',S,'Objective Paper')
    else:
        L='ABCD'; cols=5; cells=[Paragraph('<b>%d</b> – %s'%(i,L[q['a']]),OPT) for i,q in enumerate(mq,1)]
        while len(cells)%cols: cells.append('')
        t=Table([cells[r:r+cols] for r in range(0,len(cells),cols)],colWidths=[36*mm]*cols)
        t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,colors.HexColor('#e4d5cf')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
        S+=[bar('Answer Key','Total: %d marks'%N),Spacer(1,6),t,Spacer(1,10),Paragraph('<b>Explanations</b>',P('x',fontName='AB',fontSize=11,textColor=NAVY,spaceAfter=4))]
        for i,q in enumerate(mq,1):
            S.append(Paragraph('<b>%d. (%s)</b> %s <font color="#6b5b55">[Ch %d · %s]</font>'%(i,L[q['a']],fx(q['why']),q['ch'],fx(q['src'])),P('e',fontSize=9,leading=11.5,spaceAfter=3,leftIndent=16,firstLineIndent=-16)))
        build(OUT+'model-%s-objective-key.pdf'%session,ttl,'Answer Key · Teacher copy',S,'Answer Key · Teacher copy')
def subjective(session,sq,lq,key):
    ttl='Mathematics Class 9 – Model Paper (%s)'%session.title()
    S=head(session,'2 Hours 10 Minutes','60','Marking Scheme' if key else 'Subjective · Part I, II, III')
    if not key: S+=id_box()+[Paragraph('<b>Instructions:</b> Write your answers on the answer-book. Attempt the questions as directed. Show all steps of working. Marks are shown against each question.',NOTE9),Spacer(1,6)]
    S+=[bar('Subjective Type – Part I','3 × 12 = 36'),Spacer(1,5)]
    for qn,grp in sq:
        S+=[Paragraph('<b>%s</b>&nbsp;&nbsp;Write short answers to any <b>six (06)</b> questions:&nbsp;&nbsp;<b>[6 × 2 = 12]</b>'%qn,QS),Spacer(1,3)]
        for i,q in enumerate(grp,1):
            b=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%(ROM20[i-1],fx(q['q'])),QS)]
            if key: b+=[Paragraph('<b>Ans.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),GR('[Ch %d · %s]'%(q['ch'],fx(q['src'])))]
            b.append(Spacer(1,5)); S.append(KeepTogether(b))
        S.append(Spacer(1,5))
    for title,qs,note in (('Subjective Type – Part II',LONG_II,'Attempt any two questions.&nbsp;&nbsp;<b>[2 × 8 = 16]</b>'),('Subjective Type – Part III',LONG_III,'Attempt any one question.&nbsp;&nbsp;<b>[1 × 8 = 8]</b>')):
        S+=[bar(title,'16' if 'II' in title and 'III' not in title else '8'),Spacer(1,3),Paragraph('<b>Note:</b> '+note,NOTE9),Spacer(1,5)]
        for qn,_ in qs:
            b=[Paragraph('<b>%s</b>&nbsp;&nbsp;<font color="#6b5b55">[8 marks]</font>'%qn,QS)]
            for j,q in enumerate(lq[qn]):
                b.append(Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[4]</b>'%('ab'[j],fx(q['q'])),QS))
                if key: b+=[Paragraph('<b>Solution.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),GR('[Ch %d · %s]'%(q['ch'],fx(q['src'])))]
                else: b.append(Spacer(1,16))
            b.append(Spacer(1,6)); S.append(KeepTogether(b))
    S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
    build(OUT+'model-%s-subjective%s.pdf'%(session,'-key' if key else ''),ttl,'Marking Scheme · Teacher copy' if key else 'Subjective · Paper',S,'Marking Scheme · Teacher copy' if key else 'Subjective Paper')
if __name__=='__main__':
    import pymupdf
    for session in ('morning','evening'):
        mq,sq,lq=pick(session); assert len(mq)==15 and all(len(g)==9 for _,g in sq),(len(mq),[len(g) for _,g in sq])
        for k in (False,True): objective(session,mq,k); subjective(session,sq,lq,k)
        print(session,{f:len(pymupdf.open(OUT+'model-%s-%s.pdf'%(session,f))) for f in ('objective','objective-key','subjective','subjective-key')})
