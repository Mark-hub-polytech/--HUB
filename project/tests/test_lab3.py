# tests/test_lab3.py
from core.memo import top_products, _orders_to_hashable, _products_to_hashable
from core.domain import Product, Order

def sample_data():
    products = (Product("p1","a",100,"c1",()), Product("p2","b",200,"c1",()))
    orders = (Order("o1","u1", (("p1",2),("p2",1)), 400,"t","paid"),)
    return orders, products

def test_top_products_len():
    orders, products = sample_data()
    res = top_products(orders, products, 2)
    assert len(res) == 2

def test_top_products_order():
    orders, products = sample_data()
    res = top_products(orders, products, 1)
    assert res[0][0] in ("p1","p2")

def test_hashable_helpers():
    orders, products = sample_data()
    oh = _orders_to_hashable(orders)
    ph = _products_to_hashable(products)
    assert isinstance(oh, tuple)
    assert isinstance(ph, tuple)

def test_cache_idempotent():
    orders, products = sample_data()
    r1 = top_products(orders, products, 2)
    r2 = top_products(orders, products, 2)
    assert r1 == r2

def test_measure_perf_wrapper_exists():
    from core.memo import measure_performance
    orders, products = sample_data()
    res, t = measure_performance(top_products, orders, products, 2)
    assert isinstance(t, float)
