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
  var MFORMS = { 1: "https://forms.cloud.microsoft/r/hMqUyPpVxv", 2: "https://forms.cloud.microsoft/r/BgVPMnuQjd", 3: "https://forms.cloud.microsoft/r/4jEC4tiuQJ", 4: "https://forms.cloud.microsoft/r/sJQ5FZqbHC", 5: "https://forms.cloud.microsoft/r/UZSp6nwgbV", 6: "https://forms.cloud.microsoft/r/XkWD6WEnjD", 7: "https://forms.cloud.microsoft/r/ZpJd6thAyC", 9: "https://forms.cloud.microsoft/r/VUGUtxVw7t", 10: "https://forms.cloud.microsoft/r/tKE7KuyD0c", 11: "https://forms.cloud.microsoft/r/sSkBYLxZTR", 12: "https://forms.cloud.microsoft/r/KH5yNppCHx", 13: "https://forms.cloud.microsoft/r/4eYqHW0zL8" };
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
          { id: "chemistry", name: "Chemistry", icon: "🧪", status: "soon", chapters: [] },
          { id: "biology", name: "Biology", icon: "🧬", status: "soon", chapters: [] },
          { id: "computer", name: "Computer Science", icon: "💻", status: "soon", chapters: [] },
          { id: "english", name: "English", icon: "📖", status: "soon", chapters: [] }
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
