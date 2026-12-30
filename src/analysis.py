"""Group a single authorized ranking snapshot without splitting ties."""

import re
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal


def code(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9_-]{0,31}", value
    ):
        raise ValueError("use local codes")
    return value


def analyze(data):
    cutoff = data["top"]
    if (
        type(cutoff) is not int
        or not 1 <= cutoff <= 5000
        or set(data) != {"status", "top", "records"}
    ):
        raise ValueError("invalid snapshot")
    seen = {}
    for rec in data["records"]:
        if rec.get("category") == "player":
            continue
        if (
            set(rec) != {"category", "rank", "club_id", "sku", "currency", "price"}
            or rec["category"] != "market-values"
            or rec["currency"] != "EUR"
        ):
            raise ValueError("not a EUR ranking")
        key = code(rec["sku"])
        rank, club, price = rec["rank"], code(rec["club_id"]), rec["price"]
        if (
            type(price) is not int
            or not 0 < price <= 10**12
            or type(rank) is not int
            or rank < 1
        ):
            raise ValueError("check rank and valuation")
        if seen.setdefault(key, (rank, club, price)) != (rank, club, price):
            raise ValueError("conflicting observation")
    values = sorted(seen.values(), key=lambda r: -r[2])
    if len(values) < cutoff:
        raise ValueError("not enough observations")
    prev = None
    expected = 0
    clubs = defaultdict(list)
    for number, (rank, club, price) in enumerate(values, 1):
        if price != prev:
            expected = number
        if rank != expected:
            raise ValueError("not a ranking prefix")
        prev = price
        if rank <= cutoff:
            clubs[club].append(price)
    total = sum(sum(group) for group in clubs.values())
    count = sum(map(len, clubs.values()))
    return [
        {
            "club_id": club,
            "players": len(group),
            "value_eur": sum(group),
            "share_pct": str(
                (Decimal(sum(group) * 100) / total).quantize(
                    Decimal("0.01"), rounding=ROUND_HALF_UP
                )
            ),
            "top": cutoff,
            "included": count,
        }
        for club, group in sorted(
            clubs.items(), key=lambda item: (-sum(item[1]), item[0])
        )
    ]
