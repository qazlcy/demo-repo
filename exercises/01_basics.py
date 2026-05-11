"""
练习 01：语法与基本能力

任务清单：
1) 实现 greet(name) -> str，返回一句问候
2) 实现 is_even(n) -> bool，判断是否为偶数
3) 实现 fizz_buzz(n) -> str
   - 能被 3 整除返回 "Fizz"
   - 能被 5 整除返回 "Buzz"
   - 同时满足返回 "FizzBuzz"
   - 否则返回数字本身的字符串
"""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def is_even(n: int) -> bool:
    return n % 2 == 0


def fizz_buzz(n: int) -> str:
    by3 = n % 3 == 0
    by5 = n % 5 == 0
    if by3 and by5:
        return "FizzBuzz"
    if by3:
        return "Fizz"
    if by5:
        return "Buzz"
    return str(n)


def main() -> None:
    assert greet("Python") == "Hello, Python!"
    assert is_even(2) is True
    assert is_even(3) is False
    assert fizz_buzz(3) == "Fizz"
    assert fizz_buzz(5) == "Buzz"
    assert fizz_buzz(15) == "FizzBuzz"
    assert fizz_buzz(7) == "7"
    print("01_basics.py OK")


if __name__ == "__main__":
    main()

