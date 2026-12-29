#!/usr/bin/env python3
"""Fills README.md, chart.svg and data/binance-delistings.csv from the public files of ticklisting.com. Standard library only, no key.

    python3 update.py            from the site
    python3 update.py FOLDER     from copies in a folder (binance-delistings.csv, stats.json), for a try
"""
import csv
import io
import json
import statistics
import sys
from pathlib import Path

from common import cell, chart, clock, put, source, when, write

HERE = Path(__file__).parent
SHOWN = 15
MOMENTS = (("100ms", "0.1 second"), ("1s", "1 second"), ("10s", "10 seconds"), ("1m", "1 minute"))


def lower(v: float | str) -> str:
    """Falls are sizes in the text ("8.7% lower"), negative numbers in the file."""
    return "not known" if v == "" else f"{abs(float(v)):.1f}% lower" if float(v) <= -0.05 else "not lower"


def size(v: float) -> str:
    return f"{v:.1f}%"


def month(iso: str) -> str:
    return f"{when(iso):%B %Y}"


def binance(stats: dict) -> dict:
    return next(r for r in stats["rows"] if r["exchange"] == "binance" and r["side"] == "delisting")


def check(rows: list[dict], stats: dict) -> None:
    """The site's medians against the file's. The file has one decimal, so 0.1 is rounding; more means that one of the two is not what we think it is."""
    own, seen = binance(stats), stats["binance_spot_delistings"]["seen"]
    group = [r for r in rows if r["market"] == "spot" and r["lowest_1s_pct"] != ""]
    if len(rows) != own["measured"] or len(group) != seen["coins"]:
        raise SystemExit(f"the file has {len(rows)} and {len(group)} coins, the site {own['measured']} and {seen['coins']}: nothing written")
    for name, some, k, want in [("all", rows, k, own["typical"][k]) for k in ("1m",)] + [("seen", group, k, seen["lowest"][k]) for k, _ in MOMENTS]:
        got = -statistics.median(float(r[f"lowest_{k}_pct"]) for r in some if r[f"lowest_{k}_pct"] != "")
        if abs(got - want) > 0.2:
            raise SystemExit(f"{name}, {k}: the file says {got:.1f}, the site {want}: nothing written")


def answer(stats: dict) -> str:
    g = stats["binance_spot_delistings"]
    s, days = g["seen"], g["trading_days"]
    low = {k: size(v) for k, v in s["lowest"].items()}
    out = [
        f"- **How fast: {low['100ms']} lower within a tenth of a second, {low['1s']} within 1 second, {low['10s']} within 10 seconds, {low['1m']} within 1 minute.** "
        f"Measured on the {s['coins']} coins Binance removed from its spot market from {month(s['from'])} to {month(s['to'])} whose post our own detector saw: the lowest price of the typical coin (median) against the last one before the post.",
        f"- **There is usually a warning:** {g['removed']['tagged']} of the {g['removed']['coins']} coins removed in the last twelve months had carried Binance's monitoring tag before.",
    ]
    if days:
        out.append(f"- **Time to act:** trading typically ends {days['typical']:g} days after the post ({days['posts']} posts). The post names the day.")
    return "\n".join(out)


def numbers(stats: dict) -> str:
    s, own = stats["binance_spot_delistings"]["seen"], binance(stats)
    out = [f"The {s['coins']} spot coins whose post our own detector saw:", "", "| After our detector saw the post | Lowest price until then | Where the price stood at that moment |", "|---|---|---|"]
    out += [f"| {name} | {lower(-s['lowest'][k])} | {lower(-s['stood'][k])} |" for k, name in MOMENTS]
    out += ["", f"All {own['measured']} coins of Binance's delisting posts from {stats['from'][:10]} to {stats['to'][:10]}, contracts on Binance futures included: {size(own['typical']['1m'])} lower within 1 minute."]
    return "\n".join(out)


def table(rows: list[dict]) -> str:
    out = ["| Coin | Announced (UTC) | Within 0.1 second | 1 second | 10 seconds | 1 minute | Monitoring tag before | Last day of trading |", "|---|---|---|---|---|---|---|---|"]
    for r in [r for r in rows if r["market"] == "spot"][:SHOWN]:
        tag = f"since {cell(r['tagged_on'])}" if r["monitoring_tag"] == "yes" else cell(r["monitoring_tag"]) or "not known"
        out.append(f"| {cell(r['coin'])} | {clock(r['announced_at'])} | " + " | ".join(lower(r[f"lowest_{k}_pct"]) for k, _ in MOMENTS) + f" | {tag} | {cell(r['last_trading_day']) or 'see the post'} |")
    return "\n".join(out)


def picture(stats: dict) -> str:
    s = stats["binance_spot_delistings"]["seen"]
    return chart("How fast the price falls when Binance delists a coin", f"Lowest price of the typical coin (median) until then, against the last one before the post; {month(s['from'])} to {month(s['to'])}", "post",
                 [(name, s["lowest"][k], f"{s['coins']} coins") for k, name in MOMENTS], "TickListing · How far below the price before the post. Past moves promise nothing.", down=True)


def main() -> None:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    text, stats = source(src, "binance-delistings.csv", "/listings/binance-delistings.csv"), json.loads(source(src, "stats.json", "/answers/stats.json"))
    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)
    check(rows, stats)
    readme = HERE / "README.md"
    s = readme.read_text(encoding="utf-8")
    for place, body in (("answer", answer(stats)), ("numbers", numbers(stats)), ("delistings", table(rows))):
        s = put(s, place, body)
    write(HERE / "data" / "binance-delistings.csv", list(reader.fieldnames), [[r[c] for c in reader.fieldnames] for r in rows], 40)
    (HERE / "chart.svg").write_text(picture(stats), encoding="utf-8")
    readme.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    main()
