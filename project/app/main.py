import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from core.domain import *

import streamlit as st
import json
from pathlib import Path
from core.domain import Product, Category, User, Cart, Order
from core.report import total_sales, top_products_perf
from core.transforms import by_tag, by_price_range, by_category
from core.service import products_map

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "seed.json"

@st.cache_data
def load_seed(path: str):
    with open(path, "r", encoding="utf8") as f:
        raw = json.load(f)
    products = tuple(Product(id=p["id"], title=p["title"], price=p["price"], category_id=p["category_id"], tags=tuple(p.get("tags",[]))) for p in raw["products"])
    categories = tuple(Category(**c) for c in raw["categories"])
    users = tuple(User(**u) for u in raw["users"])
    orders = tuple(Order(id=o["id"], user_id=o["user_id"], items=tuple((pid, qty) for pid, qty in o["items"]), total=o["total"], ts=o["ts"], status=o.get("status","paid")) for o in raw["orders"])
    return {"products": products, "categories": categories, "users": users, "orders": orders}

def show_overview(data):
    st.header("Overview")
    st.metric("Users", len(data["users"]))
    st.metric("Products", len(data["products"]))
    st.metric("Orders", len(data["orders"]))
    st.write("Total sales:", total_sales(data["orders"])/100, "currency")

def show_data(data):
    st.header("Data")
    st.subheader("Sample products")
    for p in data["products"][:10]:
        st.write(f"{p.id} — {p.title} — {p.price/100:.2f}")

def show_functional_core(data):
    st.header("Functional Core")
    st.write("Filters examples:")
    tag = st.text_input("Filter by tag (example: 'sale')", "")
    if tag:
        f = by_tag(tag)
        res = tuple(p for p in data["products"] if f(p))
        st.write(f"Found {len(res)} products with tag '{tag}'")
        for p in res[:20]:
            st.write(f"- {p.title} ({p.id})")

def show_pipelines(data):
    st.header("Pipelines / Recursion")
    st.write("Use core/recursion functions in tests or extend this UI.")

def show_async_frp(data):
    st.header("Async / FRP")
    st.write("Event bus and simple FRP primitives in core/frp.py")

def show_reports(data):
    st.header("Reports")
    res = top_products_perf(data["orders"], data["products"], k=5)
    st.write("Top products (cached):")
    for p in res["result"]:
        st.write(f"- {p[1]} (id={p[0]})")
    st.write("Timing ms - no_cache:", res["no_cache_ms"], " cache:", res["cache_ms"])

def show_tests():
    st.header("Tests")
    st.write("Run `pytest -q` to execute unit tests (tests cover labs 1–4).")

def main():
    st.sidebar.title("Menu")
    menu = st.sidebar.selectbox("Choose", ["Overview","Data","Functional Core","Pipelines","Async/FRP","Reports","Tests","About"])
    data = load_seed(str(DATA))
    if menu == "Overview":
        show_overview(data)
    elif menu == "Data":
        show_data(data)
    elif menu == "Functional Core":
        show_functional_core(data)
    elif menu == "Pipelines":
        show_pipelines(data)
    elif menu == "Async/FRP":
        show_async_frp(data)
    elif menu == "Reports":
        show_reports(data)
    elif menu == "Tests":
        show_tests()
    else:
        st.header("About")
        st.write("Functional shop analytics demo — labs 1–4 implemented.")

if __name__ == "__main__":
    main()
