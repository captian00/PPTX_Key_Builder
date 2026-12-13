---
inclusion: auto
name: pptx-key-workflow
description: Quy trình đọc tài liệu, tạo key, dựng và format PPTX. Dùng khi người dùng nhắc tới read-pdf, read-pptx, read-docx, generate-key, generate-pptx-with-key, format-pptx, edit-pptx hoặc file .key.pptx.
---
# Quy trình làm việc

Mỗi bước có một skill trong `.kiro/skills/`. Khi người dùng gọi tên skill, nạp skill đó và làm theo.

| Bước | Skill | Đầu vào | Đầu ra |
|---|---|---|---|
| 1 | read-pdf / read-pptx / read-docx | `input/<file>` | `content/<tên>.md` |
| 2 | generate-key | `content/<tên>.md` | `keys/<tên>.md` |
| 3 | generate-pptx-with-key | template `input/<tên>.pptx` + `keys/<tên>.md` | `pptx-key/<tên>.key.pptx` |
| 4 | format-pptx | `pptx-key/<tên>.key.pptx` | cùng file, đã áp style |
| - | edit-pptx | file `.pptx` + danh sách sửa | `pptx-key/<tên>.edited.pptx` |

Trước mỗi bước, kiểm tra file đầu vào có tồn tại. Nếu thiếu, báo bước nào cần chạy trước. Sau mỗi bước, báo đường dẫn file đã tạo.
Nếu có nhiều file trong `input/` mà người dùng không nói rõ, hỏi lại file nào.
