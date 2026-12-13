# PPTX_Key_Builder

Đọc pdf/pptx/docx, tạo key, dựng và làm đẹp file PPTX. Chạy bằng Kiro (skills + steering trong `.kiro/`).

## Cài đặt
```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Quy trình
| Bước | Skill | Đầu vào | Đầu ra |
|---|---|---|---|
| 1 | `read-pdf` / `read-pptx` / `read-docx` | `input/` | `content/<tên>.md` |
| 2 | `generate-key` | `content/` | `keys/<tên>.md` |
| 3 | `generate-pptx-with-key` | template `input/` + `keys/` | `pptx-key/<tên>.key.pptx` |
| 4 | `format-pptx` | `pptx-key/<tên>.key.pptx` | cùng file, đã áp style |
| - | `edit-pptx` | file pptx + danh sách sửa | `pptx-key/<tên>.edited.pptx` |

Style chỉnh trong `config/styles.json`. Định dạng key: `.kiro/steering/key-format.md`.
