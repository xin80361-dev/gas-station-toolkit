
"""Sort convenience-store stock by expiry and flag what needs attention."""
from __future__ import annotations
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

@dataclass
class StockItem:
    name: str
    expiry: date
    quantity: int
    code: str = ""
    def days_left(self, today): return (self.expiry - today).days
    def status(self, today, warn_days=30):
        left = self.days_left(today)
        if left < 0: return "expired"
        if left <= warn_days: return "expiring-soon"
        return "ok"

def load_inventory(path):
    items=[]
    with Path(path).open(newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            if not (row.get("name") or "").strip(): continue
            items.append(StockItem(
                name=row["name"].strip(),
                expiry=date.fromisoformat(row["expiry_date"].strip()),
                quantity=int((row.get("quantity") or "0").strip() or 0),
                code=(row.get("code") or "").strip()))
    return sorted(items, key=lambda i: (i.expiry, i.name))
