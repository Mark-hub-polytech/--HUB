# core/domain.py
from dataclasses import dataclass
from typing import Tuple, Dict, Any

@dataclass(frozen=True)
class Category:
    id: str
    name: str
    parent_id: str | None

@dataclass(frozen=True)
class Product:
    id: str
    title: str
    price: int              # in cents
    category_id: str
    tags: Tuple[str, ...] = ()

@dataclass(frozen=True)
class User:
    id: str
    name: str
    tier: str  # "regular" | "VIP"

@dataclass(frozen=True)
class Cart:
    id: str
    user_id: str
    items: Tuple[Tuple[str, int], ...] = ()

@dataclass(frozen=True)
class Order:
    id: str
    user_id: str
    items: Tuple[Tuple[str,int], ...]
    total: int
    ts: str
    status: str  # "paid"/"refunded"/"cancelled"

@dataclass(frozen=True)
class Payment:
    id: str
    order_id: str
    amount: int
    ts: str
    method: str

@dataclass(frozen=True)
class Event:
    id: str
    ts: str
    name: str
    payload: Dict[str, Any]

@dataclass(frozen=True)
class Discount:
    id: str
    code: str
    percent: int
    conditions: Dict[str, Any] = None
