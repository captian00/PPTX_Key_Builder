---
inclusion: fileMatch
fileMatchPattern: "keys/**/*.md"
---
# Định dạng file key

File `keys/<tên>.md` mô tả nội dung cần điền vào từng shape của template. Mỗi slide có một tiêu đề `## Slide N` và đúng một khối ```json.

```
# Key: <tên>

template: input/<tên>.pptx
source: content/<tên>.md

## Slide 1
Ghi chú ngắn về ý chính của slide (tuỳ chọn).

```json
{"shapes": [
  {"shape_id": 2, "key": "title", "text": "Tiêu đề"},
  {"shape_id": 3, "key": "body",  "text": "Ý 1\nÝ 2"}
]}
```
```

Quy tắc:
- `shape_id` lấy từ `content/<template>.md` (dòng `### Shape id=...`), không đoán.
- `key` là nhãn ngắn mô tả vai trò (title, body, subtitle...). Chỉ có `title` và `body` được `format-pptx` phân biệt theo placeholder tiêu đề của slide.
- `text` dùng `\n` để xuống đoạn. Mỗi đoạn tương ứng một paragraph.
- Slide không có trong key giữ nguyên nội dung template.
- Chỉ dùng thông tin có trong `content/`. Không bịa số liệu.
