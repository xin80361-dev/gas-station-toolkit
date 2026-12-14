# Contributing

Issues and pull requests are welcome.

- Keep it dependency-free: Python 3.10+ standard library only.
- Money and quantities go through `Decimal`, never `float`.
- Add or update a test in `tests/` for any behaviour change, and make
  sure `python -m unittest discover -s tests` passes.
- Example data must stay fictional — never commit real station figures.
