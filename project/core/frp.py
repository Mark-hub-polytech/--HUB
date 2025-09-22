# core/frp.py
from typing import Callable, Dict, List, Tuple
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Event:
    id: str
    ts: str
    name: str
    payload: dict

class EventBus:
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}
        self.history: List[Event] = []
    def subscribe(self, event_type: str, fn: Callable):
        self.subscribers.setdefault(event_type, []).append(fn)
    def publish(self, event_type: str, payload: dict):
        ev = Event(id=str(len(self.history)+1), ts=datetime.now().isoformat(), name=event_type, payload=payload)
        self.history.append(ev)
        for fn in self.subscribers.get(event_type, []):
            fn(ev)
    def get_history(self) -> Tuple[Event, ...]:
        return tuple(self.history)
