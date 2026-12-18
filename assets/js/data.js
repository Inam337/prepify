/* Prepify catalogue.
 * To add a new subject later: copy the "physics" block under the right class,
 * change id/name/icon, fill `chapters`, and set status:"live".
 * Files live under assets/books/ and assets/papers/<class>-<subject>/.
 */
(function () {
  var FORMS = {
    1: "https://forms.cloud.microsoft/r/d4mEpmKJTp",
    2: "https://forms.cloud.microsoft/r/sMkjxqm7bM",
    3: "https://forms.cloud.microsoft/r/VM0msnzwr9",
    4: "https://forms.cloud.microsoft/r/5sSe7dCi8z",
    5: "https://forms.cloud.microsoft/r/gt426MMPRw",
    6: "https://forms.cloud.microsoft/r/RCM0EUxMba",
    7: "https://forms.cloud.microsoft/r/nQd1a91H7X",
    8: "https://forms.cloud.microsoft/r/ngRVwGUqUU",
    9: "https://forms.cloud.microsoft/r/bgpdeBbfGg"
  };
  // [chapter no, title, BISERWP paper MCQs from this chapter]
  var PHY9 = [
    [1, "Physical Quantities and Measurements", 1],
    [2, "Kinematics", 1],
    [3, "Dynamics", 2],
    [4, "Turning Effects of Forces", 2],
    [5, "Work, Energy and Power", 1],
    [6, "Mechanical Properties of Matter", 2],
    [7, "Thermal Properties of Matter", 1],
    [8, "Magnetism", 1],
    [9, "Nature of Science", 1]
  ];
  // 9th Maths – chapters built so far (30 MCQs + 20 short / 8 long subjective each)
  var MFORMS = { 1: "https://forms.cloud.microsoft/r/hMqUyPpVxv", 2: "https://forms.cloud.microsoft/r/BgVPMnuQjd", 3: "https://forms.cloud.microsoft/r/1QRzRC9EYA", 4: "https://forms.cloud.microsoft/r/sJQ5FZqbHC", 5: "https://forms.cloud.microsoft/r/uyizNixQsB", 6: "https://forms.cloud.microsoft/r/0qbu4Kbrg8", 7: "https://forms.cloud.microsoft/r/Tmvd9A3sq1", 9: "https://forms.cloud.microsoft/r/yXhfejf57u", 10: "https://forms.cloud.microsoft/r/SSVy9pRNJU", 11: "https://forms.cloud.microsoft/r/S38FU158cn", 12: "https://forms.cloud.microsoft/r/KH5yNppCHx", 13: "https://forms.cloud.microsoft/r/4eYqHW0zL8" };
  var MATH9 = [[1, "Real Numbers"], [2, "Logarithms"], [3, "Sets"], [4, "Factorization and Algebraic Manipulation"], [5, "Linear Equations and Inequalities"], [6, "Trigonometry"], [7, "Coordinate Geometry"], [9, "Similar Figures"], [10, "Graphs of Functions"], [11, "Loci and Construction"], [12, "Information Handling"], [13, "Probability"]];
  var mbase = "assets/papers/9-maths/";
  var base = "assets/papers/9-physics/";
  var SUBJ = [1, 2, 3, 4, 5, 6, 7, 8, 9]; // chapters whose subjective paper PDF is ready
  function pad(n) { return (n < 10 ? "0" : "") + n; }

  window.PREPIFY = {
    board: "BISE Rawalpindi",
    classes: [
      {
        id: "9", name: "9th Class", short: "9th", subjects: [
          {
            id: "physics", name: "Physics", icon: "⚛️", status: "live",
            book: { title: "Physics 9", publisher: "Punjab Textbook Board (EM, 2025-26)", file: "assets/books/9-physics.pdf", size: "36 MB" },
            chapters: PHY9.map(function (c) {
              return {
                n: c[0], title: c[1], mcqs: 40, boardMcqs: c[2],
                form: FORMS[c[0]],
                paper: base + "ch" + pad(c[0]) + "-test.pdf",
                key: base + "ch" + pad(c[0]) + "-key.pdf",
                subj: SUBJ.indexOf(c[0]) > -1 ? base + "ch" + pad(c[0]) + "-subjective.pdf" : null,
                subjMarks: c[0] <= 7 ? 28 : 40,
                subjNote: c[0] <= 7 ? "short and long questions (theory + numerical)" : null,
                subjKey: SUBJ.indexOf(c[0]) > -1 ? base + "ch" + pad(c[0]) + "-subjective-key.pdf" : null
              };
            }),
            modelPapers: ["Morning", "Evening"].map(function (s) {
              var f = base + "model-" + s.toLowerCase();
              return {
                set: s, label: s + " Session", title: "Model Paper 2026 – " + s + " (Objective 12 MCQs + Subjective 48 marks)",
                paper: f + "-objective.pdf", key: f + "-objective-key.pdf",
                subj: f + "-subjective.pdf", subjKey: f + "-subjective-key.pdf"
              };
            }).concat(["A", "B", "C"].map(function (s) {
              return {
                set: s, title: "Model Paper – Set " + s + " (Objective, 12 MCQs)",
                paper: base + "model-set-" + s.toLowerCase() + ".pdf",
                key: base + "model-set-" + s.toLowerCase() + "-key.pdf"
              };
            }))
          },
          {
            id: "maths", name: "Mathematics", icon: "📐", status: "live", subjNote: "short and long questions",
            book: { title: "Mathematics 9", publisher: "Punjab Textbook Board (EM, 2025-26)", file: "assets/books/9 Maths EM BISEPAKISTAN.pdf", size: "68 MB" },
            chapters: MATH9.map(function (c) {
              return {
                n: c[0], title: c[1], mcqs: 30, boardMcqs: 1,
                form: MFORMS[c[0]],
                paper: mbase + "ch" + pad(c[0]) + "-test.pdf",
                key: mbase + "ch" + pad(c[0]) + "-key.pdf",
                subj: mbase + "ch" + pad(c[0]) + "-subjective.pdf",
                subjKey: mbase + "ch" + pad(c[0]) + "-subjective-key.pdf"
              };
            }),
            modelPapers: ["Morning", "Evening"].map(function (s) {
              var f = mbase + "model-" + s.toLowerCase();
              return {
                set: s, label: s + " Session", title: "Model Paper 2026 – " + s + " (Objective 15 MCQs + Subjective 60 marks)",
                paper: f + "-objective.pdf", key: f + "-objective-key.pdf",
                subj: f + "-subjective.pdf", subjKey: f + "-subjective-key.pdf"
              };
            })
          },
          {
            id: "chemistry", name: "Chemistry", icon: "🧪", status: "live", subjNote: "short and long questions",
            book: { title: "Chemistry 9", publisher: "Punjab Textbook Board (2025-26)", file: "assets/books/9 Chemistry EM BISEPAKISTAN (1).pdf", size: "54 MB" },
            chapters: [
              { n: 1, title: "States of Matter and Phase Changes", mcqs: 20, form: "https://forms.cloud.microsoft/r/wtnS4DDPs6", paper: "assets/papers/9-chemistry/ch01-test.pdf", key: "assets/papers/9-chemistry/ch01-key.pdf", subj: "assets/papers/9-chemistry/ch01-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch01-subjective-key.pdf", subjMarks: 28 },
              { n: 2, title: "Atomic Structure", mcqs: 20, form: "https://forms.cloud.microsoft/r/B3w7RQs0Uk", paper: "assets/papers/9-chemistry/ch02-test.pdf", key: "assets/papers/9-chemistry/ch02-key.pdf", subj: "assets/papers/9-chemistry/ch02-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch02-subjective-key.pdf", subjMarks: 28 },
              { n: 3, title: "Chemical Bonding", mcqs: 20, form: "https://forms.cloud.microsoft/r/Zjc1ZJKjGr", paper: "assets/papers/9-chemistry/ch03-test.pdf", key: "assets/papers/9-chemistry/ch03-key.pdf", subj: "assets/papers/9-chemistry/ch03-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch03-subjective-key.pdf", subjMarks: 28 },
              { n: 4, title: "Stoichiometry", mcqs: 20, form: "https://forms.cloud.microsoft/r/FZ6A9ZVuq8", paper: "assets/papers/9-chemistry/ch04-test.pdf", key: "assets/papers/9-chemistry/ch04-key.pdf", subj: "assets/papers/9-chemistry/ch04-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch04-subjective-key.pdf", subjMarks: 28 },
              { n: 5, title: "Energetics", mcqs: 20, form: "https://forms.cloud.microsoft/r/HbJ5kjqAAf", paper: "assets/papers/9-chemistry/ch05-test.pdf", key: "assets/papers/9-chemistry/ch05-key.pdf", subj: "assets/papers/9-chemistry/ch05-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch05-subjective-key.pdf", subjMarks: 28 },
              { n: 6, title: "Equilibria", mcqs: 20, form: "https://forms.cloud.microsoft/r/390sYunC32", paper: "assets/papers/9-chemistry/ch06-test.pdf", key: "assets/papers/9-chemistry/ch06-key.pdf", subj: "assets/papers/9-chemistry/ch06-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch06-subjective-key.pdf", subjMarks: 28 },
              { n: 7, title: "Acid Base Chemistry", mcqs: 20, form: "https://forms.cloud.microsoft/r/KUj3pJurCP", paper: "assets/papers/9-chemistry/ch07-test.pdf", key: "assets/papers/9-chemistry/ch07-key.pdf", subj: "assets/papers/9-chemistry/ch07-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch07-subjective-key.pdf", subjMarks: 28 },
              { n: 8, title: "Periodic Table and Periodicity", mcqs: 20, form: "https://forms.cloud.microsoft/r/xK7cPnfGKA", paper: "assets/papers/9-chemistry/ch08-test.pdf", key: "assets/papers/9-chemistry/ch08-key.pdf", subj: "assets/papers/9-chemistry/ch08-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch08-subjective-key.pdf", subjMarks: 28 },
              { n: 9, title: "Group Properties and Elements", mcqs: 20, form: "https://forms.cloud.microsoft/r/FQUdN5JM2y", paper: "assets/papers/9-chemistry/ch09-test.pdf", key: "assets/papers/9-chemistry/ch09-key.pdf", subj: "assets/papers/9-chemistry/ch09-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch09-subjective-key.pdf", subjMarks: 28 },
              { n: 10, title: "Environmental Chemistry", mcqs: 20, form: "https://forms.cloud.microsoft/r/1UFbg9WErJ", paper: "assets/papers/9-chemistry/ch10-test.pdf", key: "assets/papers/9-chemistry/ch10-key.pdf", subj: "assets/papers/9-chemistry/ch10-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch10-subjective-key.pdf", subjMarks: 28 },
              { n: 11, title: "Hydrocarbons", mcqs: 20, form: "https://forms.cloud.microsoft/r/0yz5YUwxfu", paper: "assets/papers/9-chemistry/ch11-test.pdf", key: "assets/papers/9-chemistry/ch11-key.pdf", subj: "assets/papers/9-chemistry/ch11-subjective.pdf", subjKey: "assets/papers/9-chemistry/ch11-subjective-key.pdf", subjMarks: 28 }
            ],
            modelPapers: [
              { set: "Morning", label: "Morning Session", title: "Model Paper 2026 – Morning (Objective 12 MCQs + Subjective 48 marks)", paper: "assets/papers/9-chemistry/model-morning-objective.pdf", key: "assets/papers/9-chemistry/model-morning-objective-key.pdf", subj: "assets/papers/9-chemistry/model-morning-subjective.pdf", subjKey: "assets/papers/9-chemistry/model-morning-subjective-key.pdf" },
              { set: "Evening", label: "Evening Session", title: "Model Paper 2026 – Evening (Objective 12 MCQs + Subjective 48 marks)", paper: "assets/papers/9-chemistry/model-evening-objective.pdf", key: "assets/papers/9-chemistry/model-evening-objective-key.pdf", subj: "assets/papers/9-chemistry/model-evening-subjective.pdf", subjKey: "assets/papers/9-chemistry/model-evening-subjective-key.pdf" }
            ]
          },
          {
            id: "biology", name: "Biology", icon: "🧬", status: "live", subjNote: "short and long questions",
            book: { title: "Biology 9", publisher: "Punjab Textbook Board (2025-26)", file: "assets/books/9 Biology EM BISEPAKISTAN.pdf", size: "30 MB" },
            chapters: [
              { n: 1, title: "The Science of Biology", mcqs: 30, form: "https://forms.cloud.microsoft/r/Nn0ApU03Pp", paper: "assets/papers/9-biology/ch01-test.pdf", key: "assets/papers/9-biology/ch01-key.pdf", subj: "assets/papers/9-biology/ch01-subjective.pdf", subjKey: "assets/papers/9-biology/ch01-subjective-key.pdf", subjMarks: 28 },
              { n: 2, title: "Biodiversity", mcqs: 30, form: "https://forms.cloud.microsoft/r/7cK1kccr0q", paper: "assets/papers/9-biology/ch02-test.pdf", key: "assets/papers/9-biology/ch02-key.pdf", subj: "assets/papers/9-biology/ch02-subjective.pdf", subjKey: "assets/papers/9-biology/ch02-subjective-key.pdf", subjMarks: 28 },
              { n: 3, title: "The Cell", mcqs: 30, form: "https://forms.cloud.microsoft/r/3Axt0JqWkJ", paper: "assets/papers/9-biology/ch03-test.pdf", key: "assets/papers/9-biology/ch03-key.pdf", subj: "assets/papers/9-biology/ch03-subjective.pdf", subjKey: "assets/papers/9-biology/ch03-subjective-key.pdf", subjMarks: 28 },
              { n: 4, title: "Cell Cycle", mcqs: 30, form: "https://forms.cloud.microsoft/r/Dgp0cqSvPP", paper: "assets/papers/9-biology/ch04-test.pdf", key: "assets/papers/9-biology/ch04-key.pdf", subj: "assets/papers/9-biology/ch04-subjective.pdf", subjKey: "assets/papers/9-biology/ch04-subjective-key.pdf", subjMarks: 28 },
              { n: 5, title: "Tissues, Organs and Organ Systems", mcqs: 30, form: "https://forms.cloud.microsoft/r/1tCewvpiGr", paper: "assets/papers/9-biology/ch05-test.pdf", key: "assets/papers/9-biology/ch05-key.pdf", subj: "assets/papers/9-biology/ch05-subjective.pdf", subjKey: "assets/papers/9-biology/ch05-subjective-key.pdf", subjMarks: 28 },
              { n: 6, title: "Biomolecules", mcqs: 30, form: "https://forms.cloud.microsoft/r/SwtAUdvv43", paper: "assets/papers/9-biology/ch06-test.pdf", key: "assets/papers/9-biology/ch06-key.pdf", subj: "assets/papers/9-biology/ch06-subjective.pdf", subjKey: "assets/papers/9-biology/ch06-subjective-key.pdf", subjMarks: 28 },
              { n: 7, title: "Enzymes", mcqs: 30, form: "https://forms.cloud.microsoft/r/hdbmyc68kU", paper: "assets/papers/9-biology/ch07-test.pdf", key: "assets/papers/9-biology/ch07-key.pdf", subj: "assets/papers/9-biology/ch07-subjective.pdf", subjKey: "assets/papers/9-biology/ch07-subjective-key.pdf", subjMarks: 28 },
              { n: 8, title: "Bioenergetics", mcqs: 30, form: "https://forms.cloud.microsoft/r/EuFaizCey0", paper: "assets/papers/9-biology/ch08-test.pdf", key: "assets/papers/9-biology/ch08-key.pdf", subj: "assets/papers/9-biology/ch08-subjective.pdf", subjKey: "assets/papers/9-biology/ch08-subjective-key.pdf", subjMarks: 28 },
              { n: 9, title: "Plant Physiology", mcqs: 30, form: "https://forms.cloud.microsoft/r/9H3JWm1H4M", paper: "assets/papers/9-biology/ch09-test.pdf", key: "assets/papers/9-biology/ch09-key.pdf", subj: "assets/papers/9-biology/ch09-subjective.pdf", subjKey: "assets/papers/9-biology/ch09-subjective-key.pdf", subjMarks: 28 },
              { n: 10, title: "Reproduction in Plants", mcqs: 30, form: "https://forms.cloud.microsoft/r/GNjrMbqpzc", paper: "assets/papers/9-biology/ch10-test.pdf", key: "assets/papers/9-biology/ch10-key.pdf", subj: "assets/papers/9-biology/ch10-subjective.pdf", subjKey: "assets/papers/9-biology/ch10-subjective-key.pdf", subjMarks: 28 }
            ],
            modelPapers: [
              { set: "Morning", label: "Morning Session", title: "Model Paper 2026 – Morning (Objective 12 MCQs + Subjective 48 marks)", paper: "assets/papers/9-biology/model-morning-objective.pdf", key: "assets/papers/9-biology/model-morning-objective-key.pdf", subj: "assets/papers/9-biology/model-morning-subjective.pdf", subjKey: "assets/papers/9-biology/model-morning-subjective-key.pdf" },
              { set: "Evening", label: "Evening Session", title: "Model Paper 2026 – Evening (Objective 12 MCQs + Subjective 48 marks)", paper: "assets/papers/9-biology/model-evening-objective.pdf", key: "assets/papers/9-biology/model-evening-objective-key.pdf", subj: "assets/papers/9-biology/model-evening-subjective.pdf", subjKey: "assets/papers/9-biology/model-evening-subjective-key.pdf" }
            ]
          },
          { id: "computer", name: "Computer Science", icon: "💻", status: "soon", chapters: [] },
          {
            id: "english", name: "English", icon: "📖", status: "live", subjNote: "short questions + translation / rewriting", unit: "Unit",
            book: { title: "English 9", publisher: "Punjab Textbook Board (2025-26)", file: "assets/books/9 English BISEPAKISTAN.pdf", size: "19 MB" },
            extraBooks: [
              { title: "English Glossary – Idioms, Expressive Words and Spellings (Prepify, from the Grammar book)", publisher: "Prepify", file: "assets/papers/9-english/glossary.pdf", size: "0.3 MB" }
            ],
            modelPapers: [
              { set: "Morning", label: "Morning Session", title: "Model Paper 2026 – Morning (Objective 19 MCQs + Subjective 56 marks)", paper: "assets/papers/9-english/model-morning-objective.pdf", key: "assets/papers/9-english/model-morning-objective-key.pdf", subj: "assets/papers/9-english/model-morning-subjective.pdf", subjKey: "assets/papers/9-english/model-morning-subjective-key.pdf" },
              { set: "Evening", label: "Evening Session", title: "Model Paper 2026 – Evening (Objective 19 MCQs + Subjective 56 marks)", paper: "assets/papers/9-english/model-evening-objective.pdf", key: "assets/papers/9-english/model-evening-objective-key.pdf", subj: "assets/papers/9-english/model-evening-subjective.pdf", subjKey: "assets/papers/9-english/model-evening-subjective-key.pdf" }
            ],
            skillTests: [
              { title: "Poems – Full Test (Daffodils and If)", marks: 30, time: "60 Minutes", paper: "assets/papers/9-english/skills/poem_full-test.pdf", key: "assets/papers/9-english/skills/poem_full-key.pdf" },
              { title: "Translation – Urdu to English (Attempt 40 out of 50)", marks: 40, time: "50 Minutes", paper: "assets/papers/9-english/skills/translation_full-test.pdf", key: "assets/papers/9-english/skills/translation_full-key.pdf" },
              { title: "Letters and Applications – Any 4 out of 7", marks: 32, time: "60 Minutes", paper: "assets/papers/9-english/skills/letter_full-test.pdf", key: "assets/papers/9-english/skills/letter_full-key.pdf" },
              { title: "Passage Comprehension – Any 4 out of 7", marks: 40, time: "90 Minutes", paper: "assets/papers/9-english/skills/passage_full-test.pdf", key: "assets/papers/9-english/skills/passage_full-key.pdf" },
              { title: "Story Writing – Any 4 out of 7", marks: 32, time: "60 Minutes", paper: "assets/papers/9-english/skills/story_full-test.pdf", key: "assets/papers/9-english/skills/story_full-key.pdf" },
              { title: "Idioms and Expressive Words – Full Test (Attempt 30 out of 36)", marks: 30, time: "45 Minutes", paper: "assets/papers/9-english/skills/idioms_full-test.pdf", key: "assets/papers/9-english/skills/idioms_full-key.pdf" },
              { title: "Change the Voice – Full Test (Attempt 30 out of 40)", marks: 30, time: "40 Minutes", paper: "assets/papers/9-english/skills/voice_full-test.pdf", key: "assets/papers/9-english/skills/voice_full-key.pdf" },
              { title: "Idioms, Phrases and Words – Set A", marks: 5, time: "12 Minutes", paper: "assets/papers/9-english/skills/idioms_A-test.pdf", key: "assets/papers/9-english/skills/idioms_A-key.pdf" },
              { title: "Idioms, Phrases and Words – Set B", marks: 5, time: "12 Minutes", paper: "assets/papers/9-english/skills/idioms_B-test.pdf", key: "assets/papers/9-english/skills/idioms_B-key.pdf" },
              { title: "Poem – Summary / Stanza – Set A", marks: 10, time: "25 Minutes", paper: "assets/papers/9-english/skills/poem_A-test.pdf", key: "assets/papers/9-english/skills/poem_A-key.pdf" },
              { title: "Poem – Summary / Stanza – Set B", marks: 10, time: "25 Minutes", paper: "assets/papers/9-english/skills/poem_B-test.pdf", key: "assets/papers/9-english/skills/poem_B-key.pdf" },
              { title: "Letter / Story / Dialogue – Set A", marks: 8, time: "20 Minutes", paper: "assets/papers/9-english/skills/writing_A-test.pdf", key: "assets/papers/9-english/skills/writing_A-key.pdf" },
              { title: "Letter / Story / Dialogue – Set B", marks: 8, time: "20 Minutes", paper: "assets/papers/9-english/skills/writing_B-test.pdf", key: "assets/papers/9-english/skills/writing_B-key.pdf" },
              { title: "Passage Comprehension – Set A", marks: 10, time: "25 Minutes", paper: "assets/papers/9-english/skills/passage_A-test.pdf", key: "assets/papers/9-english/skills/passage_A-key.pdf" },
              { title: "Passage Comprehension – Set B", marks: 10, time: "25 Minutes", paper: "assets/papers/9-english/skills/passage_B-test.pdf", key: "assets/papers/9-english/skills/passage_B-key.pdf" },
              { title: "Translation – Urdu to English – Set A", marks: 5, time: "12 Minutes", paper: "assets/papers/9-english/skills/translation_A-test.pdf", key: "assets/papers/9-english/skills/translation_A-key.pdf" },
              { title: "Translation – Urdu to English – Set B", marks: 5, time: "12 Minutes", paper: "assets/papers/9-english/skills/translation_B-test.pdf", key: "assets/papers/9-english/skills/translation_B-key.pdf" },
              { title: "Change the Voice – Active / Passive – Set A", marks: 5, time: "10 Minutes", paper: "assets/papers/9-english/skills/voice_A-test.pdf", key: "assets/papers/9-english/skills/voice_A-key.pdf" },
              { title: "Change the Voice – Active / Passive – Set B", marks: 5, time: "10 Minutes", paper: "assets/papers/9-english/skills/voice_B-test.pdf", key: "assets/papers/9-english/skills/voice_B-key.pdf" }
            ],
            chapters: [
              { n: 1, title: "The Saviour of Mankind", mcqs: 19, form: "https://forms.cloud.microsoft/r/zNqApUinU3", paper: "assets/papers/9-english/ch01-test.pdf", key: "assets/papers/9-english/ch01-key.pdf", subj: "assets/papers/9-english/ch01-subjective.pdf", subjKey: "assets/papers/9-english/ch01-subjective-key.pdf", subjMarks: 20 },
              { n: 2, title: "Patriotism", mcqs: 19, form: "https://forms.cloud.microsoft/r/F6zPbKkesD", paper: "assets/papers/9-english/ch02-test.pdf", key: "assets/papers/9-english/ch02-key.pdf", subj: "assets/papers/9-english/ch02-subjective.pdf", subjKey: "assets/papers/9-english/ch02-subjective-key.pdf", subjMarks: 20 },
              { n: 3, title: "Daffodils", mcqs: 19, form: "https://forms.cloud.microsoft/r/cNW0RUaqr3", paper: "assets/papers/9-english/ch03-test.pdf", key: "assets/papers/9-english/ch03-key.pdf", subj: "assets/papers/9-english/ch03-subjective.pdf", subjKey: "assets/papers/9-english/ch03-subjective-key.pdf", subjMarks: 20 },
              { n: 4, title: "Hazrat Asma", mcqs: 19, form: "https://forms.cloud.microsoft/r/uhNxyFHUF9", paper: "assets/papers/9-english/ch04-test.pdf", key: "assets/papers/9-english/ch04-key.pdf", subj: "assets/papers/9-english/ch04-subjective.pdf", subjKey: "assets/papers/9-english/ch04-subjective-key.pdf", subjMarks: 20 },
              { n: 6, title: "The Value of Time", mcqs: 19, form: "https://forms.cloud.microsoft/r/PHU744mbbv", paper: "assets/papers/9-english/ch06-test.pdf", key: "assets/papers/9-english/ch06-key.pdf", subj: "assets/papers/9-english/ch06-subjective.pdf", subjKey: "assets/papers/9-english/ch06-subjective-key.pdf", subjMarks: 20 },
              { n: 7, title: "If", mcqs: 19, form: "https://forms.cloud.microsoft/r/3bKqXZBpP5", paper: "assets/papers/9-english/ch07-test.pdf", key: "assets/papers/9-english/ch07-key.pdf", subj: "assets/papers/9-english/ch07-subjective.pdf", subjKey: "assets/papers/9-english/ch07-subjective-key.pdf", subjMarks: 20 },
              { n: 9, title: "Quality Education: A Key to Success", mcqs: 19, form: "https://forms.cloud.microsoft/r/bESA0Krds7", paper: "assets/papers/9-english/ch09-test.pdf", key: "assets/papers/9-english/ch09-key.pdf", subj: "assets/papers/9-english/ch09-subjective.pdf", subjKey: "assets/papers/9-english/ch09-subjective-key.pdf", subjMarks: 20 },
              { n: 11, title: "The Dear Departed", mcqs: 19, form: "https://forms.cloud.microsoft/r/Tkjd4bX1Sy", paper: "assets/papers/9-english/ch11-test.pdf", key: "assets/papers/9-english/ch11-key.pdf", subj: "assets/papers/9-english/ch11-subjective.pdf", subjKey: "assets/papers/9-english/ch11-subjective-key.pdf", subjMarks: 20 }
            ]
          }
        ]
      },
      {
        id: "10", name: "10th Class", short: "10th", subjects: [
          { id: "physics", name: "Physics", icon: "⚛️", status: "soon", chapters: [] },
          { id: "chemistry", name: "Chemistry", icon: "🧪", status: "soon", chapters: [] },
          { id: "biology", name: "Biology", icon: "🧬", status: "soon", chapters: [] },
          { id: "maths", name: "Mathematics", icon: "📐", status: "soon", chapters: [] },
          { id: "computer", name: "Computer Science", icon: "💻", status: "soon", chapters: [] },
          { id: "english", name: "English", icon: "📖", status: "soon", chapters: [] }
        ]
      }
    ]
  };
})();
