# Gas Station Toolkit / 加油站小工具

Small, dependency-free tools for the two chores a filling-station
convenience shop does every day. Pure Python 3.10+ standard library —
nothing to install.

## 1. Daily reconciliation （每日差异核对）

Compares the ledger daily report against the control-system daily
report. Ledger cash includes bank-card sales; IC-card sales are
checked separately. Arithmetic uses `Decimal`, so float noise never
appears as a phantom difference.

```bash
python -m gas_station_toolkit reconcile examples/daily.csv
```

CSV columns: `date,cash_qty,cash_amt,bank_qty,bank_amt,ic_qty,ic_amt,
ctrl_cash_qty,ctrl_cash_amt,ctrl_ic_qty,ctrl_ic_amt`
(quantities in litres, amounts in yuan; blank cells count as 0).
Exit code is 1 when any day does not balance, so it can gate a script.

## 2. Expiry watch （理货到期提醒）

Lists shop stock by expiry date and flags `expired` /
`expiring-soon` (within 30 days by default) items.

```bash
python -m gas_station_toolkit expiry examples/inventory.csv
python -m gas_station_toolkit expiry stock.csv --warn-days 45
```

CSV columns: `name,code,expiry_date,quantity`.

## Tests

```bash
python -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE).
