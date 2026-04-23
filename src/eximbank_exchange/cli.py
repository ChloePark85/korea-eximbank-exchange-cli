import argparse
import csv
import sys
from typing import List, Dict, Any
from .core import fetch_rates


def _write_csv(rows: List[Dict[str, Any]]):
    if not rows:
        return
    # Normalize headers union
    headers = sorted({k for r in rows for k in r.keys()})
    w = csv.DictWriter(sys.stdout, fieldnames=headers)
    w.writeheader()
    for r in rows:
        w.writerow(r)


def main():
    p = argparse.ArgumentParser(description="Korea Eximbank exchange rates CLI (AP01/AP02/AP12)")
    p.add_argument("--date", help="YYYY-MM-DD or YYYYMMDD; default today (KST)")
    p.add_argument("--table", default="AP01", help="AP01|AP02|AP12; default AP01")
    p.add_argument("--format", default="json", choices=["json", "csv"], help="output format")
    p.add_argument("--filter", dest="currency", help="filter by currency code (e.g., USD, JPY)")
    args = p.parse_args()

    try:
        rows = fetch_rates(date=args.date, table=args.table)
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.currency:
        code = args.currency.upper()
        rows = [r for r in rows if str(r.get("cur_unit", "")).upper() == code]

    if args.format == "csv":
        _write_csv(rows)
    else:
        import json
        json.dump(rows, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
