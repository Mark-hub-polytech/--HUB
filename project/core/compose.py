# core/compose.py
from typing import Callable
def compose(f: Callable, g: Callable):
    return lambda *a, **k: f(g(*a, **k))

def pipe(value, *funcs):
    res = value
    for f in funcs:
        res = f(res)
    return res
