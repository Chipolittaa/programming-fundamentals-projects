from prng import midsquare, MyPRNG
from collections.abc import Iterator
import pytest
from typing import List


def test_midsquare_create() -> None:
    gen: Iterator[int] = midsquare(1234)
    assert isinstance(gen, Iterator)


def test_midsquare_sequence() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    values: List[int] = [prng.next_int() for _ in range(3)]
    assert len(values) == 3


def test_next_float() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    f: float = prng.next_float()
    assert 0.0 <= f < 1.0


def test_next_str() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    s: str = prng.next_str()
    assert isinstance(s, str) and 1 <= len(s) <= 50

    
def test_shuffle_str() -> None:
    gen: Iterator[int] = midsquare(1234)
    prng: MyPRNG = MyPRNG(gen)
    s: str = "hello"
    shuffled: str = prng.shuffle_str(s)
    assert sorted(shuffled) == sorted(s) and len(shuffled) == len(s)

def test_midsquare_known_sequence() -> None:
    gen = midsquare(123, N=8)

    assert next(gen) == 177
    assert next(gen) == 166
    assert next(gen) == 186


def test_next_float_8bit() -> None:
    prng = MyPRNG(iter([255]), bits=8)
    assert prng.next_float() == 255 / 256


def test_negative_seed() -> None:
    with pytest.raises(ValueError):
        next(midsquare(-1))


@pytest.mark.parametrize("bits", [0, 4, 10])
def test_invalid_bit_width(bits: int) -> None:
    with pytest.raises(ValueError):
        next(midsquare(123, N=bits))

    with pytest.raises(ValueError):
        MyPRNG(iter([1]), bits=bits)


def test_seed_overflow() -> None:
    with pytest.raises(ValueError):
        next(midsquare(256, N=8))


@pytest.mark.parametrize("seed", [0, 255])
def test_valid_seed_boundaries(seed: int) -> None:
    assert 0 <= next(midsquare(seed, N=8)) <= 255
