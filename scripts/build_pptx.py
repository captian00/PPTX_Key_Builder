"""Tạo PPTX từ template (input/) + key (keys/) -> pptx-key/<tên>.key.pptx"""
import argparse
from pptx import Presentation
from common import (INPUT_DIR, KEYS_DIR, OUTPUT_DIR, resolve, parse_key,
                    iter_shapes, set_text)

ap = argparse.ArgumentParser()
ap.add_argument("--template", required=True, help="File .pptx trong input/")
ap.add_argument("--key", required=True, help="File key .md trong keys/")
a = ap.parse_args()
tpl = resolve(a.template, INPUT_DIR)
key = resolve(a.key, KEYS_DIR)
data = parse_key(key.read_text(encoding="utf-8"))
prs = Presentation(str(tpl))
applied = missed = 0
for n, slide in enumerate(prs.slides, 1):
    by_id = {sh.shape_id: sh for sh in iter_shapes(slide.shapes)}
    for item in data.get(n, []):
        sh = by_id.get(item.get("shape_id"))
        if sh is None or not sh.has_text_frame:
            print(f"WARN: slide {n} không có shape_id={item.get('shape_id')}")
            missed += 1
            continue
        set_text(sh, item["text"])
        applied += 1
out = OUTPUT_DIR / f"{tpl.stem}.key.pptx"
OUTPUT_DIR.mkdir(exist_ok=True)
prs.save(str(out))
print(f"OK: {out} (áp dụng {applied}, bỏ lỡ {missed})")
