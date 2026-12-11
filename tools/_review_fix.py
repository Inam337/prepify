# -*- coding: utf-8 -*-
import re,sys
NEW={
3:[("The set builder form of the set with elements 1, 1/3, 1/5, 1/7 and so on is:","{x : x = 1/(2n + 1), n ∈ W}",["{x : x = 1/n, n ∈ W}","{x : x = 1/(n + 1), n ∈ W}","{x : x = 2n + 1, n ∈ W}"],"The denominators 1, 3, 5, 7 are the odd numbers 2n + 1 for n = 0, 1, 2, 3.","Review Exercise 3, Q1(i)")],
5:[("A vertical line divides the plane into:","two half planes",["a left half plane only","a right half plane only","the full plane"],"Every line divides the plane into two half planes.","Review Exercise 5, Q1(iv)"),
   ("The equation formed from a linear inequality is called the:","associated equation",["cubic equation","quadratic equation","feasible region"],"Replacing the inequality sign by = gives the associated (boundary) equation.","Review Exercise 5, Q1(v)"),
   ("The expression 3x + 4 < 0 is a(n):","inequality",["equation","not an inequality","identity"],"It uses the sign <, so it is a linear inequality.","Review Exercise 5, Q1(vi)")],
6:[("The value of tan inverse of 2 in radians is:","1.11",["π/2","3π/2","1.11π"],"tan⁻¹ 2 ≈ 63.43° and 63.43 × π/180 ≈ 1.11 rad.","Review Exercise 6, Q1(i)"),
   ("Which of the following is a valid identity?","cos(π/2 − θ) = sin θ",["cos(π/2 − θ) = cos θ","cos(π/2 − θ) = sec θ","cos(π/2 − θ) = cosec θ"],"The cosine of the complement of θ equals sin θ.","Review Exercise 6, Q1(viii)"),
   ("The value of cos²(100π) + sin²(100π) is:","1",["2","3","4"],"cos²θ + sin²θ = 1 for every angle θ.","Review Exercise 6, Q1(x)")],
7:[("The equation of a straight line in the slope-intercept form is written as:","y = c + mx",["y = m(x + c)","y − y1 = m(x − x1)","ax + by + c = 0"],"y = mx + c (same as y = c + mx) where m is the gradient and c the y-intercept.","Review Exercise 7, Q1(i)"),
   ("The gradients of two parallel lines are:","equal",["zero","negative reciprocals of each other","always undefined"],"Parallel lines have the same slope.","Review Exercise 7, Q1(ii)"),
   ("If the product of the gradients of two lines is −1, then the lines are:","perpendicular",["parallel","collinear","coincident"],"m1 × m2 = −1 is the condition for perpendicular lines.","Review Exercise 7, Q1(iii)"),
   ("The midpoint of the line segment with end points (−2, 4) and (6, −2) is:","(2, 1)",["(4, 2)","(1, 1)","(0, 0)"],"((−2 + 6)/2, (4 + (−2))/2) = (2, 1).","Review Exercise 7, Q1(v)"),
   ("The line passing through the points (1, 2) and (4, 5) is:","y = x + 1",["y = 2x + 3","y = 3x − 2","y = x + 2"],"m = (5 − 2)/(4 − 1) = 1 and 2 = 1 + c gives c = 1.","Review Exercise 7, Q1(vi)"),
   ("The equation of a line in the point-slope form is:","y − y1 = m(x − x1)",["y = m(x + c)","y = c + mx","ax + by + c = 0"],"Point-slope form uses a point (x1, y1) and the gradient m.","Review Exercise 7, Q1(vii)"),
   ("The line 2x + 3y − 6 = 0 in the slope-intercept form is:","y = −(2/3)x + 2",["y = −(2/3)x − 2","y = (2/3)x + 1","y = (2/3)x − 2"],"3y = −2x + 6, so y = −(2/3)x + 2.","Review Exercise 7, Q1(viii)"),
   ("The equation of a line in the symmetric form is:","(x − x1)/cos α = (y − y1)/sin α = r",["x/a + y/b = 1","y − y1 = m(x − x1)","y = mx + c"],"The symmetric form uses the point (x1, y1), the inclination α and the distance r.","Review Exercise 7, Q1(ix)"),
   ("The equation of a line in the normal form is:","x cos α + y sin α = p",["y = mx + c","x/a + y/b = 1","(x − x1)/cos α = (y − y1)/sin α"],"Normal form: x cos α + y sin α = p, where p is the perpendicular distance from the origin.","Review Exercise 7, Q1(x)")],
9:[("If two polygons are similar, then:","their corresponding angles are equal",["their areas are equal","their volumes are equal","their corresponding sides are equal"],"Similar polygons have equal corresponding angles and proportional corresponding sides.","Review Exercise 9, Q1(i)"),
   ("The ratio of the areas of two similar polygons is:","equal to the square of the ratio of their corresponding sides",["equal to the ratio of their perimeters","equal to the cube of the ratio of their corresponding sides","equal to the sum of their corresponding sides"],"Area ratio = (side ratio)².","Review Exercise 9, Q1(ii)")],
10:[("The equation x = 5 represents:","a line parallel to the y-axis",["the x-axis","the y-axis","a line parallel to the x-axis"],"Every point on x = 5 has the same x-coordinate, so the line is vertical.","Review Exercise 10, Q1(i)"),
   ("The slope of the line y = 5x + 3 is:","5",["3","−3","−5"],"In y = mx + c the slope is m = 5.","Review Exercise 10, Q1(ii)"),
   ("The y-intercept of y = −2x − 1 is:","−1",["−2","2","1"],"Put x = 0: y = −1.","Review Exercise 10, Q1(iii)"),
   ("The graph of y = x² cuts the x-axis at:","x = 0",["x = 1","x = −1","x = 2"],"y = 0 gives x² = 0, so x = 0 (the origin).","Review Exercise 10, Q1(iv)"),
   ("The graph of y = x² − 9 opens:","upward",["downward","to the left","to the right"],"The coefficient of x² is positive, so the parabola opens upward.","Review Exercise 10, Q1(vii)")],
11:[("The line segment joining the midpoint of a side to the opposite vertex of a triangle is called a:","median",["perpendicular bisector","angle bisector","circle"],"By definition, this segment is a median.","Review Exercise 11, Q1(iv)")],
12:[("A frequency polygon is also drawn by using a:","histogram",["bar graph","set of class boundaries only","set of class limits only"],"Joining the midpoints of the tops of the rectangles of a histogram gives the frequency polygon.","Review Exercise 12, Q1(iv)")],
}
def q(s): return '"'+s.replace('\\','\\\\').replace('"','\\"')+'"'
for n,items in NEW.items():
    p='tools/maths_ch%02d_data.py'%n; L=open(p,encoding='utf-8').read().split('\n')
    a=next(i for i,l in enumerate(L) if re.match(r'\s*M\s*=\s*\[',l))
    b=next(i for i in range(a+1,len(L)) if L[i].strip()==']')
    ent=[i for i in range(a+1,b) if L[i].lstrip().startswith('(')]
    assert len(ent)==30,(n,len(ent))
    present=set(re.findall(r'Q1\(([ivx]+)\)',' '.join(L[i] for i in ent if 'Review Exercise %d'%n in L[i])))
    items=[t for t in items if re.search(r'Q1\(([ivx]+)\)',t[4]).group(1) not in present]
    cand=[i for i in ent if 'Review Exercise' not in L[i]]
    k=len(items); step=len(cand)/k if k else 1
    rm={cand[int(j*step+step/2)] for j in range(k)}
    assert len(rm)==k,(n,k,len(rm))
    new=['('+','.join([q(t[0]),q(t[1]),'['+','.join(q(w) for w in t[2])+']',q(t[3]),q(t[4])])+'),' for t in items]
    L=[l for i,l in enumerate(L) if i not in rm]
    b-=len([i for i in rm if i<b])
    L[b:b]=new
    open(p,'w',encoding='utf-8').write('\n'.join(L)); print(n,'added',k,'removed',k)
