"""Move every unposted row of the queue later by whole days (the outage rule: never catch up).

    python3 tools/shift_queue.py --days 1            # show what would change
    python3 tools/shift_queue.py --days 1 --apply    # write schedule.json, comments.json and the content files
    python3 tools/shift_queue.py --auto              # after an outage: the fewest whole days that put the next
                                                     # unposted row in the future (add --apply to write)
    python3 tools/shift_queue.py --auto --as-of 2026-12-21T12:15Z   # dry run as if the token came back then:
                                                     # what an outage that long costs (never with --apply)

It shifts not_before on every unposted schedule row (rows marked fixed_date keep their dates, and so do
held rows whose date has already passed, like a cut parked long ago; a new Reel held until it is checked moves),
shifts post_at on every unposted comment, and re-dates each unposted part one's teaser
(short.sign 'Part two, <Weekday>: ...') to the weekday its part two now posts. A part one whose
teaser changed must be re-rendered and checked before it posts (check_item reports it stale).

'Next stop' end cards (short.next, DIAGNOSIS 9 Dec): a seasonal swap prefers a partner no end card links to or
from, so the journey stays intact. Any queued Reel whose next stop no longer posts after it within a day loses the
next stop, and its own dedication (end_kicker) closes the card instead; it too is re-rendered before it posts.

The handover day's open slot (DIAGNOSIS 25 Dec): whole days keep every row's hour, so the queue restarts at its oldest
row's hour (20:00), and a handover between 19:30 and 13:30 leaves that day's 14:00 slot empty. A late seasonal Reel
that would otherwise retire takes that slot if it is still in the Reel's season, at least the posting gap from every
queued row. It is one of the two regular daily slots, not a catch-up.
"""
import argparse
import json
import re
import sys
from datetime import datetime, time, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from atlas.season import expiry, out_of_season  # noqa: E402
CONTENT = ROOT / "content"
CONTENT_FILES = ["launch.json", "halloween.json", "names.json", "sequels.json", "charted.json"]   # as atlas/__main__.py
TEASER = re.compile(r"^Part two, (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday):")


def _iso(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def _z(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


SLOTS = (14, 20)                    # the two daily posting hours, UTC (docs/BACKLOG.md "Posting rate"; tools/add_batch.py)
GAP = timedelta(hours=5)            # the posting gap (the hourly command's --gap-hours 5)
LEAD = timedelta(minutes=30)        # --auto puts the next row at least this far ahead
NEXT_WITHIN = timedelta(hours=24)   # 'next' tolerates one Reel between (batch 8's placement, DIAGNOSIS 22 Nov)


def _next_stop(e):
    """The planet a Reel's end card names as its next stop, or None (a sign-off replaces it; atlas/reel.py)."""
    sh = e.get("short") or {}
    return None if sh.get("sign") else (sh.get("next") or {}).get("name")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int)
    ap.add_argument("--auto", action="store_true", help="shift by the fewest whole days that put the next unposted row "
                    "at least 30 minutes in the future")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--as-of", help="a dry run as if it were this UTC time (e.g. 2026-12-21T12:15Z): when seasonal "
                    "Reels start to retire if the outage lasts that long (DIAGNOSIS 10 Dec)")
    a = ap.parse_args()
    if a.as_of and a.apply:
        ap.error("--as-of is for projections only; --apply always uses the real time")
    now = _iso(a.as_of if a.as_of.endswith(("Z", "+00:00")) else a.as_of + "Z") if a.as_of else datetime.now(timezone.utc)

    schedule = json.loads((CONTENT / "schedule.json").read_text())
    log = json.loads((CONTENT / "published.json").read_text())
    done = {(x["entry"], x["kind"]) for x in log}
    if a.auto:
        floating = [_iso(r["not_before"]) for r in schedule if r["kind"] == "reel" and (r["entry"], r["kind"]) not in done
                    and r.get("not_before") and not r.get("fixed_date") and not (r.get("hold") and _iso(r["not_before"]) < now)
                    and not out_of_season(r, now) and not r.get("retired")]   # a dead Christmas row must not set the shift (8 Dec)
        first = min(floating)
        days = 0
        while first + timedelta(days=days) < now + LEAD:
            days += 1
        print(f"next unposted row: {_z(first)}; behind by {days} day(s); it moves to {_z(first + timedelta(days=days))}")
        if days == 0:
            print("nothing to shift")
            return
        a.days = days
    if a.days is None:
        ap.error("give --days N or --auto")
    delta = timedelta(days=a.days)
    new_slot = {}
    shifted = []                       # the rows this shift moved (the open slot's window is measured from them)
    for row in schedule:
        if (row["entry"], row["kind"]) in done or row.get("fixed_date") or not row.get("not_before"):
            continue
        if row.get("hold") and _iso(row["not_before"]) < now:     # a row parked long ago (008's process cut), not a
            continue                                               # new Reel held until it is checked: leave it be
        if row.get("retired"):                                     # retired out of season earlier: never moves again
            continue
        if out_of_season(row, now):                                # it will never post (atlas/season.py): retire it
            row.update(hold=True, retired=True, note=f"out of season: its season ended {expiry(row)} before the shift; never posted")
            print(f"{row['entry']:5} out of season (post by {row['post_by']}, season over {expiry(row)}): retired, never posts")
            continue
        old = row["not_before"]
        row["not_before"] = _z(_iso(old) + delta)
        new_slot[row["entry"]] = _iso(row["not_before"])
        shifted.append(row)
        print(f"{row['entry']:5} {old} -> {row['not_before']}")


    # a seasonal Reel (post_by, e.g. Christmas) that the shift pushed past its date swaps slots with the latest ordinary
    # floating Reel that still lands on or before that date, so every slot stays filled and nothing misses its season
    # teased pairs never swap: a part one names its part two's weekday on screen, so it must stay just before it
    # one seasonal Reel a day where possible (4 Dec): taking the latest slots crowded four Christmas Reels into the
    # last two days, with no slack for a lost day and each one's first 48 h on Christmas Eve or Day; the latest-dated
    # goes first, so the swapped ones keep their order
    files = {CONTENT / f: json.loads((CONTENT / f).read_text()) for f in CONTENT_FILES if (CONTENT / f).exists()}
    entries = {e["id"]: e for es in files.values() for e in es}
    parked = lambda r: r.get("hold") and _iso(r["not_before"]) < now          # never posts on its slot (see above)
    queued = [r for r in schedule if r["kind"] == "reel" and (r["entry"], r["kind"]) not in done and r.get("not_before")
              and not r.get("retired") and not parked(r) and r["entry"] in entries]
    named = {_next_stop(entries[r["entry"]]) for r in queued}
    # a Reel in a 'Next stop' chain: its end card names the next planet, or the one before names it (9 Dec)
    in_chain = {r["entry"] for r in queued if _next_stop(entries[r["entry"]]) or entries[r["entry"]].get("name") in named}
    part_ones = {tuple(r["after"]) for r in schedule if r.get("after")}
    moved = [r for r in schedule if r["kind"] == "reel" and (r["entry"], r["kind"]) not in done and r.get("not_before")
             and not r.get("fixed_date") and not r.get("after") and (r["entry"], r["kind"]) not in part_ones
             and r["entry"] in new_slot]
    seasonal = [r for r in moved if r.get("post_by")]
    loose = lambda rs: [r for r in rs if r["entry"] not in in_chain]
    order = [r for r in sorted(seasonal, key=lambda r: (r["post_by"], r["not_before"]), reverse=True)
             if r["not_before"][:10] > r["post_by"]]
    pos = {id(r): i for i, r in enumerate(order)}
    taken = {r["not_before"][:10] for r in seasonal if r["not_before"][:10] <= r["post_by"]}
    swapped = set()                    # ordinary rows a swap already moved; a late row takes a fresh one first

    def swap(row, other, note):
        taken.add(other["not_before"][:10])
        swapped.add(id(other))
        print(f"  seasonal: {row['entry']} {row['not_before']} <-> {other['entry']} {other['not_before']} ({note})")
        row["not_before"], other["not_before"] = other["not_before"], row["not_before"]
        new_slot[row["entry"]], new_slot[other["entry"]] = _iso(row["not_before"]), _iso(other["not_before"])

    def by_post_by(rows, quiet=False):
        """Swap each row into the latest ordinary slot on or before its post_by; return the rows that found none.
        quiet: a trial on copies that only counts, so the real pass sees the queue exactly as it was."""
        pool, days = (list(moved), set(taken)) if quiet else (moved, taken)
        missed = []
        for row in rows:
            swaps = [r for r in pool if not r.get("post_by") and r["not_before"][:10] <= row["post_by"]
                     and r["not_before"] < row["not_before"]]
            if not swaps:
                missed.append(row)
                continue
            # first choice: a free day and a partner outside every 'Next stop' chain, so no end card breaks (9 Dec: the
            # chain-blind swap broke five, among them Elsewhere promising Eve, 'Christmas here is always tomorrow', on 4 Jan)
            free_day = [r for r in swaps if r["not_before"][:10] not in days]
            other = max(loose(free_day) or free_day or loose(swaps) or swaps, key=lambda r: r["not_before"])
            if quiet:
                days.add(other["not_before"][:10])
                pool.remove(other)
            else:
                swap(row, other, f"post by {row['post_by']}")
        return missed

    # too few slots by post_by (14 Dec): the Reels whose season runs longest are the ones that go late, not the ones
    # that happen to be dated earliest. The old order sent Eve ("not till tomorrow") and Noel past 23 Dec and kept
    # June, whose joke works in January. Per post_by date, latest first as before, a trial pass counts the shortfall,
    # and the same order then runs without that many of the longest seasons (review, 14 Dec: one count across mixed
    # dates sent late a Reel that had free slots by its own post_by)
    late = []
    for post_by in sorted({r["post_by"] for r in order}, reverse=True):
        group = [r for r in order if r["post_by"] == post_by]
        short = len(by_post_by(group, quiet=True))
        chosen = sorted(group, key=lambda r: (expiry(r), pos[id(r)]))[len(group) - short:] if short else []
        why = f"{len(group) - short} slot(s) by post_by {post_by} for {len(group)} seasonal Reels; the longer seasons go late"
        late += [(r, why) for r in chosen]
        late += [(r, f"no ordinary slot left by post_by {post_by}") for r in by_post_by([r for r in group if r not in chosen])]
    # the handover day's open slot (25 Dec): the regular slot between the check and the shifted queue's first row,
    # which the whole-day shift leaves empty (Crumb, in season on Boxing Day, retired with 26 Dec 14:00 unused)
    opened = set()                     # rows placed in an open slot: no longer the queue's first row

    def open_slot(last):
        """The open regular slot in the day before the shifted queue's first Reel, still in a season ending on `last`
        and at least the posting gap from every queued row; None if there is none. The first Reel is measured now,
        not before the loop: a Reel that left it for an open slot frees its own slot for the next (review, 25 Dec),
        and only Reels count, as for --auto (a process or carousel row may shift into the past)."""
        heads = [_iso(r["not_before"]) for r in shifted
                 if r["kind"] == "reel" and id(r) not in opened and not r.get("retired")]
        if not heads:
            return None
        head = min(heads)
        live = [_iso(r["not_before"]) for r in schedule if (r["entry"], r["kind"]) not in done and r.get("not_before")
                and not r.get("retired") and not parked(r)]
        for d in (1, 0):
            for h in SLOTS:
                s = datetime.combine(head.date() - timedelta(days=d), time(h), timezone.utc)
                if (max(now + LEAD, head - timedelta(days=1)) <= s < head and s.date() <= last
                        and all(abs(s - t) >= GAP for t in live)):
                    return s
        return None

    # a late one takes the earliest ordinary slot still in its own season (atlas/season.py), most time-bound first,
    # preferring a Reel no swap has moved yet; failing that it posts late on its own slot if that is in season, else
    # it takes the handover day's open slot if that is in season, else it retires
    for row, why in sorted(late, key=lambda x: (expiry(x[0]), pos[id(x[0])])):
        last = expiry(row).isoformat()
        swaps = [r for r in moved if not r.get("post_by") and row["post_by"] < r["not_before"][:10] <= last
                 and r["not_before"] < row["not_before"]]
        if swaps:
            swaps = [r for r in swaps if id(r) not in swapped] or swaps
            free_day = [r for r in swaps if r["not_before"][:10] not in taken]
            other = min(loose(free_day) or free_day or loose(swaps) or swaps, key=lambda r: r["not_before"])
            print(f"  WARNING: {row['entry']} goes late ({why}); in season until {last}")
            swap(row, other, f"late, in season until {last}")
        elif _iso(row["not_before"]).date() > expiry(row) and (slot := open_slot(expiry(row))):
            print(f"  WARNING: {row['entry']} goes late ({why}); in season until {last}")
            print(f"  seasonal: {row['entry']} {row['not_before']} -> {_z(slot)} (the open {slot:%H:%M} slot before the "
                  f"shifted queue, in season until {last})")
            row["not_before"] = _z(slot)
            new_slot[row["entry"]] = slot
            opened.add(id(row))
            taken.add(row["not_before"][:10])
        elif _iso(row["not_before"]).date() > expiry(row):
            row["hold"] = row["retired"] = True                # it can't post in season, so it never posts
            row["note"] = f"out of season: no slot by {last} after the {a.days}-day shift; never posted"
            print(f"  WARNING: {row['entry']} must post by {row['post_by']} (in season until {last}) and no ordinary Reel "
                  "is early enough to swap with; retired (held, out of season), its slot stays empty")
        else:
            print(f"  WARNING: {row['entry']} must post by {row['post_by']} and no ordinary Reel is early enough to swap "
                  f"with; it posts late at {row['not_before']}, still in season (atlas/season.py)")

    comments = json.loads((CONTENT / "comments.json").read_text())
    for c in comments:
        if c.get("posted") or not c.get("post_at"):
            continue
        old = c["post_at"]
        c["post_at"] = _z(_iso(old) + delta)
        print(f"comment on {c.get('on')}: {old} -> {c['post_at']}")

    rerender = []
    changed_files = {}
    for path, file_entries in files.items():
        for e in file_entries:
            sign = (e.get("short") or {}).get("sign") or ""
            m = TEASER.match(sign)
            if not m or e["id"] not in new_slot or f"{e['id']}b" not in new_slot:
                continue
            day = new_slot[f"{e['id']}b"].strftime("%A")
            if day != m.group(1):
                e["short"]["sign"] = sign.replace(m.group(1), day, 1)
                changed_files[path] = file_entries
                rerender.append(e["id"])
                print(f"teaser {e['id']}: '{sign}' -> '{e['short']['sign']}'")

    # 'Next stop' end cards, checked on the final order: the named planet must post after this Reel, within a day.
    # One that doesn't (swapped away, retired, or already posted) comes off the card, and the Reel's own dedication
    # (end_kicker) closes it instead, so no end card promises a planet that isn't coming (9 Dec)
    queued = [r for r in schedule if r["kind"] == "reel" and (r["entry"], r["kind"]) not in done and r.get("not_before")
              and not r.get("retired") and not parked(r) and r["entry"] in entries]
    slots = {}
    for r in queued:
        slots.setdefault(entries[r["entry"]].get("name"), []).append(_iso(r["not_before"]))
    for r in sorted(queued, key=lambda r: r["not_before"]):
        e = entries[r["entry"]]
        stop = _next_stop(e)
        if not stop:
            continue
        t = _iso(r["not_before"])
        if any(t < s <= t + NEXT_WITHIN for s in slots.get(stop, [])):
            continue
        when = ", ".join(_z(s) for s in sorted(slots.get(stop, []))) or "never (posted, retired or not queued)"
        print(f"next stop {r['entry']} {e.get('name')} at {r['not_before']} names {stop}, which posts {when}: the end card "
              f"drops it for its dedication ('{(e.get('short') or {}).get('end_kicker', '')}')")
        e["short"].pop("next")
        changed_files.update({p: es for p, es in files.items() if any(x is e for x in es)})
        rerender.append(r["entry"])

    if a.apply:
        dump = lambda obj, ind: json.dumps(obj, indent=ind, ensure_ascii=False) + "\n"
        (CONTENT / "schedule.json").write_text(dump(schedule, 1))   # the files' own indents (checked 17 Nov)
        (CONTENT / "comments.json").write_text(dump(comments, 2))
        for path, entries in changed_files.items():
            path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
        print("written." + (f" Re-render and check: {' '.join(rerender)}" if rerender else ""))
    else:
        print("dry run (add --apply to write)." + (f" Would need re-renders: {' '.join(rerender)}" if rerender else ""))


if __name__ == "__main__":
    main()
