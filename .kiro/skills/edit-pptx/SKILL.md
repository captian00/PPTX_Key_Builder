---
name: edit-pptx
description: Sửa text của một số shape trong file PPTX và ghi ra file mới, không ghi đè bản gốc. Dùng khi người dùng gọi edit-pptx hoặc muốn chỉnh nội dung slide cụ thể.
---
# edit-pptx

1. Nếu chưa có `content/<tên>.md` của file đó, chạy `read-pptx` để lấy `shape_id`.
2. Với yêu cầu của người dùng, tạo file JSON tạm (ví dụ `content/_edits.json`):
   ```json
   [{"slide": 1, "shape_id": 2, "text": "Nội dung mới"}]
   ```
   `text` dùng `\n` để xuống đoạn.
3. Chạy từ thư mục gốc dự án:
   ```
   .venv/bin/python scripts/edit_pptx.py <file>.pptx --edits content/_edits.json
   ```
   Mặc định ghi ra `pptx-key/<tên>.edited.pptx`. Thêm `--out` để đổi đường dẫn.
4. Xoá file JSON tạm, báo đường dẫn kết quả.

`<file>` là tên trong `input/` hoặc đường dẫn đầy đủ (ví dụ file trong `pptx-key/`).
