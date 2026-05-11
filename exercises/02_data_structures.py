"""
练习 02：数据结构

任务清单：
1) 实现 normalize_words(text) -> list[str]
   - 只保留字母与数字，其他字符视为分隔符
   - 全部转小写
2) 实现 word_count(words) -> dict[str, int]
3) 实现 top_n(counter, n) -> list[tuple[str, int]]
   - 按出现次数降序；次数相同按单词升序
"""


def normalize_words(text: str) -> list[str]:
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


def word_count(words: list[str]) -> dict[str, int]:
    counter: dict[str, int] = {}
    for w in words:
        counter[w] = counter.get(w, 0) + 1
    return counter


def top_n(counter: dict[str, int], n: int) -> list[tuple[str, int]]:
    items = list(counter.items())
    items.sort(key=lambda x: (-x[1], x[0]))
    return items[:n]


def main() -> None:
    text = "Python, python; PYTHON!  Life is short, you need Python."
    words = normalize_words(text)
    c = word_count(words)
    assert c["python"] == 4
    assert c["life"] == 1
    assert top_n(c, 2)[0][0] == "python"
    print("02_data_structures.py OK")


if __name__ == "__main__":
    main()

