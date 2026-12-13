---
inclusion: always
---
# Cấu trúc thư mục

| Thư mục | Vai trò | Ghi chú |
|---|---|---|
| `input/` | Folder A: file nguồn và template | Người dùng copy file vào. Không tự sửa hay xoá. |
| `content/` | Folder B: nội dung đã đọc, dạng `.md` | Tên `<tên-gốc>.md` |
| `keys/` | Folder Keys | Tên `<tên-gốc>.md`, định dạng ở steering `key-format.md` |
| `pptx-key/` | Folder Pptx-key: kết quả | Tên `<tên-gốc>.key.pptx` |
| `scripts/` | Script Python, mỗi script là một tool | Chạy bằng `.venv/bin/python scripts/<tên>.py` |
| `config/styles.json` | Style cho `format-pptx` | |
| `.kiro/skills/` | Skill cho từng bước | |

Nội dung trong 4 thư mục dữ liệu bị git ignore, trừ `.gitkeep`.
