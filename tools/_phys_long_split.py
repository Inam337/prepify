# One-off: restructure physics subjective JSON (ch01-07): long Q = (a) theory + (b) numerical; drop separate numerical section.
import json,sys
R='docs/subjective/ch%02d.json'
# per chapter: 3 entries (theory source, numerical index). theory source = [(long_i,part_j),...] ; merged q text if >1 source
SPEC={
1:[([(0,0)],None,1),([(1,0),(1,1)],'Give three examples of derived units in SI and describe briefly how they are derived from base units.',2),([(2,0)],None,0)],
2:[([(1,0)],None,0),([(2,1)],None,1),([(2,0)],None,2)],
3:[([(0,0)],None,0),([(1,1)],None,1),([(1,0)],None,2)],
4:[([(0,1)],None,2),([(1,0),(1,1)],'State and explain the first and second conditions of equilibrium.',0),([(2,1)],None,1)],
5:[([(0,0),(0,1)],'What is meant by kinetic energy? State its unit and describe how it is determined.',1),([(1,0),(1,1)],'State the law of conservation of energy and explain it with the example of a body falling from a certain height.',0),([(2,0)],None,2)],
6:[([(2,1)],None,2),([(2,0)],None,4),([(0,0),(0,1)],'Describe Pascal\'s law and state its applications with examples.',3)],
7:[([(0,0),(0,1)],'Name the three scales used for measuring temperature, give their fixed points and the relations for converting temperature from one scale to another.',0),([(2,0)],None,1),([(2,1)],None,2)],
}
for n,spec in SPEC.items():
    d=json.load(open(R%n,encoding='utf-8')); L=d['long']; N=d['numerical']; new=[]
    for srcs,q,ni in spec:
        ps=[L[i]['parts'][j] for i,j in srcs]
        t={'q':q or ps[0]['q'],'m':4,'a':' '.join(p['a'] for p in ps)}
        x=dict(N[ni]); x['m']=4; x['num']=True
        new.append({'parts':[t,x]})
    d['long']=new; d['numerical']=[]
    json.dump(d,open(R%n,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(n,[ (s[2]+1) for s in spec])
