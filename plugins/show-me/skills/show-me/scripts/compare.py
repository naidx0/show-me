#!/usr/bin/env python3
"""Turn paired groups of raw measurements into one Markdown row."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from statistics import median


def number(value):
    whole, dot, tail = format(value, "f").partition(".")
    return (whole + dot + tail.rstrip("0")).rstrip(".")


def compare(path, metric):
    samples = {"old": [], "new": []}
    with open(path, newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source, strict=True)
        headers = rows.fieldnames or []
        if metric == "build" or any(headers.count(h) != 1 for h in ("build", metric)):
            raise ValueError("need unique build and metric columns")
        for row in rows:
            if row["build"] not in samples or None in row or not row[metric]:
                raise ValueError(f"check build and measurement on line {rows.line_num}")
            value = Decimal(row[metric])
            if not value.is_finite() or abs(value.adjusted()) > 100:
                raise ValueError(f"invalid measurement on line {rows.line_num}")
            samples[row["build"]].append(value)
    old, new = samples.values()
    if not old or not new:
        raise ValueError("need both old and new measurements")
    before, after = median(old), median(new)
    delta = after - before
    change = ("+" if delta > 0 else "") + number(delta)
    percent = f"{delta * 100 / before:+.1f}%" if before > 0 else "—"
    print(f"| Median | Before (n={len(old)}) | After (n={len(new)}) | Change | Relative |")
    print("|---|---:|---:|---:|---:|")
    print(f"| {metric} | {number(before)} | {number(after)} | {change} | {percent} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="CSV with build=old or new and a numeric column")
    parser.add_argument("metric", help="column with units, e.g. latency_ms")
    args = parser.parse_args()
    if not args.metric or not all(c.isalnum() or c in "_-% ." for c in args.metric):
        parser.error("use a plain metric name with units")
    try:
        compare(args.csv, args.metric)
    except (OSError, ValueError, InvalidOperation, csv.Error) as exc:
        parser.error(str(exc))
