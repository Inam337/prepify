# Prepify – Prepare Smarter. Perform Better.

Prepify is a simple, plain **HTML / CSS / JavaScript** exam-preparation site for **9th and 10th class**, built on the **BISE Rawalpindi (BISERWP)** paper pattern. Students log in, see the test their teacher has opened, take the online MCQ quiz and download printable PDF papers. The admin sees every test, answer key and marking scheme and decides which chapter is open for students.

Physics (9th class) is live. Other subjects and 10th class follow the same pattern and are added through one data file.

> Practice material prepared on the BISE Rawalpindi paper pattern. It is **not** an official board publication.

---

## Features

### Pages (clean URLs)
| URL | Who | What it does |
|---|---|---|
| `/` | everyone | Animated home page: hero, features, colourful subject cards (9th & 10th), how it works |
| `/login/` | students | Student login and sign-up (the default login) |
| `/student/` | students | Student page after login – the **current Physics test** (chapter heading, Microsoft Forms link, MCQ PDF, subjective PDF) |
| `/books/` | logged-in users | Textbook downloads per class and subject |
| `/tests/` | admin | **All tests** – every chapter, Forms link, MCQ PDF + key, subjective paper + marking scheme, model papers |
| `/admin/` | admin | Dashboard to choose which chapters students can see |
| `/admin/login/` | admin | Separate admin login (not linked from public pages) |

### Roles
- **Student** – sees only the tests the admin has opened. No answer keys, no marking schemes.
- **Admin** – sees every test and all keys, and publishes tests from the dashboard.

### Tests and papers (9th Physics, chapter-wise)
- **Online MCQ quiz per chapter** – 40 MCQs each, one Microsoft Form per chapter, scored out of 40, with Candidate Name / Roll No / School at the end.
- **Printable MCQ paper + answer key** for every chapter.
- **Printable subjective paper + marking scheme** for every chapter (chapters 1–7: 28 marks, 60 minutes; 8–9: 40 marks, 90 minutes), in BISERWP style, **one page each**:
  - Short questions – attempt any 6 of 8 (chapters 8 and 9: any 12 of 13)
  - Long questions – attempt any 2 of 3 (chapters 1–7: part (a) theory, part (b) numerical from the book's exercises and examples; no separate numerical section)
- **Model papers** (Set A, B, C) – 12 objective MCQs chosen exactly as the board does (2 each from chapters 3, 4, 6 and 1 each from the others).
- Papers have a board-style header (logo, title, time/marks strip, roll-number boxes) and a footer with copyright and disclaimer.
- Deleted topics from the BISERWP smart syllabus are avoided (see `docs/mcqs/00_BISERWP_scheme.md`).

### Student experience
- Home page → **Log in** → student page.
- Each open chapter is a card: **Chapter N** heading, the Forms link (visible, with *Start test* and *Copy link*), MCQ PDF and subjective PDF.
- "I have finished this test" tick with a progress bar (kept in the browser).

---

## Project structure

```
index.html            Home page
login/                Student login / sign-up
student/              Student page (current test)
books/                Books page
tests/                All tests (admin)
admin/                Admin dashboard
admin/login/          Admin login
assets/
  css/style.css       Shared styles
  js/app.js           Auth, header/footer, progress
  js/config.js        Admin account, built-in student, which chapters are open
  js/data.js          Catalogue: classes, subjects, chapters, links, PDFs
  img/                Logo and icons
  books/              Textbook PDFs
  papers/9-physics/   Generated PDFs (MCQ, subjective, keys, model papers)
tools/
  mk_subjective.py    Builds the subjective paper + marking-scheme PDFs
  set_admin.py        Sets the admin password
docs/
  mcqs/               MCQ banks (chNN.json), import files, form links
  subjective/         Subjective question banks (chNN.json)
serve.bat             Starts a local web server and opens the site
```

---

## Run it locally

The site uses clean folder URLs (`/login/`, `/student/`), so serve it over HTTP instead of opening the files directly:

```bash
python -m http.server 8000
# then open http://localhost:8000/
```

On Windows, double-click `serve.bat`.

## Configuration

Edit `assets/js/config.js`:

- `admin` – the admin name, email and password hash.
- `students` – built-in student accounts (students can also sign up).
- `current` – which chapters students can see, e.g. `{ "9-physics": [1] }`. Use the **Admin** page to tick chapters, then paste the generated line here.
- `demo.show` – shows the login details at the bottom of the login pages. **Set it to `false` before the site goes public.**

Change the admin password:

```bash
python tools/set_admin.py "<new-password>"
```

## Adding a subject or class

Open `assets/js/data.js`, copy the Physics block under the right class, set `status: "live"`, and fill in `chapters` (title, Microsoft Forms link, PDF paths). The home page, student page, admin pages and books page pick it up automatically.

## Building the PDFs

Subjective papers are generated from `docs/subjective/chNN.json`:

```bash
pip install reportlab pymupdf
python tools/mk_subjective.py 1 2 3 4 5 6 7 8 9
```

The generator shrinks the text slightly when needed so each paper stays on one page, and writes the paper and its marking scheme to `assets/papers/9-physics/`.

---

## Important limitations

- This is a **static site with no server**. Login only controls what each page shows in the browser. Accounts are stored in each browser's local storage, and the PDF and form links are **not** password-protected. Do not rely on it to keep answer keys secret.
- For real accounts, shared results and private files you would add a backend.
- The Microsoft Forms quizzes are separate Forms. Results are viewed by the teacher in Microsoft Forms.

## Roadmap

- 10th class and the other 9th subjects (Chemistry, Biology, Mathematics, Computer Science, English) using the same pattern.
- Backend for real login and shared progress.

## License / disclaimer

Questions and papers are original practice material written for this project from the Punjab Textbook Board syllabus. Textbooks belong to their publishers. Prepify is not affiliated with any examination board.

## Update – Mathematics, filters and theme

- **9th Mathematics (BISE Rawalpindi smart syllabus)** – Chapter 1 *Real Numbers* is live: 30 MCQs (Microsoft Form + PDF + key) and a subjective paper (20 short, attempt 12 × 2 marks; 8 long, attempt 4 × 4 marks = 40 marks) with marking scheme. Sources: `docs/maths/`, generator `tools/mk_maths.py`, chapter data `tools/maths_ch01_data.py`, output `assets/papers/9-maths/`. Links are listed in `docs/maths/form_links.md`.
- **Student page** now lists every live subject that the admin has opened (`current` in `assets/js/config.js`, e.g. `"9-maths": [1]`).
- **Searchable filters** on the home page: type-to-search *Class* and *Subject* boxes (keyboard friendly, URL keeps `?class=9&subject=physics`).
- **Tailwind CSS** (Play CDN, preflight off so it sits on top of `style.css`) – config in `assets/js/tw.js`; scroll-reveal, glass header, button shine and animated page headers live in `assets/css/style.css` / `assets/js/app.js`. If the CDN is unreachable the site still works through `style.css`.
