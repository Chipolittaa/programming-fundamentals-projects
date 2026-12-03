from abc import ABC, abstractmethod
from collections.abc import Iterator
import string


def midsquare(seed: int, N: int = 32) -> Iterator[int]:
    if seed < 0:
        raise ValueError("Seed must be non-negative.")
    if N < 8 or N % 4 != 0:
        raise ValueError("Bit width must be at least 8 and divisible by 4.")
    if seed >= (1 << N):
        raise ValueError("Seed exceeds the selected bit width.")

    current: int = seed
    while True:
        sqr: int = current * current
        shifted: int = sqr >> (N // 2)
        mask: int = (1 << N) - 1
        current = shifted & mask
        yield current


class PRNGBase(ABC):
    @abstractmethod
    def next_int(self) -> int:

        pass

    @abstractmethod
    def next_float(self) -> float:

        pass

    @abstractmethod
    def next_str(self) -> str:

        pass

    @abstractmethod
    def shuffle_str(self, src: str) -> str:

        pass


class MyPRNG(PRNGBase):
    def __init__(self, gen: Iterator[int], bits: int = 32):
        if bits < 8 or bits % 4 != 0:
            raise ValueError("Bit width must be at least 8 and divisible by 4.")

        self.gen: Iterator[int] = iter(gen)
        self.max_int: int = (1 << bits) - 1

    def next_int(self) -> int:
        return next(self.gen)

    def next_float(self) -> float:
        return self.next_int() / (self.max_int + 1)

    def next_str(self) -> str:
        length: int = (self.next_int() % 50) + 1
        chars: list[str] = [string.ascii_letters[self.next_int() % len(string.ascii_letters)] for _ in range(length)]
        return ''.join(chars)

    def shuffle_str(self, src: str) -> str:
        chars: list[str] = list(src)
        for i in range(len(chars) - 1, 0, -1):
            j: int = self.next_int() % (i + 1)
            chars[i], chars[j] = chars[j], chars[i]
        return ''.join(chars)