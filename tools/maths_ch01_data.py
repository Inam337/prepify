# -*- coding: utf-8 -*-
"""Writes docs/maths/{mcqs,subjective}/ch01.json  (Maths 9, Unit 1: Real Numbers)"""
import json
T="Real Numbers"
# (question, correct, [3 wrong], explanation, source)
M=[
("A number that can be written in the form p/q, where p and q are integers and q ≠ 0, is called a:","rational number",["irrational number","whole number","natural number"],"This is the definition of a rational number.","Section 1.1.1"),
("The decimal form of 1/8 is 0.125. It is a:","terminating decimal",["non-terminating recurring decimal","non-terminating non-recurring decimal","irrational number"],"A decimal with a finite number of digits is a terminating decimal.","Section 1.1.2"),
("0.333… (3 repeats infinitely) is a:","non-terminating recurring decimal (a rational number)",["terminating decimal","non-terminating non-recurring decimal","irrational number"],"1/3 = 0.333…; recurring decimals are rational numbers.","Section 1.1.2"),
("Which of the following is an irrational number?","3.36788542… (non-terminating, non-recurring)",["0.35","0.444…","3.555…"],"Only a non-terminating, non-recurring decimal is irrational.","Example 1"),
("The set of real numbers R is equal to:","Q ∪ Q′ (union of rational and irrational numbers)",["Q ∩ Q′","Q only","Q′ only"],"R = Q ∪ Q′.","Section 1.1.1"),
("The sum of a rational number and an irrational number is always:","irrational",["rational","an integer","zero"],"Rational + irrational = irrational.","Remember box, 1.1.4"),
("The product of a non-zero rational number and an irrational number is:","irrational",["rational","a natural number","a whole number"],"Non-zero rational × irrational = irrational.","Remember box, 1.1.4"),
("The recurring decimal 0.555… (5 repeating) expressed as p/q is:","5/9",["5/10","1/2","55/100"],"Let x = 0.555…; 10x − x = 5, so 9x = 5 and x = 5/9.","Example 3"),
("A rational number between 2 and 3 is:","5/2",["7/2","1/2","6"],"The average (2 + 3)/2 = 5/2 lies between 2 and 3.","Example 4"),
("The additive identity of real numbers is:","0",["1","−1","there is none"],"a + 0 = a = 0 + a for every real number a.","Section 1.1.5"),
("The multiplicative inverse of 2/5 is:","5/2",["−2/5","−5/2","0"],"(2/5) × (5/2) = 1.","Section 1.1.5"),
("Which real number has no multiplicative inverse?","0",["1","−1","10"],"1/0 is undefined, so 0 has no multiplicative inverse.","Remember box, 1.1.5"),
("a(b + c) = ab + ac is called the:","left distributive property of multiplication over addition",["right distributive property of multiplication over addition","associative property of multiplication","commutative property of addition"],"Here the multiplier a stands on the left of the bracket.","Section 1.1.5"),
("√2 + √3 = √3 + √2 is an example of the:","commutative property w.r.t. addition",["associative property w.r.t. addition","closure property","additive inverse property"],"Changing the order of the terms does not change the sum.","Exercise 1.1, Q4"),
("If a > b and c < 0, then:","ac < bc",["ac > bc","ac = bc","a + c = b + c"],"Multiplying both sides of an inequality by a negative number reverses its sign.","Order properties"),
("The product a^m × a^n is equal to:","a^(m+n)",["a^(mn)","a^(m−n)","a^m + a^n"],"Law of indices: a^m · a^n = a^(m+n).","Section 1.2.1"),
("The value of 8^(2/3) is:","4",["16/3","2","8"],"8^(1/3) = 2, so 8^(2/3) = 2² = 4.","Exercise 1.2, Q2"),
("An irrational radical with a rational radicand is called a:","surd",["monomial","binomial","conjugate"],"This is the definition of a surd, e.g. √5.","Section 1.2.2"),
("The conjugate of the surd √5 + √2 is:","√5 − √2",["√2 − √5","−√5 − √2","√5 × √2"],"The conjugate of √a + √b is √a − √b.","Section 1.2.2"),
("3/(√5 + √2) is equal to:","√5 − √2",["√5 + √2","3(√5 − √2)","(√5 + √2)/3"],"Multiply by the conjugate: 3(√5 − √2)/(5 − 2) = √5 − √2.","Example 8"),
("The number √7 is:","an irrational number",["an integer","a rational number","a natural number"],"7 is not a perfect square, so √7 is irrational.","Review Exercise 1, Q1(i)"),
("Both π and e belong to the set of:","irrational numbers",["natural numbers","integers","rational numbers"],"Both have non-terminating, non-recurring decimals.","Review Exercise 1, Q1(ii)"),
("The square root of a natural number which is not a perfect square is:","an irrational number",["a rational number","a natural number","an integer"],"The square root of a non-square natural number is irrational.","Review Exercise 1, Q1(iii)"),
("The number √3 + √5 is:","an irrational number",["a whole number","an integer","a rational number"],"The sum of two non-similar surds is irrational.","Review Exercise 1, Q1(iv)"),
("For all x ∈ R, x = x is called the:","reflexive property",["transitive property","symmetric property","trichotomy property"],"Every real number is equal to itself: reflexive property.","Review Exercise 1, Q1(v)"),
("For a, b, c ∈ R, the statement a > b and b > c ⇒ a > c is called the:","transitive property",["trichotomy property","additive property","multiplicative property"],"Transitive property of order.","Review Exercise 1, Q1(vi)"),
("If 2^x × 8^x = 64, then the value of x is:","3/2",["3/4","5/6","2/3"],"2^x · 2^(3x) = 2^(4x) = 2^6, so 4x = 6 and x = 3/2.","Review Exercise 1, Q1(vii)"),
("For a, b ∈ R, the statement a = b ⇒ b = a is called the:","symmetric property",["reflexive property","transitive property","additive property"],"Symmetric property of equality.","Review Exercise 1, Q1(viii)"),
("The sum √75 + √27 is equal to:","8√3",["√102","9√3","5√3"],"√75 = 5√3 and √27 = 3√3, so the sum is 8√3.","Review Exercise 1, Q1(ix)"),
("The product (3 + √5)(3 − √5) is a:","rational number",["prime number","odd number","irrational number"],"(3)² − (√5)² = 9 − 5 = 4, which is rational (and even).","Review Exercise 1, Q1(x)"),
]
pos=[2,0,3,1]
qs=[]
for i,(q,c,w,why,src) in enumerate(M):
    k=pos[(i+i//4)%4]; o=list(w); o.insert(k,c); qs.append({"q":q,"o":o,"a":k,"src":src,"why":why})
assert len(qs)==30
json.dump({"chapter":1,"title":T,"questions":qs},open("docs/maths/mcqs/ch01.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
from collections import Counter; print(Counter(q["a"] for q in qs))

short=[
("Define rational numbers. Give two examples.","A number that can be written as p/q, where p and q are integers and q ≠ 0, is called a rational number. Examples: 3/4, −5 (= −5/1), 0.25."),
("Define irrational numbers. Give two examples.","A number that cannot be written as p/q (p, q integers, q ≠ 0) is called an irrational number. Its decimal form is non-terminating and non-recurring. Examples: √2, π."),
("Define a terminating decimal and a non-terminating recurring decimal. Give one example of each.","A decimal with a finite number of digits after the decimal point is a terminating decimal, e.g. 0.375. A decimal in which a digit or block of digits repeats infinitely is a non-terminating recurring decimal, e.g. 0.333…"),
("Write the set of real numbers R in terms of the sets Q and Q′. What does each symbol denote?","R = Q ∪ Q′, where Q is the set of rational numbers and Q′ is the set of irrational numbers. Hence every real number is either rational or irrational."),
("Identify each as rational or irrational: (i) 2.353535…  (ii) 2.236067…  (iii) π  (iv) 0.6","(i) Rational: non-terminating but recurring.\n(ii) Irrational: non-terminating and non-recurring.\n(iii) Irrational: π = 3.14159… never repeats.\n(iv) Rational: a terminating decimal, 0.6 = 3/5."),
("Express 0.7777… and 0.9393… in the form p/q.","Let x = 0.7777…; 10x − x = 7, so x = 7/9.\nLet y = 0.9393…; 100y − y = 93, so 99y = 93 and y = 93/99 = 31/33."),
("Find two rational numbers between 4 and 5.","Average of 4 and 5 = (4 + 5)/2 = 9/2. Average of 9/2 and 5 = (9/2 + 5)/2 = 19/4. Hence 9/2 and 19/4 lie between 4 and 5."),
("Find two rational numbers between 3/5 and 4/5.","Average = (3/5 + 4/5)/2 = 7/10. Average of 7/10 and 4/5 = (7/10 + 8/10)/2 = 3/4. Hence 7/10 and 3/4 lie between 3/5 and 4/5."),
("Is 0 a rational number? Explain.","Yes. 0 can be written as 0/1 = p/q with p = 0, q = 1 ≠ 0, so it satisfies the definition of a rational number."),
("State the trichotomy property of real numbers.","For any two real numbers a and b, exactly one of the following holds: a < b, or a = b, or a > b."),
("Name the property used: (i) 16 + 0 = 16  (ii) 100 × 1 = 100  (iii) √2 + √3 = √3 + √2  (iv) 4 × (5 × 8) = (4 × 5) × 8","(i) Additive identity property.\n(ii) Multiplicative identity property.\n(iii) Commutative property w.r.t. addition.\n(iv) Associative property w.r.t. multiplication."),
("Name the property used: (i) a < b ⇒ a + c < b + c  (ii) ac < bc and c > 0 ⇒ a < b  (iii) ac < bc and c < 0 ⇒ a > b  (iv) a > b or a = b or a < b","(i) Additive property of order.\n(ii) Cancellation (division) property w.r.t. multiplication for c > 0.\n(iii) Multiplicative property of order for c < 0 (inequality reverses).\n(iv) Trichotomy property."),
("Define nth root, radical, index and radicand.","If x^n = a, then x is called an nth root of a, written x = a^(1/n) or ⁿ√a. The symbol √ is called the radical, n is the index of the radical, and a (the number under the radical sign) is the radicand."),
("What is a surd? Is √9 a surd? Is √5 a surd?","An irrational radical with a rational radicand is called a surd. √5 is a surd because it is irrational. √9 = 3 is rational, so it is not a surd."),
("Define a monomial surd, a binomial surd and conjugate surds with examples.","A surd with a single term is a monomial surd, e.g. √5. A surd that is the sum of two monomial surds is a binomial surd, e.g. √3 + √5. Surds √a + √b and √a − √b are conjugate surds of each other; their product is rational."),
("State any four laws of indices.","(i) a^m · a^n = a^(m+n)  (ii) (a^m)^n = a^(mn)  (iii) (ab)^n = a^n b^n  (iv) a^m / a^n = a^(m−n)  (also a^0 = 1)."),
("Simplify: (27)^(2/3) × (16)^(−1/2)","(27)^(2/3) = (3³)^(2/3) = 3² = 9\n(16)^(−1/2) = 1/√16 = 1/4\nProduct = 9 × 1/4 = 9/4."),
("Simplify: (81/16)^(−3/4)","(81/16)^(−3/4) = (16/81)^(3/4) = [(2/3)⁴]^(3/4) = (2/3)³ = 8/27."),
("Rationalize the denominator of 1/(4 + √3).","1/(4 + √3) × (4 − √3)/(4 − √3) = (4 − √3)/(16 − 3) = (4 − √3)/13."),
("Simplify (3 + √5)(3 − √5) and state whether the result is rational or irrational.","(3 + √5)(3 − √5) = 3² − (√5)² = 9 − 5 = 4. The product of conjugate surds is a rational number."),
]
assert len(short)==20
long_=[
("If a = 2/3, b = 3/4 and c = 5/6, verify that: (i) a(b + c) = ab + ac  (ii) (a + b)c = ac + bc.","(i) b + c = 3/4 + 5/6 = 19/12, so LHS = a(b + c) = 2/3 × 19/12 = 19/18.\nab = 2/3 × 3/4 = 1/2 and ac = 2/3 × 5/6 = 5/9, so RHS = 1/2 + 5/9 = 9/18 + 10/18 = 19/18. LHS = RHS.\n(ii) a + b = 2/3 + 3/4 = 17/12, so LHS = (a + b)c = 17/12 × 5/6 = 85/72.\nac = 5/9 and bc = 3/4 × 5/6 = 5/8, so RHS = 5/9 + 5/8 = 40/72 + 45/72 = 85/72. LHS = RHS.","Exercise 1.1 / Review Ex. 1 Q2"),
("If a = 3/4, b = 2/3 and c = 5/6, verify the associative property of real numbers w.r.t. (i) addition  (ii) multiplication.","(i) (a + b) + c = (3/4 + 2/3) + 5/6 = 17/12 + 10/12 = 27/12 = 9/4.\na + (b + c) = 3/4 + (2/3 + 5/6) = 3/4 + 3/2 = 9/4. Equal, so (a + b) + c = a + (b + c).\n(ii) (ab)c = (3/4 × 2/3) × 5/6 = 1/2 × 5/6 = 5/12.\na(bc) = 3/4 × (2/3 × 5/6) = 3/4 × 5/9 = 5/12. Equal, so (ab)c = a(bc).","Review Exercise 1, Q3"),
("Express the recurring decimals as p/q: (i) 0.3737…  (ii) 0.2121…","(i) Let x = 0.3737…; multiply by 100: 100x = 37.3737….\nSubtract: 100x − x = 37, so 99x = 37 and x = 37/99.\n(ii) Let y = 0.2121…; 100y = 21.2121….\nSubtract: 99y = 21, so y = 21/99 = 7/33.","Exercise 1.1, Q3"),
("Simplify using laws of indices: (i) (16x⁴y⁸)^(1/4)  (ii) (27x⁶y³z⁹)^(1/3)","(i) (16x⁴y⁸)^(1/4) = 16^(1/4) · x^(4/4) · y^(8/4) = 2xy².\n(ii) (27x⁶y³z⁹)^(1/3) = 27^(1/3) · x^(6/3) · y^(3/3) · z^(9/3) = 3x²yz³.","Example 7 / Exercise 1.2"),
("Rationalize the denominator and simplify: (i) (6 − 4√2)/(6 + 4√2)  (ii) (√7 − √5)/(√7 + √5)","(i) Multiply by the conjugate (6 − 4√2): (6 − 4√2)² / (36 − 32) = (36 − 48√2 + 32)/4 = (68 − 48√2)/4 = 17 − 12√2.\n(ii) Multiply by (√7 − √5): (√7 − √5)² / (7 − 5) = (12 − 2√35)/2 = 6 − √35.","Exercise 1.2, Q1"),
("If x = 3 + √8, find the value of: (i) 1/x  (ii) x + 1/x  (iii) x − 1/x  (iv) x² + 1/x²","(i) 1/x = 1/(3 + √8) × (3 − √8)/(3 − √8) = (3 − √8)/(9 − 8) = 3 − √8.\n(ii) x + 1/x = (3 + √8) + (3 − √8) = 6.\n(iii) x − 1/x = (3 + √8) − (3 − √8) = 2√8 = 4√2.\n(iv) x² + 1/x² = (x + 1/x)² − 2 = 36 − 2 = 34.","Exercise 1.2, Q3"),
("Find the rational numbers p and q such that (8 − 3√2)/(4 + 3√2) = p + q√2.","Multiply numerator and denominator by (4 − 3√2):\nNumerator: (8 − 3√2)(4 − 3√2) = 32 − 24√2 − 12√2 + 18 = 50 − 36√2.\nDenominator: 16 − 18 = −2.\nSo the expression = (50 − 36√2)/(−2) = −25 + 18√2.\nHence p = −25 and q = 18.","Exercise 1.2, Q4"),
("Simplify: [5·(25)^(n+1) − 25·(5)^(2n)] / [5·(5)^(2n+3) − (25)^(n+1)]","Write 25 = 5². Numerator: 5·5^(2n+2) − 5²·5^(2n) = 5^(2n+3) − 5^(2n+2) = 5^(2n+2)(5 − 1) = 4·5^(2n+2).\nDenominator: 5^(2n+4) − 5^(2n+2) = 5^(2n+2)(25 − 1) = 24·5^(2n+2).\nRatio = 4/24 = 1/6.","Exercise 1.2, Q5"),
]
assert len(long_)==8
json.dump({"chapter":1,"title":T,"time":"1 Hour 30 Minutes","take_short":12,"take_long":4,
 "short":[{"q":q,"a":a} for q,a in short],
 "long":[{"q":q,"a":a,"m":4,"src":s} for q,a,s in long_]},open("docs/maths/subjective/ch01.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# Forms quick-import text + md key
L='ABCD'
with open("docs/maths/mcqs/ch01_import.txt","w",encoding="utf-8") as f:
    for i,q in enumerate(qs,1):
        f.write("%d. %s\n"%(i,q["q"]))
        for j,o in enumerate(q["o"]): f.write("%s. %s\n"%(L[j],o))
        f.write("Answer: %s\n\n"%L[q["a"]])
print("ok")
