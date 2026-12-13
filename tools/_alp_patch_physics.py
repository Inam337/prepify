# One-off: replace Physics questions outside the PECTAA Smart Syllabus 2026-27 (in place, same positions)
import json,sys
def L(p): return json.load(open(p,encoding='utf-8'))
def W(p,d): json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# ---- MCQs: (chapter, 1-based index) -> new question
MCQ={
(1,38):dict(q="The number of significant figures in 0.0450 m is:",o=["2","3","4","5"],a=1,src="Chapter - Significant figures",why="Leading zeros are not significant; 4, 5 and the trailing 0 after the decimal digits are significant, so there are 3."),
(3,8):dict(q="A net force of 6 N acts on a body of mass 2 kg. Its acceleration is:",o=["12 m s^-2","0.33 m s^-2","3 m s^-2","4 m s^-2"],a=2,src="Chapter - Newton's second law",why="a = F / m = 6 / 2 = 3 m s^-2."),
(3,9):dict(q="Compared with rolling friction, sliding friction is generally:",o=["smaller","equal","zero","greater"],a=3,src="Chapter - Friction",why="Rolling friction is much smaller than sliding friction."),
(3,19):dict(q="A force of 10 N acts on a body for 2 s. The impulse of the force is:",o=["5 N s","20 N s","12 N s","0.2 N s"],a=1,src="Chapter - Impulse",why="Impulse = F x t = 10 x 2 = 20 N s."),
(7,1):dict(q="The SI unit of temperature is the:",o=["degree Celsius","kelvin","degree Fahrenheit","joule"],a=1,src="Chapter - 7.3",why="The SI unit of temperature is the kelvin (K)."),
(7,2):dict(q="On the Celsius scale, the number of equal divisions between the ice point and the steam point is:",o=["180","273","100","212"],a=2,src="Chapter - 7.3",why="The ice point is 0 degrees C and the steam point is 100 degrees C, so there are 100 divisions."),
(7,3):dict(q="Heat is a form of energy, so its SI unit is the:",o=["watt","joule","newton","kelvin"],a=1,src="Chapter - 7.2",why="Heat is energy in transit and is measured in joules."),
}
for (c,i),q in MCQ.items():
    p='docs/mcqs/ch%02d.json'%c; d=L(p); d['questions'][i-1]=q; W(p,d)
SHORT={
(1,5):("Why is it better to place the object close to the metre scale while measuring its length?","Close to the scale, the eye can be placed directly above the mark and the object touches the scale, so parallax error (the apparent shift of the object against the scale when seen from an angle) is avoided and the reading is accurate."),
(1,7):("The end of a metre scale is worn out. How will you find the length of a pencil with it?","Place one end of the pencil at a clear full mark of the scale (for example 1.0 cm) instead of the worn end, read the position of the other end, and subtract the starting reading from it."),
(1,8):("It is difficult to locate the meniscus in a wider vessel. Why?","In a wide vessel the liquid surface is almost flat and the curvature of the meniscus is confined to the edges and spread over a large area, so its lowest point cannot be located easily. In a narrow measuring cylinder the meniscus is clear."),
(2,6):("Define average speed and write its formula.","Average speed is the total distance covered divided by the total time taken: average speed = total distance / total time."),
(2,7):("What is free fall? State the value of g used in this book.","Free fall is the motion of a body under the action of gravity alone (air resistance neglected). Near the Earth's surface the free fall acceleration is taken as g = 10 m s^-2 in this book."),
(2,8):("Define acceleration and write its SI unit.","Acceleration is the time rate of change of velocity: a = (vf - vi) / t. Its SI unit is metre per second squared (m s^-2)."),
(3,5):("What is inertia? Give one example.","Inertia is the property of a body by which it resists any change in its state of rest or of uniform motion in a straight line. Example: passengers lean forward when a moving bus stops suddenly."),
(3,6):("What is friction? Name its two types.","Friction is the force that opposes the relative motion between two surfaces in contact. Its types are static friction (before motion starts) and kinetic (sliding or rolling) friction (during motion)."),
(3,8):("Differentiate between mass and weight.","Mass is the quantity of matter in a body; it is constant everywhere and measured in kg. Weight is the force with which the Earth attracts the body, w = m g; it changes with place and is measured in newton."),
(4,4):("What is a couple? Give two examples.","A couple is a pair of equal and opposite parallel forces, with different lines of action, that produces a turning effect only. Examples: turning a steering wheel, turning a tap with two fingers."),
(4,6):("What is meant by centripetal force? Give two examples.","The centripetal force is the force that keeps a body moving in a circle; it is directed towards the centre. Examples: tension in the string of a whirled stone, the Earth's gravitational pull on the Moon."),
(5,3):("Differentiate between kinetic energy and potential energy.","Kinetic energy is the energy a body has due to its motion (1/2 m v^2). Potential energy is the energy a body has due to its position or state (for example m g h at height h)."),
(5,5):("What is one horse-power (hp) in watts?","One horse-power is equal to 746 watts."),
(6,5):("Define density and write its SI unit.","Density is the mass per unit volume of a substance: rho = m / V. Its SI unit is kilogram per cubic metre (kg m^-3)."),
(7,7):("Why is mercury usually preferred to alcohol as a thermometric liquid?","Mercury is opaque and shiny so it is easily seen, it is a good conductor of heat, expands uniformly, does not wet the glass and has a wide liquid range (-39 C to 357 C). Alcohol is colourless and must be coloured and boils at only 78 C."),
(8,4):("Name one method of demagnetising a magnet.","A magnet can be demagnetised by hammering it, by heating it strongly, or by placing it in a solenoid carrying alternating current and slowly withdrawing it."),
(9,6):("Describe three jobs that need the use of scientific knowledge.","A doctor uses physics (X-rays, ultrasound) to diagnose disease; an engineer uses mechanics and materials science to design bridges and machines; a pilot uses the physics of motion and forces to fly an aircraft safely."),
(9,10):("What is meant by a prediction in the scientific method? Give an example.","A prediction is a statement about what will happen under given conditions, made on the basis of a hypothesis. Example: \"If I do not study for this test, I will not get a good grade.\""),
(9,12):("Differentiate between a hypothesis and a theory.","A hypothesis is a proposed explanation that can be tested. A theory is a hypothesis that has been tested many times by experiments and is generally accepted as a well-supported explanation."),
(9,13):("Define space and time in physics.","Space is the boundless three-dimensional extent in which objects and events have position and direction. Time is the continuous measure of the duration between events."),
}
LONG={
(1,3,0):("Describe how a micrometer screw gauge is used to measure the diameter of a wire.","The screw gauge has a U-shaped frame with an anvil and a spindle, a sleeve with a main scale (1 mm steps) and a thimble with a circular scale of 100 divisions (least count 0.01 mm). First find the zero error. Place the wire between the anvil and the spindle and close the gap with the ratchet until it clicks. Reading = sleeve (main scale) reading + circular scale division x 0.01 mm. Apply the zero error correction to get the true diameter."),
(2,3,1):("Write the three equations of motion for uniformly accelerated motion and state the meaning of each symbol.","vf = vi + a t;  S = vi t + 1/2 a t^2;  2 a S = vf^2 - vi^2. Here vi is the initial velocity, vf the final velocity, a the uniform acceleration, t the time taken and S the distance covered. The equations are used for a body moving with constant acceleration."),
(6,3,0):("State Hooke's law and explain it with the help of a force-extension graph.","Hooke's law: within the elastic limit, the extension produced in a spring is directly proportional to the applied force, F = k x, where k is the spring constant (N m^-1). The force-extension graph is a straight line through the origin; its slope gives k. Beyond the elastic limit the graph curves and the spring does not return to its original length."),
(6,3,1):("What is pressure? How does it depend on force and area? Give two examples.","Pressure is the force acting normally per unit area: P = F / A; its SI unit is the pascal (N m^-2). For a given force, pressure is greater when the area is smaller and smaller when the area is larger. Examples: a sharp knife cuts easily because of its small edge area; wide tyres of a tractor exert less pressure on the soil."),
(7,3,0):("Describe the working of a thermocouple thermometer.","A thermocouple consists of two wires of different metals joined at two junctions. One junction is kept at a known (reference) temperature and the other is placed at the temperature to be measured. Because of the temperature difference, a small electric current flows in the circuit; the current (or voltage) is read on a meter that is calibrated to show temperature. It is used for very high and very low temperatures."),
}
NUM={
(1,2):("Calculate the number of seconds in (a) a week (b) a month of 30 days and state your answers using SI prefixes.","(a) 7 x 24 x 3600 = 604 800 s = 604.8 ks.  (b) 30 x 24 x 3600 = 2 592 000 s = 2.592 Ms.","Numerical 1.1"),
(5,1):("A force of 10 N moves a body through 4 m in a direction making an angle of 60 degrees with the force. Find the work done.","W = F d cos theta = 10 x 4 x cos 60 = 40 x 0.5 = 20 J.","Chapter - Example 5.2"),
(5,2):("Find the kinetic energy of a car of mass 1200 kg moving with a speed of 20 m s^-1.","K.E. = 1/2 m v^2 = 1/2 x 1200 x 20 x 20 = 240 000 J = 240 kJ.","Chapter - 5.2"),
(6,3):("Find the pressure of water at a depth of 10 m. (Density of water = 1000 kg m^-3, g = 10 m s^-2.)","P = h rho g = 10 x 1000 x 10 = 1.0 x 10^5 Pa.","Chapter - 6.5"),
(7,3):("Convert 104 degrees F into the Celsius and Kelvin scales.","T(C) = (T(F) - 32) x 5/9 = (104 - 32) x 5/9 = 40 C. T(K) = 40 + 273 = 313 K.","Chapter - Example 7.1"),
}
for c in range(1,10):
    p='docs/subjective/ch%02d.json'%c; d=L(p); ch=False
    for (cc,i),(q,a) in SHORT.items():
        if cc==c: d['short'][i-1]={'q':q,'a':a}; ch=True
    for (cc,li,pi),(q,a) in LONG.items():
        if cc==c: pt=d['long'][li-1]['parts'][pi]; pt['q']=q; pt['a']=a; ch=True
    for (cc,i),(q,a,s) in NUM.items():
        if cc==c: d['numerical'][i-1]={'q':q,'m':4,'src':s,'a':a}; ch=True
    if ch: W(p,d)
print('patched')
