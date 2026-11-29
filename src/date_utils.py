from __future__ import annotations

import datetime as dt
import sys


def parse_date(date_str: str) -> dt.date:
    try:
        return dt.date.fromisoformat(str(date_str)[:10])
    except ValueError:
        print(f"Warning: Invalid date format '{date_str}', using 1970-01-01 as fallback.", file=sys.stderr)
        return dt.date(1970, 1, 1)


_MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def format_display(date_str: str) -> str:
    """ISO date -> 'Nov 29, 2026' display text."""
    d = parse_date(date_str)
    return f"{_MONTHS[d.month - 1]} {d.day}, {d.year}"
