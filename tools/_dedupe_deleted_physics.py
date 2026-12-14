# One-off: replace Physics bank items that repeat questions on the user's "Physics deleted questions" list
import json
def L(p): return json.load(open(p,encoding='utf-8'))
def W(p,d): json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
MCQ={
(5,17):dict(q="Water stored behind a dam possesses:",o=["kinetic energy","potential energy","no energy","sound energy"],a=1,src="Chapter - 5.2",why="Water at a height has energy due to its position, which is potential energy."),
(5,23):dict(q="The work done is zero when the angle between the force and the displacement is:",o=["0 degrees","45 degrees","90 degrees","180 degrees"],a=2,src="Chapter - 5.1",why="W = F d cos(theta) and cos 90 = 0."),
(6,35):dict(q="A force of 600 N acts on an area of 0.3 m^2. The pressure is:",o=["180 Pa","2000 Pa","200 Pa","1800 Pa"],a=1,src="Chapter - 6.4",why="P = F / A = 600 / 0.3 = 2000 Pa."),
(6,39):dict(q="A solid of mass 200 g has a volume of 50 cm^3. Its density is:",o=["0.25 g cm^-3","4 g cm^-3","10 g cm^-3","150 g cm^-3"],a=1,src="Chapter - 6.2",why="Density = mass / volume = 200 / 50 = 4 g cm^-3."),
(3,9):dict(q="The force of friction always acts:",o=["in the direction of motion","opposite to the relative motion","perpendicular to the surface only","at 45 degrees to the motion"],a=1,src="Chapter - Friction",why="Friction opposes the relative motion between the surfaces."),
(3,27):dict(q="The weight of a body of mass 5 kg (g = 10 m s^-2) is:",o=["0.5 N","5 N","50 N","500 N"],a=2,src="Chapter - Weight",why="w = m g = 5 x 10 = 50 N."),
(7,6):dict(q="Heat flows from one body to another when the two bodies have different:",o=["masses","volumes","temperatures","shapes"],a=2,src="Chapter - 7.2",why="Heat flows from the body at higher temperature to the body at lower temperature."),
(4,4):dict(q="The centre of gravity of a uniform metre rule lies at its:",o=["one end","50 cm mark","25 cm mark","75 cm mark"],a=1,src="Chapter - 4.9",why="For a uniform rod the centre of gravity is at its midpoint, the 50 cm mark."),
}
for (c,i),q in MCQ.items():
    p='docs/mcqs/ch%02d.json'%c; d=L(p); d['questions'][i-1]=q; W(p,d)
p='docs/subjective/ch06.json'; d=L(p)
d['numerical'][2]['q']="A force of 600 N acts normally on an area of 0.3 m^2. Calculate the pressure."
d['numerical'][2]['a']="P = F / A = 600 / 0.3 = 2000 Pa = 2.0 x 10^3 Pa."
d['long'][2]['parts'][0]['q']="Derive an expression for the pressure at a depth h in a liquid of density rho."
d['long'][2]['parts'][0]['a']="Consider a vertical column of liquid of height h and base area A. Its volume is V = A h, so its mass is m = rho A h and its weight is F = m g = rho A h g. This weight acts on the base area A, so the pressure is P = F / A = rho g h. Hence pressure in a liquid increases with depth and with density, and is the same at all points at the same depth."
W(p,d)
p='docs/subjective/ch01.json'; d=L(p)
d['long'][2]['parts'][1]['q']="What are significant figures? State the rules for counting them with examples."
d['long'][2]['parts'][1]['a']="Significant figures are all the digits in a measurement that are known reliably plus the first uncertain digit. Rules: (i) all non-zero digits are significant (345 has 3); (ii) zeros between non-zero digits are significant (2005 has 4); (iii) leading zeros are not significant (0.0045 has 2); (iv) trailing zeros after the decimal point are significant (3.20 has 3); (v) trailing zeros in a whole number without a decimal point are not counted unless stated (1500 has 2)."
W(p,d)
print('ok')
