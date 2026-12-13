#!/usr/bin/env python3
"""Kiểm tra và cài môi trường cho PPTX Key Builder.

Chỉ dùng thư viện chuẩn, nên chạy được bằng python3 hệ thống trước khi có .venv:
    python3 scripts/setup_env.py            # chỉ kiểm tra
    python3 scripts/setup_env.py --install  # kiểm tra, rồi tạo .venv và cài thư viện còn thiếu
    python3 scripts/setup_env.py --install --install-python  # cài thêm Python bằng Homebrew nếu thiếu

Exit code: 0 = môi trường đủ, 1 = còn thiếu.
"""
import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV = ROOT / ".venv"
VENV_PY = VENV / "bin" / "python"
REQUIREMENTS = ROOT / "requirements.txt"
MIN_PY = (3, 9)
# tên import -> tên gói pip
PACKAGES = {"pptx": "python-pptx", "docx": "python-docx", "pypdf": "pypdf", "lxml": "lxml"}
DIRS = ["input", "content", "keys", "pptx-key", "scripts", "config"]

problems = []


def ok(msg):
    print(f"[OK]    {msg}")


def bad(msg, fix=None):
    print(f"[THIẾU] {msg}")
    if fix:
        print(f"        -> {fix}")
    problems.append(msg)


def find_python():
    """Tìm python3 >= MIN_PY. Trả về đường dẫn hoặc None."""
    candidates = [sys.executable, "python3.13", "python3.12", "python3.11", "python3.10", "python3.9", "python3"]
    for c in candidates:
        path = shutil.which(c) if not Path(c).is_absolute() else c
        if not path:
            continue
        try:
            out = subprocess.run(
                [path, "-c", "import sys;print('%d.%d' % sys.version_info[:2])"],
                capture_output=True, text=True, timeout=10,
            ).stdout.strip()
            major, minor = (int(x) for x in out.split("."))
        except Exception:
            continue
        if (major, minor) >= MIN_PY:
            return path
    return None


def check_python(install_python):
    path = find_python()
    if path:
        ok(f"Python >= {MIN_PY[0]}.{MIN_PY[1]}: {path}")
        return path
    fix = "brew install python@3.12 (hoặc tải từ https://www.python.org/downloads/)"
    if install_python:
        brew = shutil.which("brew")
        if not brew:
            bad("Không có Python phù hợp và không có Homebrew", fix)
            return None
        print("Đang cài Python bằng Homebrew...")
        subprocess.run([brew, "install", "python@3.12"], check=False)
        path = find_python()
        if path:
            ok(f"Đã cài Python: {path}")
            return path
    bad(f"Python >= {MIN_PY[0]}.{MIN_PY[1]}", fix + " hoặc chạy lại với --install-python")
    return None


def check_venv(python, install):
    if VENV_PY.exists():
        ok(f"Virtualenv: {VENV}")
        return True
    if install and python:
        print("Đang tạo .venv...")
        r = subprocess.run([python, "-m", "venv", str(VENV)])
        if r.returncode == 0 and VENV_PY.exists():
            ok(f"Đã tạo virtualenv: {VENV}")
            return True
    bad("Virtualenv .venv", "python3 scripts/setup_env.py --install")
    return False


def missing_packages():
    """Hỏi chính .venv xem gói nào chưa import được."""
    code = (
        "import importlib.util as u,sys;"
        f"print(' '.join(m for m in {list(PACKAGES)!r} if u.find_spec(m) is None))"
    )
    out = subprocess.run([str(VENV_PY), "-c", code], capture_output=True, text=True).stdout.strip()
    return out.split() if out else []


def check_packages(install):
    missing = missing_packages()
    if missing and install:
        if not REQUIREMENTS.exists():
            bad("Thiếu requirements.txt")
            return
        print("Đang cài thư viện từ requirements.txt...")
        subprocess.run([str(VENV_PY), "-m", "pip", "install", "-r", str(REQUIREMENTS)])
        missing = missing_packages()
    for mod, pkg in PACKAGES.items():
        if mod in missing:
            bad(f"Thư viện {pkg}", "python3 scripts/setup_env.py --install")
        else:
            ok(f"Thư viện {pkg}")


def check_dirs(install):
    for d in DIRS:
        p = ROOT / d
        if p.is_dir():
            ok(f"Thư mục {d}/")
        elif install and d in ("input", "content", "keys", "pptx-key"):
            p.mkdir(parents=True, exist_ok=True)
            (p / ".gitkeep").touch()
            ok(f"Đã tạo thư mục {d}/")
        else:
            bad(f"Thư mục {d}/", "python3 scripts/setup_env.py --install")
    styles = ROOT / "config" / "styles.json"
    ok("config/styles.json") if styles.exists() else bad("config/styles.json")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--install", action="store_true", help="tạo .venv, cài thư viện, tạo thư mục thiếu")
    ap.add_argument("--install-python", action="store_true", help="cài Python bằng Homebrew nếu thiếu")
    args = ap.parse_args()

    python = check_python(args.install_python)
    if check_venv(python, args.install):
        check_packages(args.install)
    check_dirs(args.install)

    print()
    if problems:
        print(f"Môi trường chưa đủ ({len(problems)} mục thiếu).")
        return 1
    print("Môi trường đã sẵn sàng.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
