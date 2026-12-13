"""Đọc Word (.docx) -> content/<tên>.md"""
import argparse
from docx import Document
from common import INPUT_DIR, CONTENT_DIR, resolve, write_text

ap = argparse.ArgumentParser()
ap.add_argument("file")
a = ap.parse_args()
src = resolve(a.file, INPUT_DIR)
doc = Document(str(src))
out = [f"# {src.name}", f"\nsource: {src}\n"]
for p in doc.paragraphs:
    t = p.text.strip()
    if not t:
        continue
    style = p.style.name or ""
    if style.startswith("Heading"):
        digits = "".join(c for c in style if c.isdigit())
        out.append(f"\n{'#' * (int(digits or 1) + 1)} {t}\n")
    elif "List" in style:
        out.append(f"- {t}")
    else:
        out.append(t + "\n")
for ti, table in enumerate(doc.tables, 1):
    out.append(f"\n### Table {ti}\n")
    for ri, row in enumerate(table.rows):
        out.append("| " + " | ".join(c.text.strip().replace("\n", " ") for c in row.cells) + " |")
        if ri == 0:
            out.append("|" + " --- |" * len(row.cells))
write_text(CONTENT_DIR / f"{src.stem}.md", "\n".join(out))
