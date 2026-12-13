# Removal list: questions outside the PECTAA Smart Syllabus (ALP) 2026-27

Source: PECTAA Notification No. PECTAA/C&C Unit/2026/1238 dated 06.11.2026 (Annex-A, Physics-9 and Mathematics-9, Annual Exam 2027).
Checked against: `docs/mcqs`, `docs/subjective` (Physics) and `docs/maths/mcqs`, `docs/maths/subjective` (Maths).

**Finding:** the Physics and Maths exclusion lists in this notification are identical to the 2025-26 BISERWP lists already used.
The slips below are in questions that were already in the banks, mostly the Physics short/long/numerical banks, which were never checked against the list.
Physics numbers refer to the book exercise numbers used in the notification. Item numbers are 1-based positions in our JSON banks.

Physics chapter 1: the notification calls "Errors in measurements" 1.8 but its pages (18-19) match the book's 1.9. Zero error and parallax error are in 1.5 (length instruments), so they are kept.

---

## PHYSICS: REMOVE

### MCQs (chapter JSON `docs/mcqs/chNN.json`, Forms: one per chapter)
| Ch | MCQ # | Question (start) | Why excluded |
|---|---|---|---|
| 1 | 38 | Which instrument can measure both the internal diameter of a test tube and the depth of a beaker? | CRQ 1.10 is deleted |
| 3 | 8 | The value of the constant of gravitation G is: | 3.2 Fundamental forces (p55-56) |
| 3 | 9 | According to Newton's law of gravitation, the force between two masses... | 3.2 Fundamental forces (p55-56) |
| 3 | 19 | Action and reaction forces never balance each other because they: | CRQ 3.3 is deleted |
| 7 | 1 | Plasma, the fourth state of matter, is a gas in which most atoms are: | 7.1 Kinetic molecular theory incl. plasma (p149-150) |
| 7 | 2 | Which of the following is in the plasma state? | same |
| 7 | 3 | Plasma is a good conductor of electricity because it contains: | same |

### Short questions (subjective bank, `short`)
| Ch | Short # | Question | Why excluded |
|---|---|---|---|
| 1 | 5 | Which SI unit will you use to express the height of your desk? | Short 1.5 deleted |
| 1 | 7 | What is meant by: (a) 5 pm (b) 15 ns (c) 6 µm (d) 5 fs? | Short 1.8 deleted |
| 1 | 8 | (a) For what purpose is a Vernier Callipers used? (b) How is its least count found? | Short 1.9 deleted |
| 2 | 6 | Vector quantities are sometimes written in scalar notation. How is direction indicated? | Short 2.6 deleted |
| 2 | 7 | A body is moving with uniform speed. Will its velocity be uniform? | Short 2.7 deleted |
| 2 | 8 | Is it possible for a body to have acceleration when moving with (i) constant velocity (ii) constant speed? | Short 2.8 deleted |
| 3 | 5 | The force expressed in Newton's second law is a net force. Why is it so? | Short 3.7 deleted |
| 3 | 6 | How can you show that rolling friction is lesser than the sliding friction? | Short 3.8 deleted |
| 3 | 8 | An astronaut walking in space wants to return to his spaceship by firing a hand rocket... | Short 3.10 deleted |
| 4 | 4 | With the help of a diagram, show that the resultant force is zero but the resultant torque is not zero. | Short 4.5 deleted |
| 4 | 6 | How can you prove that the centripetal force always acts perpendicular to velocity? | Short 4.10 deleted |
| 5 | 3 | A force F1 does 5 J of work in 10 s. Another force F2 does 3 J in 5 s. Which delivers greater power? | Short 5.3 deleted |
| 5 | 5 | What is the potential energy of a body of mass m when it is raised through a height h? | Short 5.6 deleted |
| 6 | 5 | What is Hooke's law? Does an object remain elastic beyond the elastic limit? Give reason. | Short 6.6 deleted |
| 7 | 7 | Comment on the statement: "A thermometer measures its own temperature." | CRQ 7.7 deleted |
| 8 | 4 | Which type of magnetic field is formed by a current-carrying long coil? | Short 8.6 deleted |
| 9 | 6 | What is falsifiability concept? How is it important? | Short 9.8 deleted |
| 9 | 10 | Comment: "A theory capable of being proved right but not being proved wrong is not a scientific theory." | CRQ 9.5 deleted |
| 9 | 12 | Explain how a small amount of data cannot prove a prediction is always correct but can prove it is not always correct. | CRQ 9.8 deleted |
| 9 | 13 | What is the relationship between an experiment and a hypothesis? | CRQ 9.9 deleted |

### Long questions (subjective bank, `long`: part a = 4 marks, part b = 4 marks)
| Ch | Long | Part | Question | Why excluded |
|---|---|---|---|---|
| 1 | 3 | a | State the similarities between Vernier Callipers and micrometer screw gauge. | Comprehensive 1.3 deleted (part b, least count, is allowed but belongs with it, so replace both) |
| 2 | 3 | b | How can the equations of motion be applied to bodies moving under gravity? | Comprehensive 2.7 deleted |
| 6 | 3 | a, b | Explain that the atmosphere exerts pressure / its applications (3 examples) | Comprehensive 6.5 deleted |
| 7 | 3 | a | Define heat as energy in transit and state its SI unit. | Short 7.6 deleted |

### Numerical problems (subjective bank, `numerical`)
| Ch | Num # | Problem | Why excluded |
|---|---|---|---|
| 1 | 2 | Light year: distance covered by light in one year (3.0 x 10^8 m/s) | Numerical 1.9 deleted |
| 5 | 1 | Body moves 5 m under 8 N, work 20 J; find the angle | Numerical 5.2 deleted |
| 5 | 2 | Ball of mass 160 g thrown up 20 m; potential energy gained | Numerical 5.5 deleted |
| 6 | 3 | Hydraulic brake: 500 N on 5 cm² piston; pressure and force on 20 cm² piston | Numerical 6.12 deleted |
| 7 | 3 | Ungraduated thermometer, ice/steam points 192 mm apart, thread at 67.2 mm | Numerical 7.5 deleted |

Physics model papers (Morning/Evening) pull from these banks, so any removed item that was selected there must be swapped. Morning/Evening MCQ pools and short index ranges (idx 0-2 and 4-6) overlap Ch2 S6/S7 and others.

### Physics: borderline (kept unless you say otherwise)
- Ch5 MCQ 3 (NOT a renewable source of energy): tag is Exercise MCQ 5.9, which is allowed, but the topic touches 5.4/5.5 sources of energy.
- Ch6 Numerical 4 (water barometer height): Numerical 6.6 is allowed, but the topic is 6.7 barometer (deleted).
- Ch3 MCQ 2 (non-contact force): tag MCQ 3.3 allowed, overlaps 3.2 Fundamental forces.

---

## MATHS: REMOVE

| Ch | Item | Question | Why excluded |
|---|---|---|---|
| 9 | MCQ 18 | Larger heptagon, side 1.7x the smaller, area 100 cm² | Exercise 9.2 Q8 deleted |
| 9 | Short 6 | Isosceles trapezoid ABCD, AB=8, CD=4, AE=3, find CE | Exercise 9.1 Q8 deleted |
| 9 | Long 3, part (ii) | Trapezoid AB=8, CD=4, AE=3, find CE (part (i), Example 3, is fine) | Exercise 9.1 Q8 deleted |
| 9 | Long 4, part (iii) | Larger heptagon 1.7x side, find area | Exercise 9.2 Q8 deleted |
| 5 | Short 20 | What is an objective function? | 5.3.2 Max/Min values in feasible solution (p93-94) deleted |
| 12 | Short 20 | Define weighted mean and write its formula. | 12.2.4 Weighted Mean (p234-235) deleted |

### Maths: borderline (kept unless you say otherwise)
- Ch5 MCQ 26 and Short 18 (feasible solution / feasible region): notification deletes "5.3 Feasible Solution, Example 6 (p91-92)". It is unclear whether the definition is deleted or only Example 6.
- Ch13 MCQ 26 and 27 (expected frequency): the topic is 13.6 (deleted), but both are Review Exercise 13 Q1(iii)/(iv), which are allowed.
- Ch1 Section 1.1.1/1.1.2 MCQs: "1.1 Introduction to Real Numbers, p1-3" is deleted. These are definitions, so I assumed the deleted part is only the intro text.

Everything else checked clean: all Review Exercise Q1 items, exercise question numbers, examples and sub-parts (e.g. Review 6 Q3(i),(ii) are allowed; only (iii)-(vi) are deleted).
