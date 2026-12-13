"""Đọc PPTX -> content/<tên>.md (kèm shape id để generate-key tham chiếu)."""
import argparse
from pptx import Presentation
from common import INPUT_DIR, CONTENT_DIR, resolve, write_text, iter_shapes

ap = argparse.ArgumentParser()
ap.add_argument("file")
a = ap.parse_args()
src = resolve(a.file, INPUT_DIR)
prs = Presentation(str(src))
out = [f"# {src.name}", f"\nsource: {src}", f"slides: {len(prs.slides)}\n"]
for n, slide in enumerate(prs.slides, 1):
    out.append(f"## Slide {n} (layout: {slide.slide_layout.name})\n")
    for sh in iter_shapes(slide.shapes):
        head = f"### Shape id={sh.shape_id} name=\"{sh.name}\" type={sh.shape_type}"
        if sh.has_text_frame and sh.text_frame.text.strip():
            out.append(head + "\n\n" + sh.text_frame.text.strip() + "\n")
        elif getattr(sh, "has_table", False) and sh.has_table:
            rows = ["| " + " | ".join(c.text.strip() for c in r.cells) + " |" for r in sh.table.rows]
            out.append(head + "\n\n" + "\n".join(rows) + "\n")
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
        out.append("### Notes\n\n" + slide.notes_slide.notes_text_frame.text.strip() + "\n")
write_text(CONTENT_DIR / f"{src.stem}.md", "\n".join(out))
