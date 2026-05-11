"""
练习 05：面向对象

任务清单：
1) 实现 TextCounter 类
   - add(text): 累积文本
   - count(word): 查询某个词出现次数
   - top(n): 返回出现次数最多的 n 个词
2) 让类的对外接口尽量简单，内部细节尽量封装起来
"""

from __future__ import annotations


class TextCounter:
    def __init__(self) -> None:
        self._counter: dict[str, int] = {}

    def add(self, text: str) -> None:
        for w in self._split(text):
            self._counter[w] = self._counter.get(w, 0) + 1

    def count(self, word: str) -> int:
        return self._counter.get(word.lower(), 0)

    def top(self, n: int) -> list[tuple[str, int]]:
        items = list(self._counter.items())
        items.sort(key=lambda x: (-x[1], x[0]))
        return items[:n]

    def _split(self, text: str) -> list[str]:
        buf: list[str] = []
        out: list[str] = []
        for ch in text.lower():
            if ch.isalnum():
                buf.append(ch)
                continue
            if buf:
                out.append("".join(buf))
                buf.clear()
        if buf:
            out.append("".join(buf))
        return out


def main() -> None:
    c = TextCounter()
    c.add("Python python; PYTHON!")
    assert c.count("python") == 3
    assert c.top(1) == [("python", 3)]
    print("05_oop.py OK")


if __name__ == "__main__":
    main()

