from collections import deque
from ipaddress import IPv4Address


class FormatError(Exception):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"'{self.name}' is not a valid IPv4 address."


class UndoError(Exception):
    def __str__(self):
        return "No states available to undo."


class RedoError(Exception):
    def __str__(self):
        return "No states available to redo."


def is_ipv4(*args) -> bool:
    for value in args:
        if isinstance(value, IPv4Deque):
            is_ipv4(*value)
        elif isinstance(value, str):
            try:
                IPv4Address(value)
            except ValueError:
                raise FormatError(value) from None
        else:
            raise TypeError("IPv4 address must be a string.")

    return True


class IPv4Deque(deque):
    def __init__(self, args=()):
        values = tuple(args)
        for value in values:
            if not isinstance(value, str):
                raise TypeError("IPv4 address must be a string.")
            is_ipv4(value)
        super().__init__(values)
        self.__undo_list = []
        self.__redo_list = []

    def _mutate(self, operation, *args):
        previous = self.copy()
        result = operation(*args)
        self.__undo_list.append(previous)
        self.__redo_list.clear()
        return result

    def append(self, ipv4):
        if not isinstance(ipv4, str):
            raise TypeError("IPv4 address must be a string.")
        is_ipv4(ipv4)
        return self._mutate(super().append, ipv4)

    def appendleft(self, ipv4):
        if not isinstance(ipv4, str):
            raise TypeError("IPv4 address must be a string.")
        is_ipv4(ipv4)
        return self._mutate(super().appendleft, ipv4)

    def clear(self):
        return self._mutate(super().clear)

    def count(self, ipv4):
        is_ipv4(ipv4)
        return super().count(ipv4)

    def extend(self, values):
        values = tuple(values)
        for value in values:
            if not isinstance(value, str):
                raise TypeError("IPv4 address must be a string.")
            is_ipv4(value)
        return self._mutate(super().extend, values)

    def extendleft(self, values):
        values = tuple(values)
        for value in values:
            if not isinstance(value, str):
                raise TypeError("IPv4 address must be a string.")
            is_ipv4(value)
        return self._mutate(super().extendleft, values)

    def index(self, ipv4, start=None, stop=None):
        is_ipv4(ipv4)
        return super().index(ipv4, start if start is not None else 0, stop if stop is not None else len(self))

    def insert(self, index, ipv4):
        if not isinstance(ipv4, str):
            raise TypeError("IPv4 address must be a string.")
        is_ipv4(ipv4)
        return self._mutate(super().insert, index, ipv4)
    
    def pop(self):
        return self._mutate(super().pop)
    
    def popleft(self):
        return self._mutate(super().popleft)

    def redo(self):
        if not self.__redo_list:
            raise RedoError

        self.__undo_list.append(self.copy())
        previous = self.__redo_list.pop()
        super().clear()
        super().extend(previous)

    def remove(self, ipv4):
        is_ipv4(ipv4)
        return self._mutate(super().remove, ipv4)
    
    def reverse(self):
        return self._mutate(super().reverse)
    
    def rotate(self, n=1):
        return self._mutate(super().rotate, n)

    def undo(self):
        if not self.__undo_list:
            raise UndoError

        self.__redo_list.append(self.copy())
        previous = self.__undo_list.pop()
        super().clear()
        super().extend(previous)

    def __delitem__(self, key):
        return self._mutate(super().__delitem__, key)

    def __iadd__(self, other):
        self.extend([other] if isinstance(other, str) else other)
        return self

    def __imul__(self, value):
        return self._mutate(super().__imul__, value)

    def __setitem__(self, key, ipv4):
        if not isinstance(ipv4, str):
            raise TypeError("IPv4 address must be a string.")

        is_ipv4(ipv4)

        previous = self.copy()
        super().__setitem__(key, ipv4)
        self.__undo_list.append(previous)
        self.__redo_list.clear()
