# core/report.py
from typing import Tuple, Dict, Any
from .domain import Order, Product
from .memo import top_products, measure_performance

def total_sales(orders: Tuple[Order, ...]) -> int:
    return sum(o.total for o in orders)

def top_products_report(orders: Tuple[Order, ...], products: Tuple[Product, ...], k: int = 10):
    return top_products(orders, products, k)

def top_products_perf(orders: Tuple[Order, ...], products: Tuple[Product, ...], k: int = 10) -> Dict[str, Any]:
    r1, t1 = measure_performance(top_products, orders, products, k)
    r2, t2 = measure_performance(top_products, orders, products, k)
    return {"no_cache_ms": t1, "cache_ms": t2, "result": r2}
