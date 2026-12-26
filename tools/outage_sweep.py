"""Project the outage at every hourly check, not just a few hand-picked times (DIAGNOSIS 17 Dec).

    python3 tools/outage_sweep.py                         # every :07 check from the next one until the last
                                                          # seasonal Reel's season ends
    python3 tools/outage_sweep.py --to 2026-12-25T00:00Z  # stop earlier

The handover happens at the first hourly check (minute 7) after the token comes back, so each check is one
possible return. For each, this runs `tools/shift_queue.py --auto --as-of <check>` (a dry run that never writes)
and reads what it prints:
  - the shift in days and the first slot after it, and which Reel holds that slot (a seasonal Reel in the handover
    day's open slot, before the shifted queue, from 25 Dec);
  - the Reels to re-render, flagging any whose slot is less than 6 h after the check (ROUTINE handover step 2:
    re-render at least 6 h before its slot; the first slot's Reel is the costly case, DIAGNOSIS 14 and 15 Dec);
  - the seasonal Reels that go late (after their post_by) or retire (out of season, never posted).
It prints one line per stretch of checks that give the same answer (the same holder, re-renders, late and retired
Reels), with the shift's days and first slot at both ends of the stretch: they grow by a day at every 20:07 check
inside it, so the first check's alone misstated the rest (26 Dec: "39 days, first slot 27 Dec 20:00" for checks to
29 Dec 19:07 that shift 40 or 41 days). Then come the two days the daily review names:
the last check at which every seasonal Reel still posts by its post_by, and the last at which every one still
posts in its season. Once those have passed (both read "none" from 24 Dec 20:07), it also prints each seasonal
Reel's own last check before it retires, and the owner's deadline for it, 6 h earlier on the hour (ROUTINE: a
secret that reaches the session late can take three hourly runs), so the review always has a deadline to name
(24 Dec). Read-only: it never writes content and never calls the API.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHIFT = ROOT / "tools" / "shift_queue.py"
TIGHT = timedelta(hours=6)
MARGIN = timedelta(hours=6)     # the owner's deadline is the last check minus this, on the hour (ROUTINE, 17 Dec)

ROW = re.compile(r"^(\S+)\s+(\S+Z) -> (\S+Z)$")
SEASONAL = re.compile(r"^  seasonal: (\S+) (\S+Z) <-> (\S+) (\S+Z) \((.*)\)$")
OPEN = re.compile(r"^  seasonal: (\S+) (\S+Z) -> (\S+Z) \(")   # the handover day's open slot (25 Dec)
FIRST = re.compile(r"behind by (\d+) day\(s\); it moves to (\S+Z)")
LATE = re.compile(r"^  WARNING: (\S+) goes late")
RETIRED = re.compile(r"^  WARNING: (\S+) must post by .*(retired|its slot stays empty)")
OUT = re.compile(r"^(\S+)\s+out of season .*retired, never posts$")
RERENDER = re.compile(r"Would need re-renders: (.*)$")


def _iso(s):
    s = s if s.endswith(("Z", "+00:00")) else s + "Z"
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def _z(d):
    return d.strftime("%Y-%m-%dT%H:%MZ")


def project(check, shift=SHIFT):
    """What `shift_queue.py --auto --as-of check` would do, read from its output."""
    out = subprocess.run([sys.executable, str(shift), "--auto", "--as-of", _z(check)], capture_output=True,
                         text=True, check=True).stdout
    p = {"days": None, "first": None, "holder": None, "slots": {}, "late": [], "retired": [], "rerender": []}
    for line in out.splitlines():
        if m := FIRST.search(line):
            p["days"], p["first"] = int(m[1]), _iso(m[2])
        elif m := ROW.match(line):
            p["slots"][m[1]] = _iso(m[3])
        elif m := SEASONAL.match(line):
            p["slots"][m[1]], p["slots"][m[3]] = _iso(m[4]), _iso(m[2])   # the two rows trade slots
        elif m := OPEN.match(line):
            p["slots"][m[1]] = _iso(m[3])
        elif m := LATE.match(line):
            p["late"].append(m[1])
        elif (m := RETIRED.match(line)) or (m := OUT.match(line)):
            p["retired"].append(m[1])
        elif m := RERENDER.search(line):
            p["rerender"] = m[1].split()
    if p["first"]:
        p["first"] = min([p["first"], *p["slots"].values()])   # an open slot before the shifted queue posts first
        p["holder"] = next((e for e, t in p["slots"].items() if t == p["first"]), None)
    p["tight"] = [e for e in p["rerender"] if e in p["slots"] and p["slots"][e] - check < TIGHT]
    return p


def checks(start, end):
    t = start.replace(minute=7, second=0, microsecond=0)
    t += timedelta(hours=1) if t < start else timedelta(0)
    while t <= end:
        yield t
        t += timedelta(hours=1)


def sweep(start, end, shift=SHIFT):
    """Returns the stretches ([first check, last check, key, first check's projection, last check's]), the two
    all-Reel deadlines, and per seasonal Reel the last check before the first that retires it (None if even the
    first check retires it; Reels that never retire in the window are absent)."""
    rows, by_post_by, in_season = [], None, None
    ok_post_by = ok_season = True   # each deadline is the last check before the first one that misses it
    last_before_retired, prev = {}, None
    for t in checks(start, end):
        p = project(t, shift)
        if p["first"] is None:
            continue
        for e in p["retired"]:
            last_before_retired.setdefault(e, prev)
        prev = t
        key = (p["holder"], tuple(p["rerender"]), tuple(p["tight"]), tuple(sorted(p["late"])),
               tuple(sorted(p["retired"])))
        if rows and rows[-1][2] == key:
            rows[-1][1], rows[-1][4] = t, p
        else:
            rows.append([t, t, key, p, p])
        ok_post_by = ok_post_by and not p["late"] and not p["retired"]
        ok_season = ok_season and not p["retired"]
        by_post_by = t if ok_post_by else by_post_by
        in_season = t if ok_season else in_season
    return rows, by_post_by, in_season, last_before_retired


def stretch_line(row):
    """One stretch as the sweep prints it. Days and first slot are given at both ends when they differ."""
    first, last, (holder, rer, tight, late, retired), p, q = row
    span = _z(first) if first == last else f"{_z(first)} .. {_z(last)}"
    days = f"{p['days']}" if p["days"] == q["days"] else f"{p['days']}-{q['days']}"
    slot = _z(p["first"]) if p["first"] == q["first"] else f"{_z(p['first'])} .. {_z(q['first'])}"
    return (f"{span}: {days} days, first slot {slot} held by {holder}; re-render {' '.join(rer) or 'none'}"
            + (f" (under 6 h: {' '.join(tight)})" if tight else "")
            + (f"; late {' '.join(late)}" if late else "") + (f"; retired {' '.join(retired)}" if retired else ""))


def owner_deadline(last_check):
    """The time the owner's line and the push name: the last check minus the margin, on the hour."""
    return (last_check - MARGIN).replace(minute=0)


def names():
    """Entry id -> name, for the deadline lines only."""
    out = {}
    for f in ("launch.json", "halloween.json", "names.json", "sequels.json", "charted.json"):
        path = ROOT / "content" / f
        if path.exists():
            out.update({e["id"]: e.get("name", "") for e in json.loads(path.read_text()) if "id" in e})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", help="first check (default: now)")
    ap.add_argument("--to", dest="end", default="2027-01-07T00:00Z", help="last check (default 7 Jan, after "
                    "June's season ends on 6 Jan)")
    a = ap.parse_args()
    start = _iso(a.start) if a.start else datetime.now(timezone.utc)
    rows, by_post_by, in_season, last_before_retired = sweep(start, _iso(a.end))
    for row in rows:
        print(stretch_line(row))
    print(f"last check with every seasonal Reel by its post_by: {_z(by_post_by) if by_post_by else 'none'}")
    print(f"last check with every seasonal Reel still in season: {_z(in_season) if in_season else 'none'}")
    if last_before_retired:
        name = names()
        print(f"each seasonal Reel's last check before it retires (the owner's deadline is {MARGIN.seconds // 3600} h "
              "earlier, on the hour; name the earliest still ahead):")
        for e, last in sorted(last_before_retired.items(), key=lambda x: (x[1] is not None, x[1] or start)):
            label = f"{e} {name.get(e, '')}".strip()
            print(f"  {label}: " + (f"last check {_z(last)}, owner's deadline {_z(owner_deadline(last))}" if last
                                     else "already retired at the first check"))


if __name__ == "__main__":
    main()
