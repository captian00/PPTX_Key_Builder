---
name: setup-env
description: Kiểm tra và cài môi trường (Python, .venv, thư viện, thư mục dự án). Dùng khi người dùng gọi setup-env, khi mới clone dự án, hoặc khi một script báo thiếu module hay thiếu .venv.
---
# setup-env
Script này chỉ dùng thư viện chuẩn, nên chạy bằng `python3` hệ thống (ngoại lệ so với quy tắc dùng `.venv/bin/python`, vì `.venv` có thể chưa tồn tại). Chạy từ thư mục gốc dự án.

1. Kiểm tra trước, chưa thay đổi gì:
   ```
   python3 scripts/setup_env.py
   ```
2. Nếu có mục `[THIẾU]`, cho người dùng xem danh sách và hỏi có cài không. Khi được đồng ý:
   ```
   python3 scripts/setup_env.py --install
   ```
   Lệnh này tạo `.venv`, cài thư viện từ `requirements.txt`, tạo các thư mục dữ liệu còn thiếu (kèm `.gitkeep`).
3. Nếu thiếu Python >= 3.9: báo người dùng. Chỉ chạy `--install --install-python` (cài bằng Homebrew) sau khi người dùng đồng ý rõ ràng.
4. Chạy lại bước 1 để xác nhận, rồi báo kết quả. Exit code 0 nghĩa là môi trường đủ.

Không xoá hay tạo lại `.venv` đang có. Nếu `.venv` hỏng, hỏi người dùng trước.
