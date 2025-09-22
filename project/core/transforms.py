# core/transforms.py
from typing import Tuple, Callable
from .domain import Cart, Product, Order
from functools import reduce

# Lab1: immutable pure functions for cart/order

def add_to_cart(cart: Cart, product_id: str, qty: int) -> Cart:
    items = list(cart.items)
    for idx, (pid, q) in enumerate(items):
        if pid == product_id:
            items[idx] = (pid, q + qty)
            break
    else:
        items.append((product_id, qty))
    return Cart(id=cart.id, user_id=cart.user_id, items=tuple(items))

def remove_from_cart(cart: Cart, product_id: str) -> Cart:
    new_items = tuple((pid,q) for pid,q in cart.items if pid != product_id)
    return Cart(id=cart.id, user_id=cart.user_id, items=new_items)

def checkout(cart: Cart, ts: str, products_map: dict, order_id: str) -> Order:
    total = sum(products_map[pid].price * qty for pid, qty in cart.items)
    return Order(id=order_id, user_id=cart.user_id, items=cart.items, total=total, ts=ts, status="paid")

def total_sales(orders: Tuple[Order, ...]) -> int:
    return reduce(lambda acc, o: acc + o.total, orders, 0)

# Lab2: closures (HOF)
def by_category(cat_id: str) -> Callable[[Product], bool]:
    return lambda p: p.category_id == cat_id

def by_price_range(min_p: int, max_p: int) -> Callable[[Product], bool]:
    return lambda p: min_p <= p.price <= max_p

def by_tag(tag: str) -> Callable[[Product], bool]:
    return lambda p: tag in p.tags

def by_user_tier(tier: str):
    return lambda user: user.tier == tier
