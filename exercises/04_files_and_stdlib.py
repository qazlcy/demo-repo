"""
练习 04：文件、路径与常用标准库

任务清单：
1) 实现 read_text(path) -> str
2) 实现 write_json(path, obj) 与 read_json(path)
3) 实现 parse_iso_date(s) -> datetime.date
"""

from __future__ import annotations

import json
import tempfile
from datetime import date
from pathlib import Path
from typing import Any


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_json(path: Path, obj: Any) -> None:
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(read_text(path))


def parse_iso_date(s: str) -> date:
    return date.fromisoformat(s)


def main() -> None:
    with tempfile.TemporaryDirectory() as d:
        base = Path(d)
        p = base / "hello.txt"
        p.write_text("hi\n", encoding="utf-8")
        assert read_text(p) == "hi\n"

        jp = base / "data.json"
        write_json(jp, {"name": "Python", "year": 1991})
        assert read_json(jp)["year"] == 1991

        assert parse_iso_date("2026-05-11").year == 2026
    print("04_files_and_stdlib.py OK")


if __name__ == "__main__":
    main()

