
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from gas_station_toolkit.reconcile import reconcile_csv, reconcile_row
from gas_station_toolkit.expiry import load_inventory

ROOT=Path(__file__).resolve().parents[1]
class ReconcileTest(unittest.TestCase):
    def test_bank_counts_as_ledger_cash(self):
        d=reconcile_row({"date":"2026-01-01","cash_qty":"10","cash_amt":"80",
          "bank_qty":"2","bank_amt":"16","ic_qty":"5","ic_amt":"39",
          "ctrl_cash_qty":"12","ctrl_cash_amt":"96","ctrl_ic_qty":"5","ctrl_ic_amt":"39"})
        self.assertTrue(d.balanced)
    def test_example_flags_one_day(self):
        rows=reconcile_csv(ROOT/"examples/daily.csv")
        self.assertTrue(rows[0].balanced)
        self.assertFalse(rows[1].balanced)
        self.assertEqual(rows[1].ic_qty_diff, Decimal("25.00"))
class ExpiryTest(unittest.TestCase):
    def test_sorted_and_status(self):
        items=load_inventory(ROOT/"examples/inventory.csv")
        self.assertEqual(items[0].name,"Example biscuits")
        self.assertEqual(items[0].status(date(2026,12,14)),"expiring-soon")
        self.assertEqual(items[0].status(date(2026,12,20)),"expired")
if __name__=="__main__": unittest.main()
