# tests/test_lab4.py
from core.ftypes import Just, Nothing, Left, Right

def test_just_map_bind():
    j = Just(3)
    assert j.map(lambda x: x+2).get_or_else(0) == 5
    assert j.bind(lambda x: Just(x*2)).get_or_else(0) == 6

def test_nothing_get_or_else():
    n = Nothing()
    assert n.get_or_else(10) == 10

def test_right_left():
    r = Right(5)
    assert r.map(lambda x: x+5).value == 10
    l = Left({"err":"x"})
    assert isinstance(l.map(lambda x:x), Left)

def test_safe_product_like_usage():
    # minimal: use Just/Nothing semantics
    j = Just({"id":"p1"})
    assert j.map(lambda p: p["id"]).get_or_else("") == "p1"

def test_either_bind_behavior():
    r = Right(2)
    assert r.bind(lambda x: Right(x+3)).value == 5
