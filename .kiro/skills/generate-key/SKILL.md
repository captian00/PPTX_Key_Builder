---
name: generate-key
description: Tạo file key (keys/<tên>.md) từ nội dung đã đọc trong content/. Dùng khi người dùng gọi generate-key hoặc muốn tạo key từ pdf, pptx, docx.
---
# generate-key

Key là bản đồ nội dung theo slide, dùng để dựng PPTX từ template. Định dạng chi tiết: steering `key-format.md`.

Đầu vào: `content/<nguồn>.md` (nội dung cần trình bày) và, nếu có, `content/<template>.md` (cấu trúc template đã qua `read-pptx`, cho `shape_id`).

Các bước:
1. Hỏi hoặc xác nhận: file nguồn nào, template nào trong `input/`. Nếu chưa có `content/<...>.md` tương ứng, báo người dùng chạy skill read-* trước.
2. Đọc `content/<template>.md`. Liệt kê các slide và shape có text, ghi nhớ `shape_id`.
3. Đọc `content/<nguồn>.md`. Chia nội dung thành các slide, khớp với số slide và vai trò shape của template. Nếu nguồn dài hơn template, báo người dùng thay vì tự thêm slide.
4. Viết `keys/<tên-template>.md` theo `key-format.md`. Mỗi slide một khối ```json hợp lệ.
5. Kiểm tra: JSON parse được, `shape_id` đều tồn tại trong template, không có số liệu ngoài nguồn.
6. Báo đường dẫn và tóm tắt ngắn: số slide đã điền, phần nguồn chưa dùng.

Nếu template và nguồn là cùng một file pptx, key có thể là bản chỉnh lại nội dung chính file đó.

Bước kế tiếp: `generate-pptx-with-key`.
