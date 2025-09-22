# core/memo.py
from functools import lru_cache
import time
from typing import Tuple, Any
from .domain import Order, Product

def _orders_to_hashable(orders: Tuple[Order, ...]) -> Tuple[Tuple[Tuple[str,int], ...], ...]:
    # Convert each Order.items (tuple) to tuple of tuples (already tuple) -> ensures hashable structure
    return tuple(tuple(order.items) for order in orders)

def _products_to_hashable(products: Tuple[Product, ...]) -> Tuple[Tuple[Any, ...], ...]:
    return tuple((p.id, p.title, p.price, p.category_id, p.tags) for p in products)

@lru_cache(maxsize=128)
def _top_products_h(orders_h: Tuple[Tuple[Tuple[str,int], ...], ...], products_h: Tuple[Tuple[Any, ...], ...], k: int = 10):
    # orders_h: tuple of order_items tuples
    product_sales = {}
    for order_items in orders_h:
        for pid, qty in order_items:
            product_sales[pid] = product_sales.get(pid, 0) + qty
    sorted_products = sorted(products_h, key=lambda p: product_sales.get(p[0], 0), reverse=True)
    return tuple(sorted_products[:k])

def top_products(orders: Tuple[Order, ...], products: Tuple[Product, ...], k: int = 10):
    return _top_products_h(_orders_to_hashable(orders), _products_to_hashable(products), k)

def measure_performance(func, *args, **kwargs):
    start = time.time() * 1000
    res = func(*args, **kwargs)
    end = time.time() * 1000
    return res, end - start
