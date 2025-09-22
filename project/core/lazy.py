# core/lazy.py
from typing import Iterable, Iterator, Callable, Any
from heapq import nlargest

def lazy_orders_stream(orders: Iterable):
    for o in orders:
        yield o

def lazy_top_k(iterable: Iterable, key: Callable[[Any], int], k: int):
    # simple wrapper: uses heapq.nlargest (not truly streaming top-k for infinite)
    return nlargest(k, iterable, key=key)
