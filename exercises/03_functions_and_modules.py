"""
练习 03：函数与模块

任务清单：
1) 实现 chunked(items, size) -> list[list[T]]
2) 实现 summarize(nums) -> dict[str, float]
   - 返回 {"count": ..., "min": ..., "max": ..., "avg": ...}
3) 把 main 里的逻辑尽量拆成函数，不要把所有事情写在一起
"""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def chunked(items: list[T], size: int) -> list[list[T]]:
    if size <= 0:
        raise ValueError("size must be > 0")
    out: list[list[T]] = []
    for i in range(0, len(items), size):
        out.append(items[i : i + size])
    return out


def summarize(nums: list[float]) -> dict[str, float]:
    if not nums:
        raise ValueError("nums must not be empty")
    s = sum(nums)
    return {
        "count": float(len(nums)),
        "min": float(min(nums)),
        "max": float(max(nums)),
        "avg": s / len(nums),
    }


def main() -> None:
    data = [1.0, 2.0, 4.0, 8.0, 16.0]
    parts = chunked(data, 2)
    assert parts == [[1.0, 2.0], [4.0, 8.0], [16.0]]
    info = summarize(data)
    assert info["count"] == 5.0
    assert info["min"] == 1.0
    assert info["max"] == 16.0
    assert abs(info["avg"] - 6.2) < 1e-9
    print("03_functions_and_modules.py OK")


if __name__ == "__main__":
    main()

