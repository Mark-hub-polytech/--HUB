# core/service.py
from typing import Tuple, Dict
from .domain import Product, Cart, Order
from .transforms import add_to_cart, remove_from_cart, checkout
from .transforms import total_sales

def products_map(products: Tuple[Product, ...]) -> Dict[str, Product]:
    return {p.id: p for p in products}

# Facade wrappers (pure)
def add_item(cart: Cart, pid: str, qty: int) -> Cart:
    return add_to_cart(cart, pid, qty)

def remove_item(cart: Cart, pid: str) -> Cart:
    return remove_from_cart(cart, pid)

def do_checkout(cart: Cart, ts: str, products: Tuple[Product, ...], order_id: str) -> Order:
    pmap = products_map(products)
    return checkout(cart, ts, pmap, order_id)
