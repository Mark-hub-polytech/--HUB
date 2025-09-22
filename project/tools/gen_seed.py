# tools/gen_seed.py
import json
import random
from faker import Faker
from datetime import datetime, timedelta
from pathlib import Path

fake = Faker()
OUT = Path(__file__).resolve().parents[1] / "data" / "seed.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

def random_price():
    return random.randint(100, 10000) * 100  # in cents

def make_categories(cat_count=12):
    cats = []
    for i in range(1, cat_count + 1):
        pid = f"c{i}"
        parent = None if i <= 3 else f"c{random.randint(1,3)}"
        cats.append({"id": pid, "name": fake.word().capitalize(), "parent_id": parent})
    return cats

def make_products(n=120, cat_count=12):
    products = []
    tags_pool = ["new","sale","popular","eco","gift","tech","home"]
    for i in range(1, n+1):
        pid = f"p{i}"
        products.append({
            "id": pid,
            "title": fake.sentence(nb_words=2).strip("."),
            "price": random_price(),
            "category_id": f"c{random.randint(1,cat_count)}",
            "tags": random.sample(tags_pool, k=random.randint(0,3))
        })
    return products

def make_users(n=40):
    users = []
    for i in range(1, n+1):
        users.append({"id": f"u{i}", "name": fake.name(), "tier": "VIP" if random.random() < 0.15 else "regular"})
    return users

def make_orders(products, users, n=80):
    orders = []
    now = datetime.now()
    price_map = {p["id"]: p["price"] for p in products}
    for i in range(1, n+1):
        oid = f"o{i}"
        user = random.choice(users)["id"]
        items = []
        chosen = random.sample(products, k=random.randint(1,5))
        for p in chosen:
            qty = random.randint(1,3)
            items.append([p["id"], qty])
        total = sum(price_map[item[0]] * item[1] for item in items)
        ts = (now - timedelta(days=random.randint(0,30), hours=random.randint(0,23))).isoformat()
        orders.append({"id": oid, "user_id": user, "items": items, "total": total, "ts": ts, "status": "paid"})
    return orders

def main():
    categories = make_categories(12)
    products = make_products(120, cat_count=12)
    users = make_users(40)
    orders = make_orders(products, users, 80)
    data = {"categories": categories, "products": products, "users": users, "orders": orders}
    with OUT.open("w", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("✅ data/seed.json created at", OUT)

if __name__ == "__main__":
    main()
