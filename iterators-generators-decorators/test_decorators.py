from prng import midsquare, MyPRNG
from decorators import shuffle_str_args
from collections.abc import Iterator
from typing import Any


def test_function() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    @shuffle_str_args(prng)
    def foo(a: str, b: int) -> str:
        return a + str(b)
    result: str = foo("hello", 5)
    assert isinstance(result, str) and sorted(result) == sorted("hello5") and len(result) == len("hello5")


def test_class() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    @shuffle_str_args(prng)
    class Boo:
        def method(self, s: str) -> str:
            return s
    obj: Any = Boo()
    result: str = obj.method("test")
    assert isinstance(result, str) and sorted(result) == sorted("test") and len(result) == len("test")

def test_keyword_arguments() -> None:
    prng = MyPRNG(midsquare(1234))

    @shuffle_str_args(prng)
    def example(text: str, number: int) -> tuple[str, int]:
        return text, number

    text, number = example(text="hello", number=42)

    assert sorted(text) == sorted("hello")
    assert number == 42


def test_static_method() -> None:
    prng = MyPRNG(midsquare(1234))

    @shuffle_str_args(prng)
    class Example:
        @staticmethod
        def method(text: str) -> str:
            return text

    result = Example.method("hello")
    assert sorted(result) == sorted("hello")
    assert result != "hello"


def test_class_method() -> None:
    prng = MyPRNG(midsquare(1234))

    @shuffle_str_args(prng)
    class Example:
        @classmethod
        def method(cls, text: str) -> str:
            return text

    result = Example.method("hello")
    assert sorted(result) == sorted("hello")
    assert result != "hello"


def test_log_does_not_expose_sensitive_data(tmp_path) -> None:
    log_file = tmp_path / "calls.log"
    prng = MyPRNG(midsquare(1234))

    @shuffle_str_args(prng, filename=str(log_file))
    def example(text: str) -> str:
        return text

    secret = "SecretPassword123"
    result = example(secret)
    log = log_file.read_text()

    assert secret not in log
    assert result not in log
    assert "processed 1 string argument(s)" in log
