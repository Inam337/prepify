# Chemistry 9 - Microsoft Forms links (20 MCQs + 3 Student Info each)

| Ch | Title | Form link |
|---|---|---|
| 1 | States of Matter and Phase Changes | https://forms.cloud.microsoft/r/wtnS4DDPs6 |
| 2 | Atomic Structure | https://forms.cloud.microsoft/r/B3w7RQs0Uk |
| 3 | Chemical Bonding | https://forms.cloud.microsoft/r/Zjc1ZJKjGr |
| 4 | Stoichiometry | https://forms.cloud.microsoft/r/FZ6A9ZVuq8 |
| 5 | Energetics | https://forms.cloud.microsoft/r/HbJ5kjqAAf |
| 6 | Equilibria | https://forms.cloud.microsoft/r/390sYunC32 |
| 7 | Acid Base Chemistry | https://forms.cloud.microsoft/r/KUj3pJurCP |
| 8 | Periodic Table and Periodicity | https://forms.cloud.microsoft/r/xK7cPnfGKA |
| 9 | Group Properties and Elements | https://forms.cloud.microsoft/r/FQUdN5JM2y |
| 10 | Environmental Chemistry | https://forms.cloud.microsoft/r/1UFbg9WErJ |
| 11 | Hydrocarbons | https://forms.cloud.microsoft/r/0yz5YUwxfu |

Chapters 12 and 13 are fully deleted from the syllabus, so they have no quiz.

## Notes
- Source files: `chem_chNN_src.py`; generator: `tools/mk_chem_mcq.py N`.
- Forms importer pitfalls found: a question made of two sentences ending with a chemical formula (Ch4 Q3) was split into a stub text question plus the real one, and unicode super/subscripts (Ch8, Ch9) were converted to ASCII (ns^2). After import, check that the form has exactly 20 questions before adding the Student Info questions.
- Exercise-MCQ answers are not printed in the book; several were inferred (see the subagent judgement calls in the session): Ch1 iii/v/viii, Ch3 ii/vii/viii, Ch5 i, Ch6 i/vi/viii, Ch7 i/ii/vi, Ch9 vi/vii, Ch11 vii and the ethanol question. Spot-check these against the book.
