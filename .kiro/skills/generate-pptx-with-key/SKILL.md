---
name: generate-pptx-with-key
description: Dựng file PPTX từ template trong input/ và file key trong keys/, ghi ra pptx-key/<tên>.key.pptx. Dùng khi người dùng gọi generate-pptx-with-key.
---
# generate-pptx-with-key

Đầu vào người dùng cung cấp: file template (trong `input/`) và file key (trong `keys/`). Nếu thiếu một trong hai, hỏi lại.

Chạy từ thư mục gốc dự án:
```
.venv/bin/python scripts/build_pptx.py --template <tên>.pptx --key <tên>.md
```

Kết quả: `pptx-key/<tên>.key.pptx` (tên template, đuôi `.key.pptx`).

Sau khi chạy:
- Đọc dòng cuối của script: `áp dụng N, bỏ lỡ M`. Nếu `M > 0`, các dòng WARN cho biết slide/shape không khớp. Báo người dùng và đề xuất sửa key.
- Chỉ nội dung text được thay. Hình ảnh, bố cục, animation của template giữ nguyên.

Bước kế tiếp: `format-pptx`.
