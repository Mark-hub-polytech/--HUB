# core/ftypes.py
from typing import Generic, TypeVar, Callable

T = TypeVar("T")
U = TypeVar("U")
E = TypeVar("E")

class Maybe(Generic[T]):
    def map(self, f: Callable[[T], U]):
        raise NotImplementedError
    def bind(self, f: Callable[[T], "Maybe[U]"]):
        raise NotImplementedError
    def get_or_else(self, default: T):
        raise NotImplementedError

class Just(Maybe):
    def __init__(self, value):
        self.value = value
    def map(self, f):
        return Just(f(self.value))
    def bind(self, f):
        return f(self.value)
    def get_or_else(self, default):
        return self.value

class Nothing(Maybe):
    def map(self, f):
        return Nothing()
    def bind(self, f):
        return Nothing()
    def get_or_else(self, default):
        return default

class Either(Generic[E, T]):
    def map(self, f):
        raise NotImplementedError
    def bind(self, f):
        raise NotImplementedError

class Left(Either):
    def __init__(self, error):
        self.error = error
    def map(self, f):
        return Left(self.error)
    def bind(self, f):
        return Left(self.error)

class Right(Either):
    def __init__(self, value):
        self.value = value
    def map(self, f):
        return Right(f(self.value))
    def bind(self, f):
        return f(self.value)
