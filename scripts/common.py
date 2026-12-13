"""Hàm dùng chung cho các script."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INPUT_DIR = ROOT / "input"
CONTENT_DIR = ROOT / "content"
KEYS_DIR = ROOT / "keys"
OUTPUT_DIR = ROOT / "pptx-key"
STYLES_FILE = ROOT / "config" / "styles.json"


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def resolve(path, default_dir):
    """Nhận tên file hoặc đường dẫn; tên trơn sẽ tìm trong default_dir."""
    p = Path(path)
    if not p.exists():
        p = default_dir / path
    if not p.exists():
        fail(f"Không tìm thấy file: {path}")
    return p


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"OK: {path}")


def iter_shapes(shapes):
    """Duyệt shape, đi sâu vào group."""
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:  # GROUP
            yield from iter_shapes(sh.shapes)


def set_text(shape, text):
    """Thay text, giữ định dạng run đầu tiên của từng paragraph tương ứng."""
    tf = shape.text_frame
    lines = text.split("\n")
    paras = list(tf.paragraphs)
    for i, line in enumerate(lines):
        if i < len(paras):
            p = paras[i]
        else:
            p = tf.add_paragraph()
            if paras and paras[-1].runs:
                pass
        runs = p.runs
        if runs:
            runs[0].text = line
            for r in runs[1:]:
                r._r.getparent().remove(r._r)
        else:
            p.add_run().text = line
    for p in paras[len(lines):]:
        p._p.getparent().remove(p._p)


_JSON_BLOCK = re.compile(r"```json\s*(.*?)```", re.S)
_SLIDE_HEAD = re.compile(r"^##\s+Slide\s+(\d+)", re.M)


def parse_key(text):
    """Đọc file key .md -> {slide_no: [ {shape_id, key, text}, ... ]}."""
    heads = list(_SLIDE_HEAD.finditer(text))
    result = {}
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        m = _JSON_BLOCK.search(text[h.end():end])
        if not m:
            fail(f"Slide {h.group(1)} thiếu khối ```json")
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError as e:
            fail(f"JSON lỗi ở Slide {h.group(1)}: {e}")
        result[int(h.group(1))] = data.get("shapes", [])
    return result


def load_styles():
    if not STYLES_FILE.exists():
        fail(f"Thiếu {STYLES_FILE}")
    return json.loads(STYLES_FILE.read_text(encoding="utf-8"))
