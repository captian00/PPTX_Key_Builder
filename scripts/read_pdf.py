"""Đọc PDF -> content/<tên>.md"""
import argparse
from pypdf import PdfReader
from common import INPUT_DIR, CONTENT_DIR, resolve, write_text

ap = argparse.ArgumentParser()
ap.add_argument("file", help="Tên file trong input/ hoặc đường dẫn")
a = ap.parse_args()
src = resolve(a.file, INPUT_DIR)
reader = PdfReader(str(src))
out = [f"# {src.name}", f"\nsource: {src}", f"pages: {len(reader.pages)}\n"]
for i, page in enumerate(reader.pages, 1):
    out.append(f"## Page {i}\n\n{(page.extract_text() or '').strip()}\n")
write_text(CONTENT_DIR / f"{src.stem}.md", "\n".join(out))
