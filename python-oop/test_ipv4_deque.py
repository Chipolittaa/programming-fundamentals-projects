import pytest
from ipv4_deque import IPv4Deque, FormatError, UndoError, RedoError


def test_err():
    with pytest.raises(FormatError):
        a = IPv4Deque(['278.1.1.1'])
    with pytest.raises(TypeError):
        a = IPv4Deque([90])
    with pytest.raises(UndoError):
        IPv4Deque(['1.1.1.1']).undo()
    with pytest.raises(RedoError):
        IPv4Deque(['1.1.1.1']).redo()


def test_append():
    a = IPv4Deque()
    a.append('1.1.1.1')
    assert a == IPv4Deque(['1.1.1.1'])
    a.appendleft('0.0.0.0')
    assert a == IPv4Deque(['0.0.0.0', '1.1.1.1'])


def test_clear():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a.clear()
    assert len(a) == 0


def test_count():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2', '2.2.2.2'])
    assert a.count('2.2.2.2') == 2


def test_extend():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    b = IPv4Deque(['3.3.3.3', '4.4.4.4'])
    a.extend(b)
    assert a == IPv4Deque(['1.1.1.1', '2.2.2.2', '3.3.3.3', '4.4.4.4'])
    a.undo()
    c = IPv4Deque(['5.5.5.5'])
    a.extendleft(c)
    assert a == IPv4Deque(['5.5.5.5', '1.1.1.1', '2.2.2.2'])


def test_index():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    assert a.index('2.2.2.2') == 1


def test_insert():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a.insert(1, '3.3.3.3')
    assert a == IPv4Deque(['1.1.1.1', '3.3.3.3', '2.2.2.2'])


def test_pop():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2', '3.3.3.3'])
    assert a.pop() == '3.3.3.3' and len(a) == 2
    assert a.popleft() == '1.1.1.1' and len(a) == 1


def test_remove():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a.remove('1.1.1.1')
    assert len(a) == 1 and a == IPv4Deque(['2.2.2.2'])


def test_reverse():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a.reverse()
    assert a == IPv4Deque(['2.2.2.2', '1.1.1.1'])


def test_rotate():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2', '3.3.3.3'])
    a.rotate(2)
    assert a == IPv4Deque(['2.2.2.2', '3.3.3.3', '1.1.1.1'])


def test_delitem():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    del a[0]
    assert a == IPv4Deque(['2.2.2.2'])


def test_iadd():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a += '3.3.3.3'
    assert a == IPv4Deque(['1.1.1.1', '2.2.2.2', '3.3.3.3'])


def test_imul():
    a = IPv4Deque(['1.1.1.1', '2.2.2.2'])
    a *= 2
    assert a == IPv4Deque(['1.1.1.1', '2.2.2.2', '1.1.1.1', '2.2.2.2'])


@pytest.mark.parametrize("address", [
    "0.0.0.0",
    "255.255.255.255",
    "127.0.0.1",
    "192.168.1.1",
])
def test_valid_ipv4(address):
    assert IPv4Deque([address])[0] == address


@pytest.mark.parametrize("address", [
    "256.0.0.1",
    "192.168.001.1",
    "192.168.1",
    "192.168.1.1\n",
    "192.168.1.1/24",
    "::1",
    "",
])
def test_invalid_ipv4(address):
    with pytest.raises(FormatError):
        IPv4Deque([address])


def test_setitem_valid():
    a = IPv4Deque(["1.1.1.1"])
    a[0] = "2.2.2.2"
    assert a[0] == "2.2.2.2"


def test_setitem_invalid():
    a = IPv4Deque(["1.1.1.1"])

    with pytest.raises(FormatError):
        a[0] = "invalid_address"

    assert a[0] == "1.1.1.1"


def test_setitem_undo():
    a = IPv4Deque(["1.1.1.1"])
    a[0] = "2.2.2.2"
    a.undo()
    assert a[0] == "1.1.1.1"


def test_failed_pop_preserves_history():
    a = IPv4Deque()

    with pytest.raises(IndexError):
        a.pop()

    with pytest.raises(UndoError):
        a.undo()


def test_failed_remove_preserves_history():
    a = IPv4Deque(["1.1.1.1"])

    with pytest.raises(ValueError):
        a.remove("2.2.2.2")

    with pytest.raises(UndoError):
        a.undo()


def test_failed_operation_preserves_redo():
    a = IPv4Deque()
    a.append("1.1.1.1")
    a.undo()

    with pytest.raises(IndexError):
        a.pop()

    a.redo()
    assert list(a) == ["1.1.1.1"]


def test_multiple_undo_redo():
    a = IPv4Deque(["1.1.1.1"])

    a.append("2.2.2.2")
    a.append("3.3.3.3")

    a.undo()
    assert list(a) == ["1.1.1.1", "2.2.2.2"]

    a.undo()
    assert list(a) == ["1.1.1.1"]

    a.redo()
    assert list(a) == ["1.1.1.1", "2.2.2.2"]

    a.redo()
    assert list(a) == ["1.1.1.1", "2.2.2.2", "3.3.3.3"]


def test_new_operation_clears_redo():
    a = IPv4Deque(["1.1.1.1"])

    a.append("2.2.2.2")
    a.undo()
    a.append("3.3.3.3")

    with pytest.raises(RedoError):
        a.redo()

    assert list(a) == ["1.1.1.1", "3.3.3.3"]


def test_clear_undo_redo():
    a = IPv4Deque(["1.1.1.1", "2.2.2.2"])

    a.clear()
    assert len(a) == 0

    a.undo()
    assert list(a) == ["1.1.1.1", "2.2.2.2"]

    a.redo()
    assert len(a) == 0


def test_extend_from_list():
    a = IPv4Deque(["1.1.1.1"])
    a.extend(["2.2.2.2", "3.3.3.3"])
    assert list(a) == ["1.1.1.1", "2.2.2.2", "3.3.3.3"]


def test_invalid_extend_is_atomic():
    a = IPv4Deque(["1.1.1.1"])

    with pytest.raises(FormatError):
        a.extend(["2.2.2.2", "invalid"])

    assert list(a) == ["1.1.1.1"]

    with pytest.raises(UndoError):
        a.undo()


@pytest.mark.parametrize("method", ["append", "appendleft", "insert"])
def test_nested_deque_rejected(method):
    a = IPv4Deque()
    nested = IPv4Deque(["1.1.1.1"])

    with pytest.raises(TypeError):
        if method == "insert":
            a.insert(0, nested)
        else:
            getattr(a, method)(nested)

    assert len(a) == 0


def test_index_zero_stop():
    a = IPv4Deque(["1.1.1.1"])

    with pytest.raises(ValueError):
        a.index("1.1.1.1", 0, 0)
