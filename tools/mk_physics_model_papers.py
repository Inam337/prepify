"""Physics 9 Model papers (Morning / Evening), 2026 Rawalpindi pattern (60 marks: objective 12 + subjective 48).
Usage: python tools/mk_physics_model_papers.py"""
import json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mk_maths as mm
from mk_maths import *
import mk_subjective as ms
from mk_model_papers import head, GR
ms.SUBJ_TITLE='PHYSICS  (CLASS 9th)'
SRC=ROOT+'/docs/'; OUT=ROOT+'/assets/papers/9-physics/'
MCQ_N={1:1,2:1,3:2,4:2,5:1,6:2,7:1,8:1,9:1}                                    # 12 MCQs
SHORT_Q=[('Q.2',{1:3,2:2,3:3}),('Q.3',{4:3,5:3,6:2}),('Q.4',{7:3,8:3,9:2})]     # 8 each, attempt 5
# Part III: (a) 4 marks = one long-question part; (b) 5 marks = one numerical (4) + 1 mark for units / working shown
LONG={'morning':{'Q.5':((1,'long',0,0),(3,'num',0)),'Q.6':((4,'long',1,0),(5,'num',0)),'Q.7':((8,'long',2,0),(7,'num',0))},
      'evening':{'Q.5':((2,'long',1,0),(3,'num',1)),'Q.6':((6,'long',0,0),(4,'num',1)),'Q.7':((9,'long',2,0),(7,'num',1))}}
def load(n):
    return (json.load(open(SRC+'mcqs/ch%02d.json'%n,encoding='utf-8'))['questions'],json.load(open(SRC+'subjective/ch%02d.json'%n,encoding='utf-8')))
def pick(session):
    ev=session=='evening'; mq=[];sq=[];lq={}
    for n,c in MCQ_N.items():
        q,s=load(n)
        for j in range(c):
            i=(n*3+5*j)%20+(20 if ev else 0); x=dict(q[i]); x['ch']=n; mq.append(x)
    for qn,m in SHORT_Q:
        grp=[]
        for n,c in m.items():
            q,s=load(n)
            for j in range(c):
                x=dict(s['short'][(4 if ev else 0)+j]); x['ch']=n; grp.append(x)
        sq.append((qn,grp))
    for qn,(a,b) in LONG[session].items():
        n,_,li,pi=a; q,s=load(n); pa=dict(s['long'][li]['parts'][pi]); pa['ch']=n; pa['src']=pa.get('src','Long question')
        n2,_,ni=b; q2,s2=load(n2); nb=dict(s2['numerical'][ni] if s2['numerical'] else s2['long'][ni]['parts'][1]); nb['ch']=n2
        lq[qn]=[pa,nb]
    return mq,sq,lq
def objective(session,mq,key):
    ttl='Physics Class 9 – Model Paper (%s)'%session.title(); N=len(mq)
    S=head(session,'15 Minutes',str(N),'Answer Key' if key else 'Objective · MCQs')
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
    ttl='Physics Class 9 – Model Paper (%s)'%session.title()
    S=head(session,'1 Hour 45 Minutes','48','Marking Scheme' if key else 'Subjective · Part II, III')
    if not key: S+=id_box()+[Paragraph('<b>Instructions:</b> Write your answers on the answer-book. Attempt the questions as directed. Show all steps of working for numerical problems and write units. Marks are shown against each question.',NOTE9),Spacer(1,6)]
    S+=[bar('Subjective Type – Part II (Short Questions)','3 × 10 = 30'),Spacer(1,5)]
    for qn,grp in sq:
        S+=[Paragraph('<b>%s</b>&nbsp;&nbsp;Answer any <b>five (05)</b> of the following eight questions:&nbsp;&nbsp;<b>[5 × 2 = 10]</b>'%qn,QS),Spacer(1,3)]
        for i,q in enumerate(grp,1):
            b=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%(ROM20[i-1],fx(q['q'])),QS)]
            if key: b+=[Paragraph('<b>Ans.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),GR('[Ch %d]'%q['ch'])]
            b.append(Spacer(1,5)); S.append(KeepTogether(b))
        S.append(Spacer(1,5))
    S+=[bar('Subjective Type – Part III (Detailed Questions)','2 × 9 = 18'),Spacer(1,3),Paragraph('<b>Note:</b> Attempt any two questions. In each question, part (a) carries 4 marks and part (b) carries 5 marks.&nbsp;&nbsp;<b>[2 × 9 = 18]</b>',NOTE9),Spacer(1,5)]
    for qn in ('Q.5','Q.6','Q.7'):
        pa,nb=lq[qn]
        b=[Paragraph('<b>%s</b>&nbsp;&nbsp;<font color="#6b5b55">[9 marks]</font>'%qn,QS)]
        b.append(Paragraph('<b>(a)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[4]</b>'%fx(pa['q']),QS))
        if key: b+=[Paragraph('<b>Answer.</b> '+fx(pa['a']).replace('\n','<br/>'),ANS),GR('[Ch %d · 4 marks]'%pa['ch'])]
        else: b.append(Spacer(1,16))
        b.append(Paragraph('<b>(b)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[5]</b>'%fx(nb['q']),QS))
        if key: b+=[Paragraph('<b>Solution.</b> '+fx(nb['a']).replace('\n','<br/>'),ANS),GR('[Ch %d · %s · 4 marks for the working and answer + 1 mark for correct formula, substitution with units and final unit]'%(nb['ch'],fx(nb['src'])))]
        else: b.append(Spacer(1,16))
        b.append(Spacer(1,6)); S.append(KeepTogether(b))
    S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
    build(OUT+'model-%s-subjective%s.pdf'%(session,'-key' if key else ''),ttl,'Marking Scheme · Teacher copy' if key else 'Subjective · Paper',S,'Marking Scheme · Teacher copy' if key else 'Subjective Paper')
if __name__=='__main__':
    import pymupdf
    for session in ('morning','evening'):
        mq,sq,lq=pick(session); assert len(mq)==12 and all(len(g)==8 for _,g in sq),(len(mq),[len(g) for _,g in sq])
        for k in (False,True): objective(session,mq,k); subjective(session,sq,lq,k)
        print(session,{f:len(pymupdf.open(OUT+'model-%s-%s.pdf'%(session,f))) for f in ('objective','objective-key','subjective','subjective-key')})
