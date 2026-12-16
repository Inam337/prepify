"""Model papers (Morning / Evening) for 9th Biology and Chemistry, PECTAA/BISE pattern: 60 marks = objective 12 + subjective 48.
Usage: python tools/mk_model_other.py bio|chem
Pattern (notification PDF): Q.1 12 MCQs; Q.2-Q.4 short questions, any 5 of 8 (2x5=10 each); Q.5-Q.7 detailed, any 2 of 3, part (a) 5 marks + part (b) 4 marks."""
import json, sys, os, re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mk_maths as mm
from mk_maths import *
import mk_subjective as ms
import mk_physics_model_papers as pm       # reuse objective() layout
from mk_model_papers import head, GR
ROOT=ms.ROOT; DOCS=ROOT+'/docs/'
CFG={
 'bio': dict(name='Biology',title='BIOLOGY  (CLASS 9th)',dir='bio',pre='bio_ch',out='9-biology',nmcq=30,
   mcq={1:1,2:1,3:1,4:1,5:1,6:1,7:1,8:1,9:2,10:2},
   short=[('Q.2',{1:4,2:2,3:2}),('Q.3',{4:2,5:2,6:2,10:2}),('Q.4',{7:2,8:3,9:3})],
   long={'Q.5':(2,3),'Q.6':(6,7),'Q.7':(9,10)}),
 'chem':dict(name='Chemistry',title='CHEMISTRY  (CLASS 9th)',dir='chem',pre='chem_ch',out='9-chemistry',nmcq=20,
   mcq={1:1,2:1,3:1,4:1,5:1,6:1,7:1,8:1,9:1,10:1,11:2},
   short=[('Q.2',{1:1,2:2,3:2,4:3}),('Q.3',{5:3,6:2,7:1,8:2}),('Q.4',{9:3,10:2,11:3})],
   long={'Q.5':(1,2),'Q.6':(3,7),'Q.7':(8,10)}),
}
ROM8='i ii iii iv v vi vii viii'.split()
def load(c,n):
    q=json.load(open(DOCS+'%s/%s%02d.json'%(c['dir'],c['pre'],n),encoding='utf-8'))['questions']
    s=json.load(open(DOCS+'%s/subj/ch%02d.json'%(c['dir'],n),encoding='utf-8'))
    return q,s
def pick(c,session):
    ev=session=='evening'; mq=[];sq=[];lq={}; half=c['nmcq']//2
    for n,k in c['mcq'].items():
        q,_=load(c,n)
        for j in range(k):
            i=(n*3+5*j)%half+(half if ev else 0); x=dict(q[i]); x['ch']=n; mq.append(x)
    for qn,m in c['short']:
        grp=[]
        for n,k in m.items():
            _,s=load(c,n)
            for j in range(k):
                x=dict(s['short'][(4 if ev else 0)+j]); x['ch']=n; grp.append(x)
        sq.append((qn,grp))
    for qn,(a,b) in c['long'].items():
        _,sa=load(c,a); _,sb=load(c,b)
        pa=dict(sa['long'][1 if ev else 0]['parts'][0]); pa['ch']=a
        pb=dict(sb['long'][1 if ev else 0]['parts'][1]); pb['ch']=b
        lq[qn]=[pa,pb]
    return mq,sq,lq
def objective(c,session,mq,key):
    pm.OUT=ROOT+'/assets/papers/'+c['out']+'/'
    src=__import__('inspect').getsource(pm.objective).replace("'Physics Class 9 – Model Paper (%s)'%session.title()","'%s Class 9 – Model Paper (%%s)'%%session.title()"%c['name'])
    g=dict(pm.__dict__); exec(src,g); g['objective'](session,mq,key)
def subjective(c,session,sq,lq,key):
    OUT=ROOT+'/assets/papers/'+c['out']+'/'
    ttl='%s Class 9 – Model Paper (%s)'%(c['name'],session.title())
    S=head(session,'1 Hour 45 Minutes','48','Marking Scheme' if key else 'Subjective · Paper')
    if not key: S+=id_box()+[Paragraph('<b>Instructions:</b> Write your answers on the answer-book. Attempt the questions as directed. Show all steps of working for numerical problems and write units. Marks are shown against each question.',pm.NOTE9),Spacer(1,6)]
    S+=[bar('Subjective Type – Part I (Short Questions)','3 × 10 = 30'),Spacer(1,5)]
    for qn,grp in sq:
        S+=[Paragraph('<b>%s</b>&nbsp;&nbsp;Write short answers to any <b>five (05)</b> of the following eight questions:&nbsp;&nbsp;<b>[5 × 2 = 10]</b>'%qn,QS),Spacer(1,3)]
        for i,q in enumerate(grp,1):
            b=[Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s'%(ROM8[i-1],fx(q['q'])),QS)]
            if key: b+=[Paragraph('<b>Ans.</b> '+fx(q['a']).replace('\n','<br/>'),ANS),GR('[Ch %d]'%q['ch'])]
            b.append(Spacer(1,5)); S.append(KeepTogether(b))
        S.append(Spacer(1,5))
    S+=[bar('Subjective Type – Part II (Detailed Questions)','2 × 9 = 18'),Spacer(1,3),Paragraph('<b>Note:</b> Attempt any two questions. In each question, part (a) carries 5 marks and part (b) carries 4 marks.&nbsp;&nbsp;<b>[2 × 9 = 18]</b>',pm.NOTE9),Spacer(1,5)]
    for qn in ('Q.5','Q.6','Q.7'):
        pa,pb=lq[qn]; b=[Paragraph('<b>%s</b>&nbsp;&nbsp;<font color="#6b5b55">[9 marks]</font>'%qn,QS)]
        for lab,p,m in (('a',pa,5),('b',pb,4)):
            b.append(Paragraph('<b>(%s)</b>&nbsp;&nbsp;%s&nbsp;&nbsp;<b>[%d]</b>'%(lab,fx(p['q']).replace('\n','<br/>'),m),QS))
            if key:
                tag='Solution.' if p.get('num') else 'Answer.'
                b+=[Paragraph('<b>%s</b> '%tag+fx(p['a']).replace('\n','<br/>'),ANS),GR('[Ch %d · %d marks%s]'%(p['ch'],m,' · include formula, substitution and units' if p.get('num') else ''))]
            else: b.append(Spacer(1,16))
        b.append(Spacer(1,6)); S.append(KeepTogether(b))
    S.append(Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY)))
    build(OUT+'model-%s-subjective%s.pdf'%(session,'-key' if key else ''),ttl,'Marking Scheme · Teacher copy' if key else 'Subjective · Paper',S,'Marking Scheme · Teacher copy' if key else 'Subjective Paper')
if __name__=='__main__':
    import pymupdf
    c=CFG[sys.argv[1]]; ms.SUBJ_TITLE=c['title']
    for session in ('morning','evening'):
        mq,sq,lq=pick(c,session); assert len(mq)==12 and all(len(g)==8 for _,g in sq),(len(mq),[len(g) for _,g in sq])
        for k in (False,True): objective(c,session,mq,k); subjective(c,session,sq,lq,k)
        O=ROOT+'/assets/papers/'+c['out']+'/'
        print(c['name'],session,{f:len(pymupdf.open(O+'model-%s-%s.pdf'%(session,f))) for f in ('objective','objective-key','subjective','subjective-key')})
