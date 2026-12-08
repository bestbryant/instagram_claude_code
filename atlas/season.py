"""Seasonal Reels: a schedule row with post_by (e.g. the Christmas Reels, "2026-12-23").

The outage shift aims each one at a slot on or before its post_by date. If it can't make the date, it may still post
for GRACE_DAYS more (a lost slot, a name request moving it one slot, or the posting gap pushing it past midnight).
After that it is out of season and never posts: a Christmas Reel in January reads as a mistake (DIAGNOSIS 8 Dec).
Kept free of heavy imports so tools/shift_queue.py can use it.
"""
from datetime import date, timedelta

GRACE_DAYS = 1


def expiry(item):
    """The last UTC date a seasonal row may post, or None for an ordinary row."""
    return date.fromisoformat(item["post_by"]) + timedelta(days=GRACE_DAYS) if item.get("post_by") else None


def out_of_season(item, now) -> bool:
    """True once `now` (an aware UTC datetime) is past the row's last posting date."""
    last = expiry(item)
    return last is not None and now.date() > last
