
"""Reconcile ledger totals against control-system totals.

Ledger cash includes bank-card sales (a common convention in station
daily reports); IC-card sales are reconciled separately.  All money and
quantity arithmetic uses Decimal so 0.1-style float noise never shows up
as a phantom difference.
"""
from __future__ import annotations
import csv
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path

def _d(row, key):
    value = (row.get(key) or "").strip()
    return Decimal(value) if value else Decimal("0")

@dataclass
class DayResult:
    date: str
    ledger_cash_qty: Decimal
    ledger_cash_amt: Decimal
    ctrl_cash_qty: Decimal
    ctrl_cash_amt: Decimal
    ledger_ic_qty: Decimal
    ledger_ic_amt: Decimal
    ctrl_ic_qty: Decimal
    ctrl_ic_amt: Decimal

    @property
    def cash_qty_diff(self): return self.ledger_cash_qty - self.ctrl_cash_qty
    @property
    def cash_amt_diff(self): return self.ledger_cash_amt - self.ctrl_cash_amt
    @property
    def ic_qty_diff(self): return self.ledger_ic_qty - self.ctrl_ic_qty
    @property
    def ic_amt_diff(self): return self.ledger_ic_amt - self.ctrl_ic_amt
    @property
    def balanced(self):
        return not any((self.cash_qty_diff, self.cash_amt_diff,
                        self.ic_qty_diff, self.ic_amt_diff))

def reconcile_row(row):
    return DayResult(
        date=(row.get("date") or "").strip(),
        ledger_cash_qty=_d(row,"cash_qty")+_d(row,"bank_qty"),
        ledger_cash_amt=_d(row,"cash_amt")+_d(row,"bank_amt"),
        ctrl_cash_qty=_d(row,"ctrl_cash_qty"),
        ctrl_cash_amt=_d(row,"ctrl_cash_amt"),
        ledger_ic_qty=_d(row,"ic_qty"),
        ledger_ic_amt=_d(row,"ic_amt"),
        ctrl_ic_qty=_d(row,"ctrl_ic_qty"),
        ctrl_ic_amt=_d(row,"ctrl_ic_amt"),
    )

def reconcile_csv(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as fh:
        return [reconcile_row(r) for r in csv.DictReader(fh) if any(r.values())]
