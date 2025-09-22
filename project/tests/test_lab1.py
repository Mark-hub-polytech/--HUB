# tests/test_lab1.py
from core.domain import Cart, Product, Order
from core.transforms import add_to_cart, remove_from_cart, checkout, total_sales
from datetime import datetime

def test_add_to_cart_new():
    c = Cart(id="c1", user_id="u1", items=())
    c2 = add_to_cart(c, "p1", 2)
    assert ("p1", 2) in c2.items

def test_add_to_cart_increment():
    c = Cart(id="c1", user_id="u1", items=(("p1",1),))
    c2 = add_to_cart(c, "p1", 3)
    assert any(pid=="p1" and qty==4 for pid,qty in c2.items)

def test_remove_from_cart():
    c = Cart(id="c1", user_id="u1", items=(("p1",2),("p2",1)))
    c2 = remove_from_cart(c, "p1")
    assert all(pid!="p1" for pid,_ in c2.items)

def test_checkout_total():
    p = Product(id="p1", title="X", price=100, category_id="c1", tags=())
    product_map = {"p1": p}
    c = Cart(id="c1", user_id="u1", items=(("p1",2),))
    o = checkout(c, datetime.now().isoformat(), product_map, "o1")
    assert o.total == 200

def test_total_sales_reduce():
    o1 = Order(id="o1", user_id="u1", items=(("p1",1),), total=100, ts="", status="paid")
    o2 = Order(id="o2", user_id="u2", items=(("p2",2),), total=300, ts="", status="paid")
    assert total_sales((o1,o2)) == 400
