"""Project the outage at every hourly check, not just a few hand-picked times (DIAGNOSIS 17 Dec).

    python3 tools/outage_sweep.py                         # every :07 check from the next one until the last
                                                          # seasonal Reel's season ends
    python3 tools/outage_sweep.py --to 2026-12-25T00:00Z  # stop earlier

The handover happens at the first hourly check (minute 7) after the token comes back, so each check is one
possible return. For each, this runs `tools/shift_queue.py --auto --as-of <check>` (a dry run that never writes)
and reads what it prints:
  - the shift in days and the first slot after it, and which Reel holds that slot;
  - the Reels to re-render, flagging any whose slot is less than 6 h after the check (ROUTINE handover step 2:
    re-render at least 6 h before its slot; the first slot's Reel is the costly case, DIAGNOSIS 14 and 15 Dec);
  - the seasonal Reels that go late (after their post_by) or retire (out of season, never posted).
It prints one line per stretch of checks that give the same answer, then the two days the daily review names:
the last check at which every seasonal Reel still posts by its post_by, and the last at which every one still
posts in its season. Read-only: it never writes content and never calls the API.
"""
import argparse
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHIFT = ROOT / "tools" / "shift_queue.py"
TIGHT = timedelta(hours=6)

ROW = re.compile(r"^(\S+)\s+(\S+Z) -> (\S+Z)$")
SEASONAL = re.compile(r"^  seasonal: (\S+) (\S+Z) <-> (\S+) (\S+Z) \((.*)\)$")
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
        elif m := LATE.match(line):
            p["late"].append(m[1])
        elif (m := RETIRED.match(line)) or (m := OUT.match(line)):
            p["retired"].append(m[1])
        elif m := RERENDER.search(line):
            p["rerender"] = m[1].split()
    if p["first"]:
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
    rows, by_post_by, in_season = [], None, None
    ok_post_by = ok_season = True   # each deadline is the last check before the first one that misses it
    for t in checks(start, end):
        p = project(t, shift)
        if p["first"] is None:
            continue
        key = (p["holder"], tuple(p["rerender"]), tuple(p["tight"]), tuple(sorted(p["late"])),
               tuple(sorted(p["retired"])))
        if rows and rows[-1][2] == key:
            rows[-1][1] = t
        else:
            rows.append([t, t, key, p])
        ok_post_by = ok_post_by and not p["late"] and not p["retired"]
        ok_season = ok_season and not p["retired"]
        by_post_by = t if ok_post_by else by_post_by
        in_season = t if ok_season else in_season
    return rows, by_post_by, in_season


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", help="first check (default: now)")
    ap.add_argument("--to", dest="end", default="2027-01-07T00:00Z", help="last check (default 7 Jan, after "
                    "June's season ends on 6 Jan)")
    a = ap.parse_args()
    start = _iso(a.start) if a.start else datetime.now(timezone.utc)
    rows, by_post_by, in_season = sweep(start, _iso(a.end))
    for first, last, (holder, rer, tight, late, retired), p in rows:
        span = _z(first) if first == last else f"{_z(first)} .. {_z(last)}"
        print(f"{span}: {p['days']} days, first slot {_z(p['first'])} held by {holder}; re-render "
              f"{' '.join(rer) or 'none'}" + (f" (under 6 h: {' '.join(tight)})" if tight else "")
              + (f"; late {' '.join(late)}" if late else "") + (f"; retired {' '.join(retired)}" if retired else ""))
    print(f"last check with every seasonal Reel by its post_by: {_z(by_post_by) if by_post_by else 'none'}")
    print(f"last check with every seasonal Reel still in season: {_z(in_season) if in_season else 'none'}")


if __name__ == "__main__":
    main()
