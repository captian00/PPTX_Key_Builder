---
name: read-pdf
description: Đọc file PDF trong input/ và ghi nội dung ra content/<tên>.md. Dùng khi người dùng gọi read-pdf hoặc yêu cầu đọc/trích nội dung file .pdf.
---
# read-pdf

1. Xác định file trong `input/` (đuôi .pdf). Nếu có nhiều file mà người dùng chưa chỉ rõ, hỏi lại.
2. Chạy từ thư mục gốc dự án:
   ```
   .venv/bin/python scripts/read_pdf.py <tên-file>.pdf
   ```
3. Kết quả: `content/<tên-file>.md`. Báo đường dẫn cho người dùng.
4. Mở file kết quả, kiểm tra có nội dung. Nếu rỗng (ví dụ PDF dạng ảnh scan), báo rõ là không trích được text, không tự bịa nội dung.

Bước kế tiếp thường là `generate-key`.
