#!/usr/bin/env python3
"""Entry for make.fun bounty: Small Refactor, 214 Files, One Line"""
import os

TEXT = "Small refactor: one line, 214 files, zero tests broken — the diff is 4,000 lines and the commit message is just 'cleanup'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
