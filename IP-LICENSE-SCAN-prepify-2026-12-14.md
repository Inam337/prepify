# IP / Licence Scan – Prepify (re-scan)

## 1. Summary

| | |
|---|---|
| Project | Prepify (static exam-prep website + PDF generators) |
| Repo path | `D:\prepify` (git, branch `main`) |
| Date | 2026-12-14 (follows scan of 2026-12-11) |
| Overall risk | **High** – unchanged driver: redistributed textbooks |

Attention first:

1. **F5 still open – 3 textbook PDFs (159 MB) are tracked in git and linked from `books/index.html`** (`assets/books/9 Chemistry EM BISEPAKISTAN.pdf`, `9 Maths EM BISEPAKISTAN.pdf`, `9-physics.pdf`). Third-party / board copyright, no permission on file, one marked "Not for sale", one with another site's watermark. **High.**
2. **F9 still open – logos/branding images (`assets/img/*.png`, 7 files) have no recorded author or source.** They are now also used by the new full-screen loader (`logo-mark.png`). Needs verification.
3. **F7 – question banks derived from textbook exercises** (`src` references); confirm wording is original. Needs verification.
4. **New: Microsoft Forms hosts the quizzes; WhatsApp glyph and wa.me links added.** Low; see N1–N3.
5. Fonts are clean (Inter OFL + DejaVu). Fixed since last scan; keep it that way.

## 2. Findings table

| ID | Category | Item | Evidence | Licence found | Shipped? | Risk | Recommended action |
|---|---|---|---|---|---|---|---|
| F5 | Media | Government textbooks | `assets/books/*.pdf` (git-tracked, 159 MB), `books/index.html` | Board/publisher copyright; no permission recorded | Yes | **High** | Remove from repo and site, link to official source, or get written permission; purge from git history |
| F9 | Media | Logos / branding board | `assets/img/app-icon, branding-board, favicon, logo-full*, logo-mark .png` | Unknown provenance | Yes | Needs verification | Record author/tool; if AI/stock generated, confirm commercial terms |
| F7 | Data | MCQ / short / long banks based on textbook exercises | `docs/mcqs`, `docs/maths`, `assets/papers/**` | Own wording derived from third-party exercises | Yes | Medium – Needs verification | Confirm originality; keep disclaimer |
| F8 | Trademark | "BISE Rawalpindi / BISERWP" names | PDF headers, footer, new About/Terms pages | n/a | Yes | Low | Keep "not affiliated" disclaimer (present on About, Terms, footer) |
| F10 | Dependency | Tailwind Play CDN | 11 HTML refs to `cdn.tailwindcss.com`, `assets/js/tw.js` | MIT | Yes (runtime) | Low | Keep notice (in NOTICE.md); build CSS for production |
| N1 | Dependency/Service | Microsoft Forms quiz links | 24 `forms.cloud.microsoft` URLs in `assets/js/data.js` | Microsoft service terms | Yes | Low | Fine; privacy policy now discloses it |
| N2 | Trademark | WhatsApp glyph in admin buttons and contact page | `admin/index.html`, `contact/index.html` (inline SVG) | WhatsApp trademark; path taken from common open icon sets, licence not recorded | Yes | Low – Needs verification | Use only to link to WhatsApp (nominative use), or swap for an MIT/CC0 icon (e.g. Simple Icons CC0) and record it |
| N3 | Service | Abacus visitor counter API | `assets/js/app.js` (`abacus.jasoncameron.dev`) | Free third-party service; terms not reviewed | Yes | Low | Disclosed in privacy policy; confirm terms or drop |
| F11 | Dependency | Dev-only Python tools incl. **PyMuPDF (AGPL-3.0)** | `pip list`; `tools/*.py` | AGPL / commercial | No (not shipped) | Low – Needs verification | Do not host or ship PyMuPDF as a service without a commercial licence |
| F13 | Docs | LICENSE / NOTICE | `NOTICE.md` present; no top-level LICENSE | – | – | Low | Add a LICENSE stating how Prepify content may be reused |
| F12/F14 | Copied code / Build | No vendored code, no APK/AAB/IPA/dist; no font or image files ever deleted from git (`git log --diff-filter=D`) | git | – | – | none | – |

## 3. Fonts inventory

| Font | Files | Used by | Licence | Safe |
|---|---|---|---|---|
| Inter | `assets/fonts/*.woff2`, `tools/fonts/Inter_*.ttf` | website CSS, generated PDFs | SIL OFL 1.1 (`Inter-OFL.txt` present) | Yes |
| DejaVu Sans | `tools/fonts/DejaVuSans.ttf` | maths symbols in PDFs | Bitstream Vera/DejaVu (`DejaVu-LICENSE.txt` present) | Yes |
| Segoe UI, Roboto, Arial | none shipped | CSS fallback names only (`assets/css/style.css:13`) | system fonts | Yes (no files) |

No Adobe Fonts, Google Fonts links or commercial foundry fonts found.

## 4. Dependency licence summary

Runtime: Tailwind CSS Play CDN (MIT). No npm/pip lockfiles ship with the site. Dev tools: reportlab (BSD), python-docx (MIT), fontTools (MIT), Pillow (HPND), rapidocr (Apache-2.0), PyMuPDF (**AGPL-3.0**, not shipped). New loader, new pages and admin redesign add no dependencies.

## 5. Clean-up plan

1. Decide on textbooks (F5): remove from `assets/books/` and `books/index.html`, link to the official PCTB / board download pages, purge history. ~1 h.
2. Record the source of each logo in `NOTICE.md` (F9). ~15 min, needs the designer.
3. Confirm question-bank originality with whoever wrote it (F7).
4. Add a top-level `LICENSE` (F13). ~10 min.
5. Optional: replace the WhatsApp glyph with a CC0 icon and note it (N2). ~10 min.

## 6. Questions for the team

- Who designed the logo / branding board, and with what tool?
- Do you hold written permission from PCTB / the board to host the textbooks?
- Were the MCQs written by you, or paraphrased from textbook exercises?
- Is a real contact email / WhatsApp number available for the Contact page (currently empty in `assets/js/config.js`)?

## 7. Appendix – commands run

`git ls-files | grep -iE "\.(ttf|otf|woff2?|eot|ttc)$"`, same for images and books, `git log --diff-filter=D --name-only`, grep of external URLs, `pip list`. Output summarised above. Nothing was modified by the scan itself.

*Not IP, noted only:* demo admin/student passwords and the admin hash are in client-side `assets/js/config.js` (`demo.show: true`); set `show:false` and change the admin password before going public.
