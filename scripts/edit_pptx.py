"""Sửa PPTX theo file JSON: [{"slide":1,"shape_id":2,"text":"..."}]
Mặc định ghi ra pptx-key/<tên>.edited.pptx, không ghi đè file gốc."""
import argparse
import json
from pptx import Presentation
from common import INPUT_DIR, OUTPUT_DIR, resolve, iter_shapes, set_text, fail

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--edits", required=True, help="File JSON chứa danh sách chỉnh sửa")
ap.add_argument("--out", help="Đường dẫn file đầu ra")
a = ap.parse_args()
src = resolve(a.file, INPUT_DIR)
edits = json.loads(open(a.edits, encoding="utf-8").read())
prs = Presentation(str(src))
slides = list(prs.slides)
for e in edits:
    if not 1 <= e["slide"] <= len(slides):
        fail(f"Slide {e['slide']} không tồn tại")
    shapes = {s.shape_id: s for s in iter_shapes(slides[e["slide"] - 1].shapes)}
    sh = shapes.get(e["shape_id"])
    if sh is None or not sh.has_text_frame:
        fail(f"Slide {e['slide']}: không có shape_id={e['shape_id']} chứa text")
    set_text(sh, e["text"])
from pathlib import Path
out = Path(a.out) if a.out else OUTPUT_DIR / f"{src.stem}.edited.pptx"
out.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(out))
print(f"OK: {out}")
