"""Build separate English skill tests (idioms, poem, writing, passage, translation, voice) - paper + key PDFs.
Usage: python tools/mk_eng_skills.py [name ...]   name = idioms_A, voice_B ...  (all if none)
Reads docs/eng/skills/<name>.json ; writes assets/papers/9-english/skills/<name>-test.pdf and -key.pdf"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mk_subjective as ms
from mk_subjective import *
SRC=ROOT+'/docs/eng/skills/'; OUT=ROOT+'/assets/papers/9-english/skills/'
ms.SUBJ_TITLE='ENGLISH  (CLASS 9th)'
LAB={'rom':lambda i:'(%s)'%ROM[i],'num':lambda i:'%d.'%(i+1),'none':lambda i:''}
def header(d,key,sp):
    L9=P('l9',fontName='AB',fontSize=7.5,leading=9,textColor=GREY); V9=P('v9',fontName='AB',fontSize=10.5,leading=13,textColor=NAVY)
    cell=lambda l,v:[Paragraph(l,L9),Paragraph(v,V9)]
    ch=Paragraph('<b>%s</b>'%fx(d['title']),P('ch',fontSize=11,leading=14,textColor=NAVY,alignment=TA_CENTER))
    info=Table([[cell('TIME ALLOWED',d['time']),cell('MAXIMUM MARKS',str(d['marks'])),cell('PAPER','Marking Scheme' if key else 'Skill Test'),cell('SESSION','2026')]],colWidths=[40*mm,36*mm,64*mm,40*mm])
    info.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,NAVY),('INNERGRID',(0,0),(-1,-1),.5,colors.HexColor('#d9c8c2')),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#faf5f3')),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),7)]))
    el=[ch,Spacer(1,5),info]
    if not key:
        el.append(Spacer(1,sp(6)))
        rb=Table([['']*8],colWidths=[6.2*mm]*8,rowHeights=[6.5*mm]); rb.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.7,NAVY)])); rb.hAlign='RIGHT'
        left=Table([[Paragraph('<b>Candidate Name:</b>',P('c',fontSize=9.5,leading=12)),''],[Paragraph('<b>School:</b>',P('c',fontSize=9.5,leading=12)),'']],colWidths=[38*mm,76*mm],rowHeights=[8*mm,8*mm]); left.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.8,NAVY),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#faf5f3')),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
        right=[Paragraph('<b>Roll No.</b>',P('r',fontSize=8.5,leading=10,textColor=NAVY,alignment=0)),rb]
        box=Table([[left,right]],colWidths=[130.4*mm,49.6*mm]); box.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(1,0),(1,0),0),('ALIGN',(1,0),(1,0),'RIGHT')]))
        el+=[box,Spacer(1,4),Paragraph('<b>Instructions:</b> Write your answers on separate answer sheets. Attempt as directed. Marks are shown against each question.',NOTE)]
    return el+[Spacer(1,sp(6))]
def txt(s,style): return [Paragraph(fx(l),style) if l.strip() else Spacer(1,5) for l in s.split('\n')]
def item_q(it,lab,style,width):
    if it.get('ur'):
        t=Table([[Paragraph('<b>%s</b>'%lab,Q),ms.urdu_lines(it['q'],width,ms.URD.fontSize)]],colWidths=[14*mm,W-2*M-14*mm]); t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
        return [t]
    return [Paragraph('<b>%s</b>&nbsp;&nbsp;%s'%(lab,fx(it['q']).replace('&amp;nbsp;','&nbsp;').replace('\n','<br/>')),QS)] if (lab or it['q']) else []
def story(d,key,sp):
    S=header(d,key,sp); w=(W-2*M)-20*mm
    for sec in d['sections']:
        if sec.get('or'): S+= [Spacer(1,sp(2)),Paragraph('<b>(OR)</b>',P('or',fontName='AB',fontSize=10.5,alignment=TA_CENTER,textColor=NAVY)),Spacer(1,sp(2))]
        hd=[bar(sec['head'],sec.get('marks','')),Spacer(1,sp(5))]
        if sec.get('intro'): hd+=txt(sec['intro'],ParagraphStyle('in',parent=Q,leftIndent=12,rightIndent=12,borderPadding=4))+[Spacer(1,sp(6))]
        S.append(KeepTogether(hd))
        for i,it in enumerate(sec['items']):
            lab=LAB[sec.get('style','none')](i); blk=[] if it['q'].strip() in sec['head'] else item_q(it,lab,QS,w)
            if key and it.get('a'): blk+=[Paragraph('<b>Ans.</b>',ANS)]+txt(it['a'],ANS)
            blk.append(Spacer(1,sp(4) if not key else 6)); S.append(KeepTogether(blk))
    if not key: S+=[Spacer(1,sp(5)),Paragraph('<b>Good Luck!</b>',P('e',fontSize=9,alignment=TA_CENTER,textColor=GREY))]
    return S
def make(name):
    d=json.load(open(SRC+name+'.json',encoding='utf-8')); os.makedirs(OUT,exist_ok=True)
    for k in (1.0,.96,.92,.88,.84,.8):
        sp=ms.scale(k); build(OUT+name+'-test.pdf',d['title'],'English Skill Test',story(d,False,sp),'English Skill Test')
        import pymupdf; pages=len(pymupdf.open(OUT+name+'-test.pdf'))
        if pages==1: break
    sp=ms.scale(1.0); build(OUT+name+'-key.pdf',d['title'],'Marking Scheme · Teacher copy',story(d,True,sp),'Marking Scheme · Teacher copy')
    print(name,'ok, test pages',pages,'scale',k)
if __name__=='__main__':
    names=sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(SRC+'*.json'))
    for n in names: make(n)
