"""Build MCQ test+key and subjective paper+marking scheme PDFs for 9th Biology / Chemistry / English.
Usage: python tools/mk_other.py bio|chem|eng [n ...]   (all units if none given)
Reads docs/<s>/<s>_chNN.json (MCQs) and docs/<s>/subj/chNN.json (subjective). Output: assets/papers/9-<subject>/"""
import sys, os, json, re, inspect, shutil, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mk_subjective as ms
import mk_maths as mm
CFGS={
 'bio': dict(name='Biology',title='BIOLOGY  (CLASS 9th)',unit='Chapter',dir='bio',pre='bio_ch',sub='ch',ids=list(range(1,11)),out='9-biology',time='30 Minutes'),
 'chem':dict(name='Chemistry',title='CHEMISTRY  (CLASS 9th)',unit='Chapter',dir='chem',pre='chem_ch',sub='ch',ids=list(range(1,12)),out='9-chemistry',time='25 Minutes'),
 'eng': dict(name='English',title='ENGLISH  (CLASS 9th)',unit='Unit',dir='eng',pre='eng_u',sub='u',ids=[1,2,3,4,6,7,9,11],out='9-english',time='20 Minutes'),
}
def run(key,ids):
    c=CFGS[key]; root=ms.ROOT
    out=root+'/assets/papers/'+c['out']+'/'; os.makedirs(out,exist_ok=True)
    tmp=tempfile.mkdtemp(); os.makedirs(tmp+'/mcqs')
    for n in c['ids']:
        f='%s/docs/%s/%s%02d.json'%(root,c['dir'],c['pre'],n)
        if os.path.exists(f): shutil.copy(f,tmp+'/mcqs/ch%02d.json'%n)
    ms.SUBJ_TITLE=c['title']
    # MCQ test + key: reuse mk_maths.make_mcq with patched paths / labels
    mm.SRC=tmp+'/'; mm.OUT=out
    src=inspect.getsource(mm.make_mcq).replace("'Mathematics Class 9 - Chapter %d: %s'%(n,d['title'])","'%s Class 9 - %s %d: %s'%(NAME,UNIT,n,d['title'])").replace("'40 Minutes'","TIME").replace("'<b>Chapter %d:</b> %s'%(n,fx(title))","'<b>%s %d:</b> %s'%(UNIT,n,fx(title))")
    g=dict(mm.__dict__); g.update(NAME=c['name'],UNIT=c['unit'],TIME=c['time'])
    # info_table lives in mm and has the Chapter label; patch it too
    isrc=inspect.getsource(mm.info_table).replace("'<b>Chapter %d:</b> %s'%(n,fx(title))","'<b>%s %d:</b> %s'%(UNIT,n,fx(title))")
    exec(isrc,g); exec(src,g); g['info_table'].__globals__.update(g)
    ms.CFG.update(src=root+'/docs/%s/subj/%s%%02d.json'%(c['dir'],c['sub']),out=out,name=c['name'],unit=c['unit'],fn='ch%02d')
    for n in ids:
        if os.path.exists(tmp+'/mcqs/ch%02d.json'%n): g['make_mcq'](n)
        if os.path.exists(ms.CFG['src']%n): ms.make(n)
        else: print('no subjective json for',n)
    shutil.rmtree(tmp)
if __name__=='__main__':
    k=sys.argv[1]; ids=[int(a) for a in sys.argv[2:]] or CFGS[k]['ids']; run(k,ids)
