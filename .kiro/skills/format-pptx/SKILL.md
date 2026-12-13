---
name: format-pptx
description: Làm đẹp file .key.pptx theo style trong config/styles.json (font, cỡ chữ, màu, animation). Dùng khi người dùng gọi format-pptx.
---
# format-pptx

Style định nghĩa trong `config/styles.json`:
- `title`, `body`: `font`, `size` (pt), `bold`, `color` (hex không có `#`).
- `animation`: `enabled`, `type` (hiện chỉ có `fade`), `duration_ms`.

Các bước:
1. Xác định file trong `pptx-key/` (đuôi `.key.pptx`). Nếu nhiều file, hỏi lại.
2. Nếu người dùng muốn đổi style, sửa `config/styles.json` trước, nói rõ giá trị đã đổi.
3. Chạy từ thư mục gốc dự án:
   ```
   .venv/bin/python scripts/format_pptx.py <tên>.key.pptx
   ```
   Mặc định ghi đè file đầu vào. Muốn giữ bản cũ, thêm `--out <đường dẫn>`.
4. Báo kết quả.

Lưu ý:
- Tiêu đề được nhận diện bằng placeholder title của slide. Các shape text còn lại dùng style `body`.
- Animation fade chưa được kiểm tra trong PowerPoint thật. Mặc định tắt. Nếu bật, nhắc người dùng mở file kiểm tra.
- Style cố định áp lên mọi run, nên ghi đè định dạng riêng của template (đậm nhạt, màu từng chữ).
