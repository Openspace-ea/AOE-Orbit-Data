#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Load an AOE snapshot (local path or URL) and filter rows by name/inclination.

Examples:
  python examples/python/load_and_filter.py
  python examples/python/load_and_filter.py data/latest.json --name starlink
  python examples/python/load_and_filter.py --min-inc 40 --max-inc 60
"""

import argparse
import json
import os
import urllib.request

RAW_URL = "https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load(path):
    if path.startswith(("http://", "https://")):
        with urllib.request.urlopen(path, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def main():
    parser = argparse.ArgumentParser(description="Load and filter the AOE window sample.")
    parser.add_argument(
        "path",
        nargs="?",
        default=os.path.join(REPO_ROOT, "data", "latest.json"),
        help="Local snapshot path (default: data/latest.json) or raw URL",
    )
    parser.add_argument("--name", default="", help="Case-insensitive name substring filter")
    parser.add_argument("--min-inc", type=float, default=None, help="Minimum inclination (deg)")
    parser.add_argument("--max-inc", type=float, default=None, help="Maximum inclination (deg)")
    args = parser.parse_args()

    doc = load(args.path)
    needle = args.name.lower().strip()

    def keep(row):
        if needle and needle not in str(row.get("name", "")).lower():
            return False
        inc = row.get("inclination")
        if isinstance(inc, (int, float)):
            if args.min_inc is not None and inc < args.min_inc:
                return False
            if args.max_inc is not None and inc > args.max_inc:
                return False
        return True

    rows = [row for row in doc.get("items", []) if keep(row)]
    print("snapshot_utc:", doc.get("snapshot_utc"), "| rows:", len(rows), "/", len(doc.get("items", [])))
    print("%-8s %-24s %9s %10s %17s" % ("NORAD", "NAME", "INC(deg)", "PERIOD(min)", "PERIGEE/APOGEE"))
    print("-" * 74)
    for row in rows:
        print(
            "%-8s %-24s %9s %10s %17s"
            % (
                row.get("noradId", ""),
                str(row.get("name", ""))[:24],
                "%.3f" % row["inclination"] if "inclination" in row else "-",
                "%.3f" % row["period"] if "period" in row else "-",
                "%.1f/%.1f" % (row.get("perigee", 0), row.get("apogee", 0))
                if "perigee" in row and "apogee" in row
                else "-",
            )
        )


if __name__ == "__main__":
    main()
