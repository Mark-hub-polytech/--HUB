# core/recursion.py
from typing import Tuple
from .domain import Category, Product

def flatten_categories(cats: Tuple[Category, ...], root: str) -> Tuple[Category, ...]:
    res = []
    def rec(r):
        for c in cats:
            if c.parent_id == r:
                res.append(c)
                rec(c.id)
    rec(root)
    return tuple(res)

def collect_products_recursive(cats: Tuple[Category, ...], prods: Tuple[Product, ...], root_id: str) -> Tuple[Product, ...]:
    acc = set()
    def gather(r):
        acc.add(r)
        for c in cats:
            if c.parent_id == r:
                gather(c.id)
    gather(root_id)
    return tuple(p for p in prods if p.category_id in acc)
