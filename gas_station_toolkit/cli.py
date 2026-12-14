
"""Command line: python -m gas_station_toolkit {reconcile,expiry} file.csv"""
from __future__ import annotations
import argparse, sys
from datetime import date
from .reconcile import reconcile_csv
from .expiry import load_inventory

def main(argv=None):
    p=argparse.ArgumentParser(prog="gas-station-toolkit")
    sub=p.add_subparsers(dest="cmd", required=True)
    r=sub.add_parser("reconcile", help="check daily ledger vs control totals")
    r.add_argument("csv")
    e=sub.add_parser("expiry", help="list stock by expiry date")
    e.add_argument("csv"); e.add_argument("--today", default=None)
    e.add_argument("--warn-days", type=int, default=30)
    a=p.parse_args(argv)
    if a.cmd=="reconcile":
        bad=0
        for d in reconcile_csv(a.csv):
            if d.balanced:
                print(f"{d.date}  OK  cash {d.ledger_cash_qty}L/{d.ledger_cash_amt}  IC {d.ledger_ic_qty}L/{d.ledger_ic_amt}")
            else:
                bad+=1
                print(f"{d.date}  DIFF cash_qty {d.cash_qty_diff} cash_amt {d.cash_amt_diff} ic_qty {d.ic_qty_diff} ic_amt {d.ic_amt_diff}")
        return 1 if bad else 0
    today=date.fromisoformat(a.today) if a.today else date.today()
    for i in load_inventory(a.csv):
        print(f"{i.expiry}  {i.days_left(today):>5}d  {i.status(today,a.warn_days):<13} x{i.quantity:<4} {i.name}")
    return 0

if __name__=="__main__":
    sys.exit(main())
