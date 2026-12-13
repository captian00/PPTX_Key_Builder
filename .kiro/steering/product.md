---
inclusion: always
---
# Sản phẩm: PPTX Key Builder

Pipeline biến tài liệu (pdf, pptx, docx) thành "key" (bản đồ nội dung theo từng slide), rồi dùng key để dựng file PPTX mới từ template và làm đẹp theo style cố định.

Luồng chuẩn:
1. Người dùng bỏ file vào `input/`.
2. `read-pdf` / `read-pptx` / `read-docx` -> `content/<tên>.md`.
3. `generate-key` đọc `content/` -> `keys/<tên>.md`.
4. `generate-pptx-with-key` (template trong `input/` + key trong `keys/`) -> `pptx-key/<tên>.key.pptx`.
5. `format-pptx` áp style từ `config/styles.json` lên file `.key.pptx`.
6. `edit-pptx` dùng khi cần sửa tay một vài shape.

Ngôn ngữ giao tiếp với người dùng: tiếng Việt.
