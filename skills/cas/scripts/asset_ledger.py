#!/usr/bin/env python3
"""Keep a ledger of external assets (source, licence, attribution).

Usage:
  python asset_ledger.py add --ledger LEDGER.csv --file NAME --source-url URL --license LICENSE
                             [--author NAME] [--attribution TEXT] [--notes TEXT]
  python asset_ledger.py report --ledger LEDGER.csv      (prints a credits list)
"""
import argparse
import csv
import datetime
import os
import sys

FIELDS = ["date", "file", "source_url", "author", "license", "attribution", "notes"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=["add", "report"])
    p.add_argument("--ledger", required=True)
    p.add_argument("--file")
    p.add_argument("--source-url")
    p.add_argument("--license")
    p.add_argument("--author", default="")
    p.add_argument("--attribution", default="")
    p.add_argument("--notes", default="")
    a = p.parse_args()

    if a.command == "add":
        if not (a.file and a.source_url and a.license):
            print("add needs --file, --source-url and --license", file=sys.stderr)
            sys.exit(2)
        new = not os.path.exists(a.ledger)
        os.makedirs(os.path.dirname(os.path.abspath(a.ledger)), exist_ok=True)
        with open(a.ledger, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerow({"date": datetime.date.today().isoformat(), "file": a.file, "source_url": a.source_url,
                        "author": a.author, "license": a.license, "attribution": a.attribution, "notes": a.notes})
        print(f"Recorded {a.file} ({a.license}).")
    else:
        if not os.path.exists(a.ledger):
            print("No ledger yet.")
            return
        with open(a.ledger, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        print("Credits")
        for r in rows:
            text = r["attribution"] or f"{r['file']} - {r['author'] or 'unknown author'} - {r['license']} - {r['source_url']}"
            print(f"- {text}")
        print(f"\n{len(rows)} asset(s) recorded.")


if __name__ == "__main__":
    main()
