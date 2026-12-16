#!/usr/bin/env python3
"""Writes one spreadsheet formula entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = """WHO STILL OWES WHAT (Excel 365, paste in F1)
Data rows 2:9999: A=date B=customer C=amount D=status.
=LET(c,UNIQUE(FILTER(B2:B9999,(B2:B9999<>"")*(D2:D9999="unpaid"))),t,MAP(c,LAMBDA(x,SUMIFS(C2:C9999,B2:B9999,x,D2:D9999,"unpaid"))),n,MAP(c,LAMBDA(x,COUNTIFS(B2:B9999,x,D2:D9999,"unpaid"))),o,MAP(c,LAMBDA(x,MINIFS(A2:A9999,B2:B9999,x,D2:D9999,"unpaid"))),SORT(HSTACK(c,t,n,o),2,-1))
Example in: 2026-11-03|Ani|500|unpaid / 2026-11-20|Budi|300|paid / 2026-12-01|Ani|250|unpaid / 2026-10-15|Citra|900|unpaid
Spills, biggest first: Citra|900|1|2026-10-15 / Ani|750|2|2026-11-03 (format col. 4 as date).
Reach for it at month-end instead of filtering, pivoting and hand-totalling who to chase.
Error checklist: status must read unpaid (case ok; pending/trailing spaces/typos missed); text amounts are silently skipped by SUMIFS (retype/VALUE them); text dates break the oldest column; blank customers dropped; keep ranges equal rows; clear F1:I9999 or #SPILL!; Excel 365 only."""


def validate(entry: str) -> str:
    """Tight character cap, balanced formula parentheses, all four parts."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(entry)}")
    formula = next(line for line in entry.splitlines() if line.startswith("="))
    if formula.count("(") != formula.count(")"):
        raise ValueError("formula parentheses do not balance")
    for part in ("Example in:", "Reach for it", "Error checklist:"):
        if part not in entry:
            raise ValueError(f"missing part: {part}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
