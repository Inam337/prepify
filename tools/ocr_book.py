"""OCR a scanned/outlined PDF page by page with RapidOCR (English).
Usage: python -I tools/ocr_book.py <pdf> <outdir> [dpi]
Writes <outdir>/pNNN.txt (PDF page index+1, lines sorted top-to-bottom, left-to-right by columns) and <outdir>/ALL.md.
Resumable: skips pages already done."""
import sys, os, numpy as np, pymupdf
from rapidocr_onnxruntime import RapidOCR
pdf, out = sys.argv[1], sys.argv[2]; dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 150
os.makedirs(out, exist_ok=True); eng = RapidOCR(); d = pymupdf.open(pdf)
def lines(res, w):
    if not res: return []
    items = []
    for box, t, c in res:
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        items.append((min(ys), min(xs), max(xs), t))
    items.sort(); rows = []
    for y, x0, x1, t in items:                      # group into visual rows
        if rows and abs(rows[-1][0] - y) < 12: rows[-1][1].append((x0, t))
        else: rows.append([y, [(x0, t)]])
    return ['  |  '.join(t for _, t in sorted(r[1])) for r in rows]
for i in range(len(d)):
    f = '%s/p%03d.txt' % (out, i + 1)
    if os.path.exists(f): continue
    pix = d[i].get_pixmap(dpi=dpi); a = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3]
    res, _ = eng(a); open(f, 'w', encoding='utf-8').write('\n'.join(lines(res, pix.w)))
    print(i + 1, flush=True)
with open(out + '/ALL.md', 'w', encoding='utf-8') as g:
    for i in range(len(d)): g.write('\n\n===== PDF page %d =====\n' % (i + 1) + open('%s/p%03d.txt' % (out, i + 1), encoding='utf-8').read())
print('DONE')
