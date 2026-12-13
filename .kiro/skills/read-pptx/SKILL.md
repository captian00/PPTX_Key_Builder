---
name: read-pptx
description: Đọc file PowerPoint trong input/ và ghi nội dung ra content/<tên>.md. Dùng khi người dùng gọi read-pptx hoặc yêu cầu đọc/trích nội dung file .pptx.
---
# read-pptx

1. Xác định file trong `input/` (đuôi .pptx). Nếu có nhiều file mà người dùng chưa chỉ rõ, hỏi lại.
2. Chạy từ thư mục gốc dự án:
   ```
   .venv/bin/python scripts/read_pptx.py <tên-file>.pptx
   ```
3. Kết quả: `content/<tên-file>.md`. Báo đường dẫn cho người dùng.
4. Mở file kết quả, kiểm tra có nội dung. Nếu rỗng (ví dụ PDF dạng ảnh scan), báo rõ là không trích được text, không tự bịa nội dung.

Bước kế tiếp thường là `generate-key`.

Ghi chú: output của `read-pptx` có dòng `### Shape id=... name=...` cho từng shape có text. `generate-key` dùng các `id` này, nên không sửa tay.
