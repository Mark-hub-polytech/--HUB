# tests/test_lab2.py
from core.transforms import by_price_range, by_tag, by_category
from core.domain import Product, Category
from core.recursion import flatten_categories, collect_products_recursive

def test_by_price_range():
    p = Product(id="p1", title="X", price=500, category_id="c1", tags=())
    assert by_price_range(100,600)(p)
    assert not by_price_range(600,1000)(p)

def test_by_tag():
    p = Product(id="p1", title="X", price=100, category_id="c1", tags=("sale","new"))
    assert by_tag("sale")(p)
    assert not by_tag("no")(p)

def test_flatten_categories():
    cats = (Category("c1","A",None), Category("c2","B","c1"), Category("c3","C","c2"))
    res = flatten_categories(cats, "c1")
    assert len(res) >= 2

def test_collect_products_recursive():
    cats = (Category("c1","A",None), Category("c2","B","c1"))
    prods = (Product("p1","a",100,"c1",()), Product("p2","b",200,"c2",()))
    res = collect_products_recursive(cats, prods, "c1")
    assert len(res) == 2

def test_by_category():
    p = Product("p1","a",100,"c1",())
    assert by_category("c1")(p)
