#!/usr/bin/env python3
"""Turn measurements into Markdown that reads anywhere, plus an optional SVG."""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from html import escape
from statistics import median

BLOCKS = " ▏▎▍▌▋▊▉█"
SPARKS = "▁▂▃▄▅▆▇█"
WIDTH = 24
STYLE = """<style>
svg{font:13px system-ui,sans-serif}.bg{fill:#fff}.t{fill:#191919}.s{fill:#666}.g{stroke:#ddd}
.now{fill:#257de0}.was{fill:#8a8a8a}.line{stroke:#257de0;stroke-width:2;fill:none;stroke-linejoin:round;stroke-linecap:round}
.ring{stroke:#fff;stroke-width:2}.mid{stroke:#191919;stroke-width:2}
@media(prefers-color-scheme:dark){.bg{fill:#191919}.t{fill:#efefef}.s{fill:#9c9c9c}.g{stroke:#3a3a3a}
.now{fill:#338ced}.line{stroke:#338ced}.ring{stroke:#191919}.mid{stroke:#efefef}}
</style>"""


def number(value):
    whole, dot, tail = format(value, "f").partition(".")
    return (whole + dot + tail.rstrip("0")).rstrip(".")


def parse(text, line):
    value = Decimal(text)
    if not value.is_finite() or abs(value.adjusted()) > 100:
        raise ValueError(f"invalid measurement on line {line}")
    return value


def read(path, *columns):
    with open(path, newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source, strict=True)
        headers = rows.fieldnames or []
        if len(set(columns)) != len(columns) or any(headers.count(h) != 1 for h in columns):
            raise ValueError("need unique columns named " + " and ".join(columns))
        for row in rows:
            if None in row or any(row[h] is None for h in columns):
                raise ValueError(f"wrong number of cells on line {rows.line_num}")
            yield rows.line_num, [row[h].strip() for h in columns]


def bar(value, top):
    """A bar from zero. A small value still leaves a mark."""
    eighths = int(value * WIDTH * 8 / top) if top else 0
    if value > 0:
        eighths = max(eighths, 1)
    return ("█" * (eighths // 8) + BLOCKS[eighths % 8].strip()).ljust(WIDTH)


def fence(lines):
    print("\n```text\n" + "\n".join(line.rstrip() for line in lines) + "\n```")


def label(text):
    text = " ".join(text.replace("`", "'").split())
    return text if len(text) <= 28 else text[:27] + "…"


def save(path, title, height, body):
    """Never overwrite: an old chart beside new numbers is false evidence."""
    with open(path, "x", encoding="utf-8") as out:
        out.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {height}" role="img" '
                  f'aria-label="{escape(title)}">{STYLE}<rect class="bg" width="640" height="{height}"/>'
                  f'<text class="t" x="20" y="28" font-weight="600">{escape(title)}</text>'
                  + "".join(body) + "</svg>\n")
    print(f"\nChart saved to {path}")


def tail(values, better):
    """The bad end of the runs. A median alone can hide a regression there."""
    ordered = sorted(values, reverse=better == "higher")
    if len(values) >= 20:
        return ordered[-(-len(values) * 95 // 100) - 1]
    return ordered[-1]


def compare(args):
    samples = {"old": [], "new": []}
    for line, (build, value) in read(args.csv, "build", args.metric):
        if build not in samples or not value:
            raise ValueError(f"check build and measurement on line {line}")
        samples[build].append(parse(value, line))
    old, new = samples.values()
    if not old or not new:
        raise ValueError("need both old and new measurements")

    print(f"| {args.metric} | Before (n={len(old)}) | After (n={len(new)}) | Change | Relative |")
    print("|---|---:|---:|---:|---:|")
    rows = [("Median", median(old), median(new))]
    if min(len(old), len(new)) >= 20:
        rows.append(("p5" if args.better == "higher" else "p95", tail(old, args.better), tail(new, args.better)))
    for name, before, after in rows:
        delta = after - before
        verdict = ""
        if args.better and delta:
            verdict = " better" if (delta < 0) == (args.better == "lower") else " **worse**"
        percent = f"{delta * 100 / before:+.1f}%" if before > 0 else "—"
        print(f"| {name} | {number(before)} | {number(after)} | "
              f"{'+' if delta > 0 else ''}{number(delta)}{verdict} | {percent} |")
    print(f"| Range | {number(min(old))}–{number(max(old))} | {number(min(new))}–{number(max(new))} | | |")

    before, after = rows[0][1:]
    notes = []
    if before <= 0:
        notes.append("No percentage, because the baseline isn't above zero.")
    if min(new) <= before <= max(new) and min(old) <= after <= max(old):
        notes.append("Each median sits inside the other side's range. Don't claim a clear change.")
    few = min(len(old), len(new)) < 5
    if few:
        notes.append("Fewer than 5 runs on a side, so no chart. Treat this as a rough check.")
    if notes:
        print("\n" + "\n".join(notes))
    if few:
        return
    top = max(old + new)
    if min(old + new) >= 0 and top > 0:
        if len(rows) == 1:
            rows.append(("Lowest" if args.better == "higher" else "Highest", tail(old, args.better), tail(new, args.better)))
        peak = max(value for row in rows for value in row[1:])
        fence([f"{name:7}  {side}  {bar(value, peak)}  {number(value)} {args.metric}"
               for title, *pair in rows
               for name, side, value in ((title, "Before", pair[0]), ("", "After ", pair[1]))])
        if args.svg:
            body, x = [], lambda v: 90 + float(v / top) * 440
            for row, (name, kind, values) in enumerate((("Before", "was", old), ("After", "now", new))):
                y = 66 + row * 44
                body.append(f'<text class="t" x="20" y="{y + 5}">{name}</text>'
                            f'<line class="g" x1="90" x2="530" y1="{y}" y2="{y}"/>')
                body += [f'<circle class="{kind}" fill-opacity=".6" cx="{x(v):.1f}" cy="{y}" r="5"/>' for v in values]
                mid = median(values)
                body.append(f'<line class="mid" x1="{x(mid):.1f}" x2="{x(mid):.1f}" y1="{y - 12}" y2="{y + 12}"/>'
                            f'<text class="t" x="545" y="{y + 5}" font-weight="600">{number(mid)}</text>')
            body.append(f'<text class="s" x="90" y="148">0</text>'
                        f'<text class="s" x="530" y="148" text-anchor="end">{number(top)}</text>'
                        f'<text class="s" x="310" y="148" text-anchor="middle">Each dot is one run. The tick is the median.</text>')
            better = f", {args.better} is better" if args.better else ""
            save(args.svg, args.title or args.metric + better, 166, body)


def bars(args):
    rows = []
    for line, (name, value) in read(args.csv, args.label, args.metric):
        if not name or not value:
            raise ValueError(f"missing name or value on line {line}")
        rows.append((label(name), parse(value, line)))
    if len({name for name, _ in rows}) != len(rows):
        raise ValueError("repeated names, combine them first")
    if any(value < 0 for _, value in rows):
        raise ValueError("negative values need a table, not bars from zero")
    rows.sort(key=lambda row: -row[1])
    total = sum(value for _, value in rows)
    if not total:
        raise ValueError("nothing to draw, every value is zero")

    def shown(value):
        share = f" ({value * 100 / total:.0f}%)" if args.share else ""
        return f"{number(value)} {args.metric}{share}"

    if len(rows) < 3:
        print(" · ".join(f"{name} {shown(value)}" for name, value in rows))
        return
    kept, rest = rows[:8], rows[8:]
    if rest and args.share:
        kept.append((f"Other ({len(rest)})", sum(value for _, value in rest)))
    top, wide = max(value for _, value in kept), max(len(name) for name, _ in kept)
    fence([f"{name.ljust(wide)}  {bar(value, top)}  {shown(value)}" for name, value in kept])
    note = f"{len(rest)} smaller rows not shown." if rest and not args.share else ""
    if note:
        print("\n" + note)
    if args.svg:
        body = []
        for row, (name, value) in enumerate(kept):
            y, size = 46 + row * 28, max(float(value / top) * 290, 1 if value else 0)
            kind = "was" if name.startswith("Other (") else "now"
            body.append(f'<text class="t" x="200" y="{y + 13}" text-anchor="end">{escape(name)}</text>'
                        f'<path class="{kind}" d="M210 {y}h{max(size - 4, 0):.1f}q{min(size, 4):.1f} 0 {min(size, 4):.1f} 4v10'
                        f'q0 4 -{min(size, 4):.1f} 4h-{max(size - 4, 0):.1f}z"/>'
                        f'<text class="t" x="{218 + size:.1f}" y="{y + 13}">{escape(shown(value))}</text>')
        height = 62 + len(kept) * 28
        body.append(f'<text class="s" x="210" y="{height - 6}">{note}</text>')
        save(args.svg, args.title or args.metric, height, body)


def trend(args):
    points = [(label(name), parse(value, line) if value else None)
              for line, (name, value) in read(args.csv, args.label, args.metric)]
    seen = [(name, value) for name, value in points if value is not None]
    if not seen:
        raise ValueError("no measurements")
    values = [value for _, value in seen]
    low, high = min(values), max(values)
    print(f"{args.metric} · {seen[0][0]} **{number(values[0])}** → {seen[-1][0]} **{number(values[-1])}** · "
          f"low {number(low)}, high {number(high)}, {len(seen)} points")
    gaps = len(points) - len(seen)
    if len(seen) < 5:
        print("\nFewer than 5 points, so no chart.")
        return
    if len(points) <= 60:
        def spark(value):
            if value is None:
                return "·"
            return SPARKS[int((value - low) * 7 / (high - low))] if high > low else SPARKS[3]
        fence(["".join(spark(value) for _, value in points)])
        print(f"\nHeight runs from {number(low)} to {number(high)}, not from zero."
              + (f" {gaps} missing, shown as ·" if gaps else ""))
    elif not args.svg:
        print("\nToo many points for a text chart. Use --svg.")
    if args.svg:
        floor = Decimal(0) if 0 <= low < high / 2 else low
        ceiling = high if high > floor else floor + 1
        x = lambda i: 90 + i * 470 / (len(points) - 1)
        y = lambda v: 200 - float((v - floor) / (ceiling - floor)) * 140
        body = [f'<line class="g" x1="90" x2="560" y1="{at}" y2="{at}"/>'
                f'<text class="s" x="80" y="{at + 4}" text-anchor="end">{number(value)}</text>'
                for at, value in ((200, floor), (60, ceiling))]
        run = []
        for i, (_, value) in enumerate(points + [("", None)]):
            if value is not None:
                run.append((x(i), y(value)))
            elif run:
                path = " ".join(f"{a:.1f},{b:.1f}" for a, b in run)
                body.append(f'<polyline class="line" points="{path}"/>' if len(run) > 1
                            else f'<circle class="now" cx="{run[0][0]:.1f}" cy="{run[0][1]:.1f}" r="3"/>')
                run = []
        last = max(i for i, (_, value) in enumerate(points) if value is not None)
        body.append(f'<circle class="now ring" cx="{x(last):.1f}" cy="{y(values[-1]):.1f}" r="5"/>'
                    f'<text class="t" x="{x(last) + 12:.1f}" y="{y(values[-1]) + 5:.1f}" font-weight="600">{number(values[-1])}</text>'
                    f'<text class="s" x="90" y="222">{escape(points[0][0])}</text>'
                    f'<text class="s" x="560" y="222" text-anchor="end">{escape(points[-1][0])}</text>')
        warn = ([f"Scale starts at {number(floor)}, not zero."] if floor else []) + (["Breaks are missing data."] if gaps else [])
        body.append(f'<text class="s" x="90" y="244">{" ".join(warn)}</text>')
        save(args.svg, args.title or args.metric, 258, body)


def meter(args):
    done, total = parse(args.done, 1), parse(args.total, 1)
    if done < 0 or total <= 0:
        raise ValueError("need done of zero or more and a total above zero")
    share = done * 100 / total
    # Round down, so 479 of 480 never reads as finished.
    percent = int(share) if share == int(share) or share < 99 else int(share * 10) / 10
    percent = "<1" if 0 < share < 1 else percent
    cells = max(min(int(done * 20 / total), 20), 1 if done else 0)
    unit = f" {label(args.unit)}" if args.unit else ""
    over = f", over by {number(done - total)}{unit}" if done > total else ""
    print(f"`{'█' * cells}{'░' * (20 - cells)}` {number(done)} / {number(total)}{unit} ({percent}%{over})")


def main():
    # Windows consoles default to an encoding without block characters.
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    kinds = parser.add_subparsers(dest="kind", required=True)
    kind = kinds.add_parser("compare", help="before and after, from raw runs tagged old or new")
    kind.add_argument("csv")
    kind.add_argument("metric", help="column with units, e.g. ms")
    kind.add_argument("--better", choices=("lower", "higher"))
    kind.set_defaults(run=compare)
    for name, run, text in (("bars", bars, "one value per named thing, largest first"),
                            ("trend", trend, "one value over time, in file order")):
        kind = kinds.add_parser(name, help=text)
        kind.add_argument("csv")
        kind.add_argument("label", help="column with names or times")
        kind.add_argument("metric", help="column with units, e.g. kB")
        kind.set_defaults(run=run)
        if name == "bars":
            kind.add_argument("--share", action="store_true", help="values are parts of one whole")
    for kind in kinds.choices.values():
        kind.add_argument("--svg", metavar="FILE", help="also write a chart image to a new file")
        kind.add_argument("--title", help="say what the chart shows, in words")
    kind = kinds.add_parser("meter", help="progress or a budget, e.g. 312 480 items")
    kind.add_argument("done")
    kind.add_argument("total")
    kind.add_argument("unit", nargs="?", default="")
    kind.set_defaults(run=meter)
    args = parser.parse_args()
    metric = getattr(args, "metric", "ok")
    if not metric or not all(c.isalnum() or c in "_-% ./" for c in metric):
        parser.error("use a plain metric name with units")
    try:
        args.run(args)
    except (OSError, ValueError, InvalidOperation, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
