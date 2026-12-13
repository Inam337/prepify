# IP / Licence Scan – Prepify

## 1. Summary

| | |
|---|---|
| Project | Prepify (static exam-prep website + PDF generators) |
| Repo path | `D:\prepify` (git, branch `main`, remote `Inam337/prepify`) |
| Date | 2026-12-11 |
| Overall risk | **High** (driven by redistributed textbooks; fonts are Medium) |

Attention first:

1. **Three government textbook PDFs (159 MB) are committed and served publicly** (`assets/books/*.pdf`). One carries "Not for sale – PCTB", another a third-party site watermark. No permission on file. **High.**
2. **All 50 generated exam PDFs embed Microsoft fonts** (Arial, Segoe UI Symbol) taken from `C:\Windows\Fonts`. This is the same class of issue as the Android font claim. **Medium / Needs verification.**
3. **No LICENSE / NOTICE / attribution file** in the repo; questions are modelled on textbook exercises ("Source: Exercise 2.2 Q3(i)"). **Medium.**
4. Logos/branding images have no recorded provenance. **Needs verification.**
5. Tailwind **Play CDN** is loaded at runtime (MIT, but not intended for production; third-party request per page view). **Low.**

> **Update (same day):** F1/F2/F4 were remediated after this scan: all 50 PDFs were regenerated with Inter (OFL) + DejaVu Sans, the website now self-hosts Inter, and `NOTICE.md` was added. Re-scan of the PDFs shows only `Inter`, `DejaVuSans` and the non-embedded `Helvetica` reference. F5 (textbooks) and F9 (logos) still need your decision.

## 2. Findings table

| ID | Category | Item | Evidence | Licence found | Shipped? | Risk | Recommended action |
|---|---|---|---|---|---|---|---|
| F1 | Font | Arial (Regular/Bold/Italic/BoldItalic) embedded (subset) in generated PDFs | `tools/mk_subjective.py:14-15` loads `C:/Windows/Fonts/arial*.ttf`; `pymupdf` shows `ArialMT`, `Arial-BoldMT` in 50/50 PDFs under `assets/papers/` | Proprietary (Monotype/Microsoft Windows font licence) | Yes | Medium – Needs verification | Replace with Inter (OFL) and regenerate PDFs |
| F2 | Font | Segoe UI Symbol embedded in 7 PDFs | `tools/mk_subjective.py:16`, `SegoeUISymbol` in 7 maths PDFs | Proprietary (Microsoft) | Yes | Medium – Needs verification | Replace with DejaVu Sans (free licence) for symbols |
| F3 | Font | "Helvetica" referenced (not embedded, PDF base-14 name) | 50 PDFs | n/a (reference only, no font data) | Yes | Low | None |
| F4 | Font | CSS names "Segoe UI", Roboto, Arial as fallbacks | `assets/css/style.css:10` | System fonts, no file shipped | No (not shipped) | Low | Replace stack with self-hosted Inter |
| F5 | Media | Textbooks: `9 Chemistry EM BISEPAKISTAN.pdf` (PCTB, "Not for sale"), `9 Maths EM BISEPAKISTAN.pdf` (watermark taleem360.com), `9-physics.pdf` (iLovePDF-compressed) | `assets/books/`, linked from `books/index.html`; tracked in git | Copyright of the textbook board / unknown; no permission recorded | Yes (public site + git history) | **High** | Remove from repo and site, link to the official source, or obtain written permission; purge from git history |
| F6 | Data | OCR text of textbooks and BISERWP smart syllabus | `docs/work/*` (git-ignored, local only), `docs/books/` (ignored) | Third-party copyright | No (ignored) | Medium | Keep out of git; delete when done |
| F7 | Data | MCQ / short / long question banks based on textbook exercises and board pattern, with `src` references | `docs/mcqs`, `docs/maths`, `assets/papers/**` | Own wording, derived from third-party exercises | Yes | Medium – Needs verification | Confirm questions are original or rephrased; keep disclaimer |
| F8 | Trademark | Use of "BISE Rawalpindi / BISERWP" names | PDF headers "BISE Rawalpindi pattern", disclaimer present | n/a | Yes | Low | Keep "not affiliated" disclaimer (already in PDF footer) |
| F9 | Media | Logos and branding board | `assets/img/*.png` (5 files; no metadata or source) | Unknown | Yes | Needs verification | Record author/tool; if AI- or stock-generated, confirm terms |
| F10 | Dependency | Tailwind CSS Play CDN (`cdn.tailwindcss.com`) | 7 HTML pages, `assets/js/tw.js` | MIT | Yes (runtime) | Low | Keep MIT notice; for production replace with a built CSS file |
| F11 | Dependency | Dev-only Python tools: reportlab (BSD), python-docx (MIT), fontTools (MIT), rapidocr (Apache-2.0), **PyMuPDF (AGPL-3.0 / commercial)** | `pip list`; `tools/*.py` | as listed | No (generators, not shipped) | Low – Needs verification (AGPL tool) | Fine for internal use; do not ship or host PyMuPDF as a service without a commercial licence |
| F12 | Copied code | No vendored libraries or copied snippets found | whole repo | – | – | none | – |
| F13 | Docs | No `LICENSE`, `NOTICE` or attribution file | repo root | missing | – | Medium | Add LICENSE/NOTICE, plus font OFL texts (done with the font change) |
| F14 | Build artifact | No APK/AAB/IPA/dist/build outputs; no font files ever committed (`git log` search found none) | git history | – | – | none | – |
| F15 | Other (not IP) | Admin password hash and demo passwords in client-side `assets/js/config.js` | `assets/js/config.js` | – | Yes | Info | Static-site auth is not real security; already disclosed |

## 3. Fonts inventory

| Font | Files | Where used | Licence | Safe? |
|---|---|---|---|---|
| Arial | `C:\Windows\Fonts\arial*.ttf` (not in repo), subset-embedded in 50 PDFs | `tools/mk_subjective.py`, `scratchpad/mkpdf.py` | Proprietary | **No – replace** |
| Segoe UI Symbol | `seguisym.ttf` (not in repo), embedded in 7 PDFs | symbols ∈ ∪ | Proprietary | **No – replace** |
| Segoe UI / Roboto / Arial / system-ui | none shipped | CSS fallback stack | system | Yes (no file) |
| Inter (variable woff2) | added in this change: `assets/fonts/` | website | SIL OFL 1.1 | Yes (licence text included) |
| Inter static TTF + DejaVu Sans | added in this change: `tools/fonts/` | PDF generators | OFL 1.1 / Bitstream Vera-derived free licence | Yes (licence texts included) |

No `.ttf .otf .woff .woff2 .eot .ttc` files existed in the repo or its git history before this change. No Google Fonts / Adobe Fonts / Typekit links.

## 4. Dependency licence summary

No `package.json`, lockfiles, `requirements.txt` or other manifests exist. Runtime: Tailwind Play CDN (MIT). Dev tooling (not shipped): reportlab BSD-3, python-docx MIT, fontTools MIT, rapidocr-onnxruntime Apache-2.0, jsdom MIT, PyMuPDF AGPL-3.0. Flagged: PyMuPDF (see F11).

## 5. Clean-up plan

1. Decide on the textbooks (F5): remove from `assets/books/`, `books/index.html`, `data.js`; rewrite history if required. ~30 min, needs owner decision.
2. Replace Arial/Segoe in PDF generators with Inter + DejaVu and regenerate PDFs (F1, F2). ~1–2 h (Physics MCQ generator lives outside the repo; copy it into `tools/`).
3. Self-host Inter for the website and add OFL text (F4). Done with this change.
4. Add `LICENSE` / `NOTICE` (F13). ~15 min.
5. Replace Tailwind Play CDN with a compiled CSS file (F10). ~1 h.
6. Record logo provenance (F9). ~10 min.

## 6. Questions for the team / client

- Do you have written permission from PCTB / the board or the Taleem360 site to redistribute the textbooks?
- Who created the Prepify logos (`assets/img`)? Any stock or AI tool terms?
- Are the question banks original wording, or copied from board papers/guides?
- Was Arial/Segoe embedding in client-facing PDFs ever cleared?

## 7. Appendix – commands run

- `find . -type f ( -iname *.ttf -o … )` → no font files in repo
- `grep -rniE "font-family|@font-face|fonts.googleapis|typekit"` → only `style.css:10` and `tools/mk_subjective.py`
- PyMuPDF `page.get_fonts()` over `assets/papers/**/*.pdf` → `ArialMT` ×50, `Arial-BoldMT` ×50, `SegoeUISymbol` ×7, `Helvetica` ×50
- `git log --diff-filter=D --name-only` → no deleted files; `git log --all` font/apk search → none
- PDF metadata of `assets/books/*` → "Not for sale | PCTB", "www.taleem360.com", "iLovePDF"
- `pip list` (licence review), `git ls-files`, `.gitignore` check
