"""Seasonal Reels: a schedule row with post_by (e.g. the Christmas Reels, "2026-12-23").

The outage shift aims each one at a slot on or before its post_by date. If it can't make the date, it may still post
until its season ends: the row's own `expires` date when it has one (14 Dec: each joke sets it; Eve, "not till
tomorrow", is over on Christmas Eve, while Noel's lights stay up all December), else GRACE_DAYS after post_by (a lost
slot, a name request moving it one slot, or the posting gap pushing it past midnight). After that it is out of season
and never posts: a Reel whose joke needs Christmas ahead reads as a mistake after it (DIAGNOSIS 8 Dec), while June,
whose hook never says Christmas, still lands in the first week of January (DIAGNOSIS 14 Dec).
Kept free of heavy imports so tools/shift_queue.py can use it.
"""
from datetime import date, timedelta

GRACE_DAYS = 1


def expiry(item):
    """The last UTC date a seasonal row may post, or None for an ordinary row."""
    if not item.get("post_by"):
        return None
    if item.get("expires"):
        return max(date.fromisoformat(item["expires"]), date.fromisoformat(item["post_by"]))
    return date.fromisoformat(item["post_by"]) + timedelta(days=GRACE_DAYS)


def out_of_season(item, now) -> bool:
    """True once `now` (an aware UTC datetime) is past the row's last posting date."""
    last = expiry(item)
    return last is not None and now.date() > last
