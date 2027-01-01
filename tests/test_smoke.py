"""Smoke tests: any name must chart and render without errors.

Run: python -m pytest tests  (or python tests/test_smoke.py)
"""
import json
import random
import string
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from atlas import captions, text  # noqa: E402
from atlas.lore import chart  # noqa: E402
from atlas.render import Spec, build, frame, seed_from, to_image  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def _names(n, seed=7):
    rnd = random.Random(seed)
    fixed = ["Biscuit", "grandma rose", "Ω", "a", "José", "Mr. Whiskers III", "東京", "x" * 40, "  spaced   out  "]
    rand = ["".join(rnd.choice(string.ascii_letters + " '-") for _ in range(rnd.randint(1, 18))).strip() or "q"
            for _ in range(n)]
    return fixed + rand


def test_random_names_render(n=60):
    for name in _names(n):
        entry, spec, seed = chart(name)
        img = to_image(frame(build(spec, seed, 216, 270), grain_seed=1))
        assert img.size == (216, 270)
        assert captions.carousel(entry) and captions.reel(entry) and captions.alt_text(entry, spec)


def test_same_name_same_planet():
    assert chart("Biscuit")[0] == chart("  biscuit ")[0]
    assert seed_from("Biscuit") == seed_from("BISCUIT")


def test_launch_entries_valid():
    for f in ("launch.json", "halloween.json", "sequels.json", "names.json"):
        for e in json.loads((ROOT / "content" / f).read_text()):
            spec = Spec(**e["spec"])
            img = to_image(frame(build(spec, seed_from(e["name"]), 216, 270), grain_seed=1))
            text.cover(img.resize((1080, 1350)), e)
            assert len(e["tags"]) <= 5
            assert len(captions.carousel(e)) < 2200, "Instagram caption limit"


def test_voice_lint():
    """Guard against the generated-whimsy template: at most one stock phrase per story."""
    import re
    bad = re.compile(r"\b(nobody|no one|council|visitors?|locals?|children argue|for as long as anyone)\b", re.I)
    posted = {x["entry"] for x in json.loads((ROOT / "content" / "published.json").read_text())}
    for f in ("launch.json", "halloween.json", "sequels.json", "names.json"):
        for e in json.loads((ROOT / "content" / f).read_text()):
            if e["id"] in posted:      # a guard for new writing; a posted story can't change
                continue
            # distinct stock phrases: a word repeated for rhythm ("Nobody runs the hoover. Nobody drops anything.")
            # is a joke's shape, not the template
            hits = {h.lower() for h in bad.findall(e["story"])}
            assert len(hits) <= 1, (e["id"], hits)
            assert "\u2014" not in e["story"] + e["hook"], (e["id"], "em dash")


def test_request_names():
    from atlas.__main__ import request_name
    cases = {"Biscuit!": "Biscuit", "do my dog Pepper": "Pepper", "please chart Grandma Rose 🙏": "Grandma Rose",
             "my cat's name is Toast": "Toast", "can you do Lisbon?": "Lisbon", "@friend look at this": None,
             "This is so beautiful, I love the colors": None, "wow": None, "https://spam.example": None}
    for comment, want in cases.items():
        assert request_name(comment) == want, (comment, request_name(comment))


def test_pointer_comments_wait():
    """A 'Part two is up' comment must wait for its part two (`after`): if the part two misses its slot (a failed
    container, a block, an outage), the comment would otherwise tell part one's viewers about a Reel that isn't up."""
    comments = json.loads((ROOT / "content" / "comments.json").read_text())
    queued = {r["entry"] for r in json.loads((ROOT / "content" / "schedule.json").read_text())}
    for c in comments:
        if c.get("posted") or not c.get("text", "").startswith("Part two is up"):
            continue
        assert c.get("after") in queued, (c["on"], c.get("after"))


def test_christmas_reels_have_post_by():
    """A queued Reel whose hook is about Christmas must carry post_by, so an outage shift swaps it back before the
    day instead of posting it after (DIAGNOSIS 2 Dec: Lode, 'for people who go home for Christmas', had drifted to 28 Dec)."""
    import re
    entries = {}
    for f in ["launch.json", "names.json", "sequels.json", "charted.json"]:
        path = ROOT / "content" / f
        if path.exists():
            entries.update({e["id"]: e for e in json.loads(path.read_text())})
    posted = {(x["entry"], x["kind"]) for x in json.loads((ROOT / "content" / "published.json").read_text())}
    festive = re.compile(r"\b(Christmas|Xmas|Santa)\b", re.I)
    for r in json.loads((ROOT / "content" / "schedule.json").read_text()):
        e = entries.get(r["entry"])
        if r["kind"] != "reel" or (r["entry"], r["kind"]) in posted or not e:
            continue
        if festive.search(e.get("hook", "")):
            assert r.get("post_by"), (r["entry"], e["hook"])


def test_seasonal_swaps_one_a_day():
    """An outage shift that pushes seasonal Reels past post_by swaps them into the latest free days, one a day, in their
    old order, instead of crowding the last slots (DIAGNOSIS 4 Dec: four Christmas Reels had landed on 22-23 Dec)."""
    import contextlib
    import importlib.util
    import io
    import tempfile
    from datetime import date, timedelta
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    day = lambda n: (date.today() + timedelta(days=10 + n)).isoformat()    # always in season (a fixed date retires)
    slots = [f"{day(d)}T{h}:00:00Z" for d in range(5) for h in ("14", "20")]
    rows = [{"entry": f"o{i}", "kind": "reel", "not_before": s} for i, s in enumerate(slots)]
    rows += [{"entry": f"s{i}", "kind": "reel", "not_before": f"{day(5 + 2 * i)}T14:00:00Z", "post_by": day(4)}
             for i in range(3)]
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--days", "0", "--apply"]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r["not_before"] for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    assert [got[f"s{i}"] for i in range(3)] == [f"{day(2)}T20:00:00Z", f"{day(3)}T20:00:00Z", f"{day(4)}T20:00:00Z"], got
    assert sorted(got.values()) == sorted(slots + [f"{day(5 + 2 * i)}T14:00:00Z" for i in range(3)])


def test_seasonal_shortfall_sends_the_longest_season_late():
    """With too few slots by post_by, the Reels whose season runs longest (their `expires`) go late, into the earliest
    slot still in season, and the time-bound ones keep the slots by post_by (DIAGNOSIS 14 Dec: the old order retired
    Eve, 'not till tomorrow', and Noel, and kept June, whose joke works in January)."""
    import contextlib
    import importlib.util
    import io
    import tempfile
    from datetime import date, timedelta
    from atlas.season import expiry
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    day = lambda n: (date.today() + timedelta(days=10 + n)).isoformat()
    rows = [{"entry": f"o{d}", "kind": "reel", "not_before": f"{day(d)}T14:00:00Z"} for d in range(8)]
    seasonal = {"a": (10, day(1)), "b": (11, day(3)), "c": (12, day(6)), "d": (13, None)}   # d: the default day's grace
    rows += [{"entry": k, "kind": "reel", "not_before": f"{day(n)}T14:00:00Z", "post_by": day(1),
              **({"expires": x} if x else {})} for k, (n, x) in seasonal.items()]
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--days", "0", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    when = {k: got[k]["not_before"][:10] for k in seasonal}
    assert when == {"a": day(0), "d": day(1), "b": day(2), "c": day(3)}, (when, out.getvalue())
    assert not any(r.get("retired") for r in got.values()), out.getvalue()
    assert sorted(r["not_before"] for r in got.values()) == sorted(r["not_before"] for r in rows)   # every slot filled
    assert expiry({"post_by": "2026-12-23", "expires": "2026-12-20"}).isoformat() == "2026-12-23"   # never before post_by
    # mixed post_by dates (review, 14 Dec): a shortfall by one date never sends late a Reel with free slots by its own
    rows = [{"entry": f"o{d}", "kind": "reel", "not_before": f"{day(d)}T14:00:00Z"} for d in (0, 1, 3, 4, 5, 9)]
    mixed = {"a": (10, day(1), day(1)), "c": (11, day(1), None), "d": (12, day(1), day(4)), "b": (13, day(5), day(6))}
    rows += [{"entry": k, "kind": "reel", "not_before": f"{day(n)}T14:00:00Z", "post_by": pb, **({"expires": x} if x else {})}
             for k, (n, pb, x) in mixed.items()]
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--days", "0", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    when = {k: got[k]["not_before"][:10] for k in mixed}
    assert when == {"a": day(0), "c": day(1), "d": day(3), "b": day(5)}, (when, out.getvalue())
    assert not any(r.get("retired") for r in got.values()), out.getvalue()
    assert expiry({"post_by": "2026-12-23"}).isoformat() == "2026-12-24"


def test_seasonal_swaps_keep_next_stops():
    """A seasonal swap takes a partner outside every 'Next stop' chain, and an end card whose next stop no longer
    posts after it within a day drops it for its dedication and is re-rendered (DIAGNOSIS 9 Dec: the chain-blind swap
    left Elsewhere promising Eve, 'Christmas here is always tomorrow', on 4 Jan, after Eve had posted)."""
    import contextlib
    import importlib.util
    import io
    import tempfile
    from datetime import date, timedelta
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    day = lambda n: (date.today() + timedelta(days=10 + n)).isoformat()
    short = lambda nxt=None: {"beats": [], "end_kicker": "For someone.", **({"next": {"name": nxt, "line": "x"}} if nxt else {})}
    rows = [{"entry": f"f{d}", "kind": "reel", "not_before": f"{day(d)}T14:00:00Z"} for d in range(5)]   # free
    rows += [{"entry": f"c{d}", "kind": "reel", "not_before": f"{day(d)}T20:00:00Z"} for d in range(5)]  # a chain
    rows += [{"entry": "s", "kind": "reel", "not_before": f"{day(6)}T14:00:00Z", "post_by": day(4)},
             {"entry": "k", "kind": "reel", "not_before": f"{day(7)}T14:00:00Z"},          # Kess, whose next stop is Lode
             {"entry": "lode", "kind": "reel", "not_before": f"{day(7)}T20:00:00Z", "post_by": day(4)}]
    entries = [{"id": f"f{d}", "name": f"F{d}", "short": short()} for d in range(5)]
    entries += [{"id": f"c{d}", "name": f"C{d}", "short": short(f"C{d + 1}" if d < 4 else None)} for d in range(5)]
    entries += [{"id": "s", "name": "S", "short": short()}, {"id": "k", "name": "K", "short": short("Lode")},
                {"id": "lode", "name": "Lode", "short": short()}]
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        files = (("schedule.json", rows), ("published.json", []), ("comments.json", []), ("launch.json", entries[:9] + entries[10:]),
                 ("halloween.json", entries[9:10]))              # a planet in any content file counts (review, 9 Dec)
        for name, obj in files:
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--days", "0", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r["not_before"] for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
        shorts = {e["id"]: e["short"] for f in ("launch.json", "halloween.json") for e in json.loads((sq.CONTENT / f).read_text())}
    assert got["lode"] == f"{day(4)}T14:00:00Z" and got["s"] == f"{day(3)}T14:00:00Z", got   # free slots, not the chain
    assert all(got[f"c{d}"] == f"{day(d)}T20:00:00Z" for d in range(5)), got
    assert all(shorts[f"c{d}"]["next"]["name"] == f"C{d + 1}" for d in range(4)), shorts         # 24 h apart: kept
    assert "next" not in shorts["k"] and shorts["k"]["end_kicker"] == "For someone.", shorts["k"]   # Lode went early
    assert "next stop k K" in out.getvalue() and "Re-render and check: k" in out.getvalue(), out.getvalue()


def test_out_of_season_reels_never_post():
    """A seasonal Reel past its post_by date plus a day's grace never posts: `next` skips it, retires it (held, so it
    says so once), and the ordinary Reel behind it posts instead (DIAGNOSIS 8 Dec: if the token comes back after
    Christmas, the Christmas Reels must not go up in January)."""
    import contextlib
    import io
    import tempfile
    import types
    from datetime import datetime, timezone
    import atlas.__main__ as m
    from atlas.season import out_of_season
    row = {"entry": "x", "post_by": "2026-12-23"}
    assert not out_of_season(row, datetime(2026, 12, 24, 23, 59, tzinfo=timezone.utc))   # a slip past midnight still posts
    assert out_of_season(row, datetime(2026, 12, 25, 0, 1, tzinfo=timezone.utc))
    assert not out_of_season({"entry": "y"}, datetime(2030, 1, 1, tzinfo=timezone.utc))
    rows = [{"day": 1, "entry": "xmas", "kind": "reel", "not_before": "2000-12-20T20:00:00Z", "post_by": "2000-12-23"},
            {"day": 1, "entry": "plain", "kind": "reel", "not_before": "2000-12-21T14:00:00Z"}]
    names = ("SCHEDULE", "LOG", "_publish", "check_item", "_find", "content_entries", "post_due_comments")
    saved = {n: getattr(m, n) for n in names}

    def run(tmp, dry_run):
        posted, out = [], io.StringIO()
        m._publish = lambda folder, kind, base_url, dry_run: posted.append(folder.name) or ("media", "")
        with contextlib.redirect_stdout(out):
            m.cmd_next(types.SimpleNamespace(asap=True, gap_hours=5, max=1, dry_run=dry_run, base_url="x"))
        return posted, out.getvalue()

    try:
        with tempfile.TemporaryDirectory() as tmp:
            m.SCHEDULE, m.LOG = Path(tmp) / "schedule.json", Path(tmp) / "published.json"
            m._find = lambda item: Path(tmp) / item["entry"]
            m.check_item = lambda item, folder, entries: None
            m.content_entries = lambda: {}
            m.post_due_comments = lambda now, dry_run=False: None
            m.SCHEDULE.write_text(json.dumps(rows))
            m.LOG.write_text("[]")
            posted, out = run(tmp, dry_run=True)
            assert posted == ["plain"] and "SKIP xmas reel: out of season" in out, (posted, out)
            assert "hold" not in json.loads(m.SCHEDULE.read_text())[0]              # a dry run writes nothing
            m.SCHEDULE.write_text(json.dumps(rows[:1]))                             # a real run retires it, once
            posted, out = run(tmp, dry_run=False)
            assert not posted and "SKIP xmas" in out and json.loads(m.SCHEDULE.read_text())[0]["hold"] is True
            posted, out = run(tmp, dry_run=False)
            assert not posted and "xmas" not in out, out
    finally:
        for n, v in saved.items():
            setattr(m, n, v)


def test_next_refuses_a_catch_up():
    """With ready Reels from two or more missed slots, `next` posts nothing and points at the shift (the outage
    rule: never catch up; DIAGNOSIS 16 Dec). A slot is missed once a later slot has begun. One missed slot is an
    ordinary late run (a missed check, two API holds) and still posts. Held, stale, out-of-season, waiting and
    posted rows don't count, and nor do rows the shift can't move (not a Reel, fixed_date, no not_before)."""
    import contextlib
    import io
    import tempfile
    import types
    import atlas.__main__ as m
    names = ("SCHEDULE", "LOG", "_publish", "check_item", "_find", "content_entries", "post_due_comments")
    saved = {n: getattr(m, n) for n in names}
    row = lambda e, t, **kw: {"day": 1, "entry": e, "kind": "reel", "not_before": t, **kw}
    a, b = row("a", "2000-01-01T14:00:00Z"), row("b", "2000-01-01T20:00:00Z")      # two missed slots
    c, future = row("c", "2000-01-02T14:00:00Z"), row("f", "2999-01-01T14:00:00Z")  # the current slot; to come

    def check(item, folder, entries):
        if item["entry"] == "x":
            raise ValueError("corrupt reel-entry.json")
        return "stale: content changed" if item["entry"] in check.stale else None

    def run(rows, dry_run=True, stale=(), log="[]", asap=True):
        m.SCHEDULE.write_text(json.dumps(rows))
        m.LOG.write_text(log)
        check.stale = stale
        posted, out = [], io.StringIO()
        m._publish = lambda folder, kind, base_url, dry_run: posted.append(folder.name) or ("media", "")
        with contextlib.redirect_stdout(out):
            m.cmd_next(types.SimpleNamespace(asap=asap, gap_hours=5, max=1, dry_run=dry_run, base_url="x"))
        return posted, out.getvalue()

    try:
        with tempfile.TemporaryDirectory() as tmp:
            m.SCHEDULE, m.LOG = Path(tmp) / "schedule.json", Path(tmp) / "published.json"
            m._find = lambda item: Path(tmp) / item["entry"]
            m.check_item = check
            m.content_entries = lambda: {}
            m.post_due_comments = lambda now, dry_run=False: None
            for dry_run, asap in ((True, True), (False, True), (True, False)):   # two missed slots: refused
                posted, out = run([c, b, a, future], dry_run=dry_run, asap=asap)
                assert not posted and "CATCH-UP REFUSED" in out and "shift_queue.py --auto" in out, (posted, out)
                assert "b 2000-01-01T20:00:00Z" in out and "a 2000-01-01T14:00:00Z" in out, out
                assert "oldest unposted slot is 2000-01-01T14:00:00Z" in out, out
                assert m.LOG.read_text() == "[]", "a refusal posts nothing"
                assert json.loads(m.SCHEDULE.read_text()) == [c, b, a, future], "and writes nothing"
            posted, out = run([a, b, future])                    # one missed slot (a) and the current one (b)
            assert posted == ["a"] and "REFUSED" not in out, (posted, out)
            posted, out = run([a, future])                       # one late Reel
            assert posted == ["a"] and "REFUSED" not in out, (posted, out)
            posted, out = run([a, b, c], stale={"a"})            # a stale row wouldn't post anyway
            assert posted == ["b"] and "SKIP a reel" in out and "REFUSED" not in out, (posted, out)
            for other in ({**a, "hold": True}, {**a, "post_by": "2000-01-01"}, {**a, "after": ["z", "reel"]},
                          {**a, "kind": "process"}, {**a, "fixed_date": True}):   # held, out of season, waiting,
                posted, out = run([other, b, c])                                  # and two the shift can't move
                assert posted == ["a" if other.get("kind") == "process" or other.get("fixed_date") else "b"], \
                    (other, posted, out)
                assert "REFUSED" not in out, (other, out)
            loose = {"day": 1, "entry": "n", "kind": "reel"}                        # no not_before: no slot
            posted, out = run([loose, a, c])
            assert posted == ["n"] and "REFUSED" not in out, (posted, out)
            posted, out = run([a, b, c], log='[{"entry": "a", "kind": "reel", "at": "2000-01-01T15:00:00+00:00"}]')
            assert posted == ["b"] and "REFUSED" not in out, (posted, out)   # a posted row is not late
            posted, out = run([c, row("x", "2000-01-01T14:00:00Z")])             # a broken render elsewhere
            assert posted == ["c"] and "SKIP x reel (day 1): check failed: corrupt" in out, (posted, out)
    finally:
        for n, v in saved.items():
            setattr(m, n, v)


def _shift_queue(pinned=None):
    """tools/shift_queue.py as a fresh module; with `pinned` (an aware UTC datetime) its clock reads that time, so a
    test built around "now" reads the same at every hour (DIAGNOSIS 15 Dec: one failed only at the 00:07 check)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    if pinned is not None:
        class Pinned(sq.datetime):
            @classmethod
            def now(cls, tz=None):
                return pinned.astimezone(tz) if tz else pinned.replace(tzinfo=None)
        sq.datetime = Pinned
    return sq


def test_shift_ignores_and_retires_out_of_season_reels():
    """An out-of-season row neither sets the outage shift nor moves with it; a seasonal row the shift can't land in
    season is retired (held) at once (DIAGNOSIS 8 Dec: a dead Christmas row at the head of the queue made --auto shift
    the whole queue by 9+ days at the next outage). Run at a pinned 00:07, 12:07 and 21:07: at 00:07 'live' shifts onto
    23:00 today, still inside 'late''s season, so 'late' takes that slot instead of retiring (DIAGNOSIS 14 and 15 Dec);
    at 12:07 today's 14:00 slot is open before the shifted queue, so 'late' takes it (25 Dec); at 21:07 it retires."""
    import contextlib
    import io
    import tempfile
    from datetime import datetime, timedelta, timezone
    for hour in (0, 12, 21):
        now = datetime.now(timezone.utc).replace(hour=hour, minute=0, second=0, microsecond=0)
        got = _shift_ignores_and_retires_at(now)
    with tempfile.TemporaryDirectory() as tmp:                             # a later shift leaves a retired row alone
        sq = _shift_queue(now + timedelta(minutes=7))
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", list(got.values())), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--days", "1", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        again = {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    assert again["late"]["not_before"] == got["late"]["not_before"] and "late" not in out.getvalue(), out.getvalue()


def _shift_ignores_and_retires_at(now):
    """One run of the test above with the clock at `now` + 7 min (the hourly check runs at :07)."""
    import contextlib
    import io
    import tempfile
    from datetime import timedelta
    z = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
    sq = _shift_queue(now + timedelta(minutes=7))
    rows = [{"entry": "dead", "kind": "reel", "not_before": "2000-01-05T20:00:00Z", "post_by": "1999-12-23"},
            {"entry": "live", "kind": "reel", "not_before": z(now - timedelta(hours=1))},
            {"entry": "late", "kind": "reel", "not_before": z(now + timedelta(days=3)),
             "post_by": (now - timedelta(days=1)).date().isoformat()}]   # in season today (grace), no slot by post_by
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--auto", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    log = out.getvalue()
    assert "behind by 1 day(s)" in log, log                                # measured from 'live', not from 'dead'
    assert "dead  out of season (post by 1999-12-23, season over 1999-12-24): retired" in log, log
    assert got["dead"]["not_before"] == "2000-01-05T20:00:00Z" and got["dead"]["retired"] is True
    live_slot, late_slot = z(now - timedelta(hours=1) + timedelta(days=1)), z(now + timedelta(days=4))
    if now.hour == 0:                       # live's new slot (23:00 today) is the last day of late's season: they swap
        assert got["late"]["not_before"] == live_slot and not got["late"].get("retired"), (got["late"], log)
        assert got["live"]["not_before"] == late_slot and "late, in season until" in log, (got["live"], log)
    elif now.hour == 12:                    # live's new slot is tomorrow, but today's 14:00 is open: late takes it
        assert got["live"]["not_before"] == live_slot, (got["live"], log)
        assert got["late"]["not_before"] == z(now.replace(hour=14)) and not got["late"].get("retired"), (got["late"], log)
    else:                                   # live's new slot is tomorrow, past late's season, nothing open: late retires
        assert got["live"]["not_before"] == live_slot, (got["live"], log)
        assert got["late"].get("retired") is True and "out of season" in got["late"]["note"], got["late"]
    return got


def _open_slot_run(now, extra=()):
    """shift_queue --auto --apply at a pinned `now` on a Boxing Day queue: o1 missed 25 Dec 20:00, so the queue
    restarts 26 Dec 20:00; three Christmas Reels missed post_by 23 Dec, in season until 25 Dec (eve) or 26 Dec."""
    import contextlib
    import io
    import tempfile
    sq = _shift_queue(now)
    rows = [{"entry": "o1", "kind": "reel", "not_before": "2026-12-25T20:00:00Z"},
            {"entry": "o2", "kind": "reel", "not_before": "2026-12-26T14:00:00Z"},
            {"entry": "o3", "kind": "reel", "not_before": "2026-12-26T20:00:00Z"}]
    rows += [{"entry": k, "kind": "reel", "not_before": nb, "post_by": "2026-12-23", "expires": x}
             for k, nb, x in (("eve", "2026-12-29T14:00:00Z", "2026-12-25"), ("lode", "2026-12-30T20:00:00Z", "2026-12-26"),
                              ("crumb", "2026-12-31T14:00:00Z", "2026-12-26"))]
    rows += list(extra)
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--auto", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        return {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}, out.getvalue()


def test_shift_fills_the_open_slot_before_the_queue():
    """The whole-day shift restarts the queue at its oldest row's hour (20:00), so a handover before 13:30 leaves that
    day's 14:00 slot empty. A late seasonal Reel that would retire takes it if the slot is in its season and at least
    the posting gap from every queued row (DIAGNOSIS 25 Dec: Crumb, in season on Boxing Day, retired with 26 Dec 14:00
    unused). Never a slot in the past or under 30 minutes away, never one past the Reel's season."""
    from datetime import datetime, timezone
    at = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    got, log = _open_slot_run(at("2026-12-25T21:07Z"))        # tonight's check: o1's 20:00 has just gone
    assert "behind by 1 day(s)" in log, log
    assert got["eve"].get("retired") is True, (got["eve"], log)   # 26 Dec 14:00 is past her season (25 Dec)
    christmas = {got[k]["not_before"] for k in ("lode", "crumb")}
    assert christmas == {"2026-12-26T14:00:00Z", "2026-12-26T20:00:00Z"}, log   # both post on Boxing Day
    assert not got["lode"].get("retired") and not got["crumb"].get("retired"), log
    assert "the open 14:00 slot before the shifted queue" in log, log
    got, log = _open_slot_run(at("2026-12-26T13:07Z"))        # the last check before 14:00 still fills it
    assert {got[k]["not_before"] for k in ("lode", "crumb")} == christmas, log
    got, log = _open_slot_run(at("2026-12-26T13:40Z"))        # 20 minutes is too close (--auto's 30): no 14:00
    assert sorted(bool(got[k].get("retired")) for k in ("lode", "crumb")) == [False, True], log
    assert all(r["not_before"] != "2026-12-26T14:00:00Z" or r.get("retired") for r in got.values()), log
    old = {"entry": "p", "kind": "process", "not_before": "2026-12-24T17:00:00Z"}   # shifts into the past: not the head
    got, log = _open_slot_run(at("2026-12-25T21:07Z"), [old])
    assert {got[k]["not_before"] for k in ("lode", "crumb")} == christmas, log
    got, log = _open_slot_run(at("2026-12-26T14:07Z"))        # 14:00 has gone: one of the two retires
    assert sorted(bool(got[k].get("retired")) for k in ("lode", "crumb")) == [False, True], log
    assert all(r["not_before"] != "2026-12-26T14:00:00Z" or r.get("retired") for r in got.values()), log
    fixed = {"entry": "fx", "kind": "reel", "not_before": "2026-12-26T17:00:00Z", "fixed_date": True}
    got, log = _open_slot_run(at("2026-12-25T21:07Z"), [fixed])   # a row 3 h from 14:00: under the posting gap
    assert sorted(bool(got[k].get("retired")) for k in ("lode", "crumb")) == [False, True], log
    assert "open" not in log, log
    # the oldest row is seasonal and leaves for an open slot: its own slot is the next open one (review, 25 Dec)
    import contextlib
    import io
    import tempfile
    rows = [{"entry": "x", "kind": "reel", "not_before": "2026-12-20T14:00:00Z", "post_by": "2026-12-23",
             "expires": "2026-12-26"},
            {"entry": "p1", "kind": "reel", "not_before": "2026-12-20T20:00:00Z"},
            {"entry": "p1b", "kind": "reel", "not_before": "2026-12-21T14:00:00Z", "after": ["p1", "reel"]},
            {"entry": "o", "kind": "reel", "not_before": "2026-12-21T20:00:00Z"},
            {"entry": "y", "kind": "reel", "not_before": "2026-12-22T14:00:00Z", "post_by": "2026-12-23",
             "expires": "2026-12-27"}]
    sq = _shift_queue(at("2026-12-26T14:07Z"))
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        argv, sys.argv = sys.argv, ["shift_queue.py", "--auto", "--apply"]
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                sq.main()
        finally:
            sys.argv = argv
        got = {r["entry"]: r for r in json.loads((sq.CONTENT / "schedule.json").read_text())}
    when = {k: got[k]["not_before"] for k in ("x", "y", "p1")}
    assert when == {"x": "2026-12-26T20:00:00Z", "y": "2026-12-27T14:00:00Z", "p1": "2026-12-27T20:00:00Z"}, out.getvalue()
    assert not any(r.get("retired") for r in got.values()), out.getvalue()


def test_shift_as_of_projects_without_writing():
    """--as-of runs the outage shift as if the token came back later (DIAGNOSIS 10 Dec: from 21 Dec the Christmas Reels
    start to retire). It must use that time for the shift and the season, never write, and refuse --apply."""
    import contextlib
    import importlib.util
    import io
    import tempfile
    from datetime import datetime, timedelta, timezone
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    z = lambda d: d.strftime("%Y-%m-%dT%H:%M:%SZ")
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    rows = [{"entry": "live", "kind": "reel", "not_before": z(now + timedelta(hours=2))},
            {"entry": "xmas", "kind": "reel", "not_before": z(now + timedelta(days=1, hours=2)),
             "post_by": (now + timedelta(days=3)).date().isoformat()}]
    later = z(now + timedelta(days=10))
    with tempfile.TemporaryDirectory() as tmp:
        sq.CONTENT = Path(tmp)
        for name, obj in (("schedule.json", rows), ("published.json", []), ("comments.json", [])):
            (sq.CONTENT / name).write_text(json.dumps(obj))
        before = (sq.CONTENT / "schedule.json").read_text()
        argv, out = sys.argv, io.StringIO()
        try:
            sys.argv = ["shift_queue.py", "--auto", "--as-of", later]
            with contextlib.redirect_stdout(out):
                sq.main()
            sys.argv = ["shift_queue.py", "--auto", "--as-of", later, "--apply"]
            with contextlib.redirect_stderr(io.StringIO()):
                try:
                    sq.main()
                    raise AssertionError("--as-of with --apply must be refused")
                except SystemExit:
                    pass
        finally:
            sys.argv = argv
        after = (sq.CONTENT / "schedule.json").read_text()
    assert "behind by 10 day(s)" in out.getvalue(), out.getvalue()          # the shift is measured from --as-of
    assert "xmas  out of season (post by" in out.getvalue(), out.getvalue()  # and so is the season
    assert after == before                                                 # a projection never writes


def test_proxy_auth_never_sends_a_token():
    """Proxy mode (the token is a network secret the session's proxy adds): requests carry the placeholder header and
    no access_token parameter, since a parameter would override the header. A token in the environment wins."""
    import io
    import os
    import tempfile
    import urllib.request
    from atlas import publish
    seen = []

    class Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def fake_urlopen(req, timeout=None):
        seen.append(req)
        body = b'{"access_token": "returned", "expires_in": 5184000}' if "refresh_access_token" in req.full_url \
            else b'{"id": "1", "username": "atlas.in.elsewhere"}'
        return Resp(body)

    saved = (publish.AUTH_MODE, publish.HOLD, urllib.request.urlopen, os.environ.pop("IG_ACCESS_TOKEN", None))
    with tempfile.TemporaryDirectory() as d:
        try:
            publish.AUTH_MODE, publish.HOLD = Path(d) / "auth_mode.json", Path(d) / "API_HOLD"
            urllib.request.urlopen = fake_urlopen
            try:
                publish.Publisher(user_id="1", host="graph.instagram.com")
                raise AssertionError("no token and no auth_mode.json must refuse")
            except publish.GraphError:
                pass
            publish.AUTH_MODE.write_text('{"mode": "proxy", "host": "graph.facebook.com"}')
            try:
                publish.Publisher(user_id="1", host="graph.instagram.com")
                raise AssertionError("a secret for another host must not count")
            except publish.GraphError:
                pass
            publish.AUTH_MODE.write_text('{"mode": "proxy", "host": "graph.instagram.com"}')
            p = publish.Publisher(user_id="1", host="graph.instagram.com")
            info = p.check_token()
            info.update(p.refresh_token())
            p.comment("123", "hello")
            assert info["same_token"] is None and info["days_left"] == 60, info
            for req in seen:
                body = (req.data or b"").decode()
                assert "access_token=" not in req.full_url + body, req.full_url
                assert req.get_header("Authorization") == publish.PROXY_AUTH, req.full_url
            seen.clear()
            publish.Publisher(user_id="1", host="graph.instagram.com", token="tok").comment("123", "hello")
            assert "access_token=tok" in seen[0].data.decode() and not seen[0].get_header("Authorization")
        finally:
            publish.AUTH_MODE, publish.HOLD, urllib.request.urlopen = saved[:3]
            if saved[3] is not None:
                os.environ["IG_ACCESS_TOKEN"] = saved[3]


def test_token_refresh_waits_a_day_and_never_hides_a_working_token():
    """Meta refreshes only tokens at least 24 h old, and the owner's token at the handover is new (DIAGNOSIS 22 Dec).
    The first `token --refresh` records the day the token first worked and makes no refresh call; a refresh Meta
    refuses (even with code 190) after /me passed still prints "token OK", sets no API_HOLD and keeps the dates;
    a refresh that works records the expiry it gives. No real request is made: urlopen is faked throughout."""
    import argparse
    import contextlib
    import io
    import json as _json
    import os
    import tempfile
    import urllib.error
    import urllib.request
    from datetime import datetime, timedelta, timezone
    import atlas.__main__ as m
    from atlas import publish
    calls, mode = [], {"me": "ok", "refresh": "ok"}

    class Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    dead = b'{"error": {"message": "Invalid OAuth access token.", "type": "OAuthException", "code": 190}}'

    def fake_urlopen(req, timeout=None):
        what = "refresh" if "refresh_access_token" in req.full_url else "me"
        calls.append(req.full_url.split("?")[0].rsplit("/", 1)[-1])
        if mode[what] == "refuse":
            raise urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, io.BytesIO(dead))
        if mode[what] == "error-200":
            return Resp(dead)
        if what == "refresh":
            return Resp(b'{"access_token": "tok", "expires_in": 5184000}')
        return Resp(b'{"id": "1", "username": "atlas.in.elsewhere"}')

    def run(refresh=True):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            m.cmd_token(argparse.Namespace(refresh=refresh))
        return out.getvalue()

    env = {k: os.environ.get(k) for k in ("IG_ACCESS_TOKEN", "IG_USER_ID", "IG_GRAPH_HOST")}
    saved = (m.TOKEN_STATUS, publish.AUTH_MODE, publish.HOLD, urllib.request.urlopen)
    with tempfile.TemporaryDirectory() as d:
        try:
            m.TOKEN_STATUS = Path(d) / "token_status.json"
            publish.AUTH_MODE, publish.HOLD = Path(d) / "auth_mode.json", Path(d) / "API_HOLD"
            urllib.request.urlopen = fake_urlopen
            os.environ.update({"IG_ACCESS_TOKEN": "tok", "IG_USER_ID": "1"})
            os.environ.pop("IG_GRAPH_HOST", None)
            # a dead token: /me answers 190, so no "token OK", the 3 h hold, and no dates recorded
            mode["me"] = "refuse"
            try:
                run(refresh=False)
                raise AssertionError("a dead token must not pass")
            except publish.GraphError:
                pass
            assert publish.HOLD.exists() and not m.TOKEN_STATUS.exists()
            publish.HOLD.unlink()
            mode["me"] = "ok"
            # the handover runs the plain check: the first day the token works is recorded
            calls.clear()
            out = run(refresh=False)
            st = _json.loads(m.TOKEN_STATUS.read_text())
            assert "token OK" in out and "first time this token works" in out, out
            assert calls == ["me"] and st["estimated"] and "checked_at" not in st, (calls, st)
            # a --refresh within 24 h of that makes no refresh call
            calls.clear()
            out = run()
            assert "token OK" in out and "refresh skipped" in out, out
            assert calls == ["me"] and _json.loads(m.TOKEN_STATUS.read_text()) == st, calls
            # so does a --refresh on a token never seen before
            m.TOKEN_STATUS.unlink()
            calls.clear()
            out = run()
            st = _json.loads(m.TOKEN_STATUS.read_text())
            assert "token OK" in out and "refresh skipped" in out, out
            assert calls == ["me"], calls
            # two days on, Meta refuses the refresh with a 190: the token still works, so no alarm and no hold
            st["first_ok_at"] = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat(timespec="seconds")
            m.TOKEN_STATUS.write_text(_json.dumps(st))
            calls.clear()
            mode["refresh"] = "refuse"
            out = run()
            assert calls == ["me", "refresh_access_token"], calls
            assert "token OK" in out and "refresh FAILED" in out and "not a dead token" in out, out
            assert not publish.HOLD.exists(), "a refused refresh must not stop posting"
            assert _json.loads(m.TOKEN_STATUS.read_text()) == st
            # an error body sent with a 200 is no refresh either: not "0 days left", not "a NEW token"
            mode["refresh"] = "error-200"
            out = run()
            assert "refresh FAILED" in out and "unexpected reply" in out and "NEW token" not in out, out
            assert _json.loads(m.TOKEN_STATUS.read_text()) == st
            # a refresh that works records the new expiry and keeps the first date
            mode["refresh"] = "ok"
            out = run()
            st2 = _json.loads(m.TOKEN_STATUS.read_text())
            assert "refreshed: valid about 60 more days" in out, out
            assert st2["first_ok_at"] == st["first_ok_at"] and st2["days_left"] == 60 and not st2["estimated"], st2
            assert "tok" not in m.TOKEN_STATUS.read_text().replace("token", ""), "the token is never stored"
        finally:
            m.TOKEN_STATUS, publish.AUTH_MODE, publish.HOLD, urllib.request.urlopen = saved
            for k, v in env.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v


def test_outage_sweep_reads_the_shift_output():
    """tools/outage_sweep.py reads shift_queue's dry run at every hourly check (DIAGNOSIS 17 Dec): who holds the
    first slot (a seasonal swap takes its partner's slot), re-renders due within 6 h of the check, late and
    retired seasonal Reels, and the two deadlines (the last check before the first that misses each)."""
    import subprocess
    import tempfile
    from datetime import datetime, timezone
    sys.path.insert(0, str(ROOT / "tools"))
    import outage_sweep
    fake = '''import sys
t = sys.argv[sys.argv.index("--as-of") + 1]
print("next unposted row: 2026-11-18T20:00:00Z; behind by 2 day(s); it moves to 2026-12-20T20:00:00Z")
print("a     2026-12-18T20:00:00Z -> 2026-12-20T20:00:00Z")
print("t     2026-12-18T22:00:00Z -> 2026-12-20T22:00:00Z")
if t < "2026-12-20T19:30Z":
    print("  seasonal: s 2026-12-23T20:00:00Z <-> a 2026-12-20T20:00:00Z (post by 2026-12-23)")
elif t < "2026-12-20T21:30Z":
    print("  WARNING: s goes late (0 slot(s) by post_by 2026-12-23 for 1 seasonal Reels); in season until 2026-12-24")
else:
    print("  WARNING: s must post by 2026-12-23 (in season until 2026-12-24) and no ordinary Reel is early enough "
          "to swap with; retired (held, out of season), its slot stays empty")
print("dry run (add --apply to write). Would need re-renders: t")
'''
    utc = timezone.utc
    with tempfile.TemporaryDirectory() as tmp:
        shift = Path(tmp) / "shift.py"
        shift.write_text(fake)
        rows, by_post_by, in_season, retires = outage_sweep.sweep(datetime(2026, 12, 20, 12, 0, tzinfo=utc),
                                                                  datetime(2026, 12, 20, 22, 30, tzinfo=utc), shift)
        # a sweep that starts after the all-Reel deadlines still names each Reel's own (24 Dec)
        late_rows, late_post_by, late_season, late_retires = outage_sweep.sweep(
            datetime(2026, 12, 20, 22, 0, tzinfo=utc), datetime(2026, 12, 20, 23, 30, tzinfo=utc), shift)
    spans = [(f"{a:%H:%M}", f"{b:%H:%M}", key) for a, b, key, _, _ in rows]
    assert spans == [("12:07", "15:07", ("s", ("t",), (), (), ())),       # t's slot (22:00) is over 6 h away
                     ("16:07", "19:07", ("s", ("t",), ("t",), (), ())),   # now under 6 h
                     ("20:07", "21:07", ("a", ("t",), ("t",), ("s",), ())),
                     ("22:07", "22:07", ("a", ("t",), ("t",), (), ("s",)))], spans
    assert (f"{by_post_by:%H:%M}", f"{in_season:%H:%M}") == ("19:07", "21:07")
    assert {e: f"{t:%H:%M}" for e, t in retires.items()} == {"s": "21:07"}, retires   # last check before it retires
    assert (late_post_by, late_season, late_retires) == (None, None, {"s": None}), (late_post_by, late_season,
                                                                                    late_retires)
    # the owner's deadline: the last check minus 6 h, on the hour (24 Dec 19:07 gave the owner's 13:00)
    assert outage_sweep.owner_deadline(datetime(2026, 12, 24, 19, 7, tzinfo=utc)) == datetime(2026, 12, 24, 13, 0,
                                                                                              tzinfo=utc)
    # a stretch keeps its first and last check's projections, and its line gives the days and first slot at both
    # ends: they grow at the 20:07 check inside the stretch (26 Dec: the first check's alone misstated the rest)
    fake_days = """import sys
t = sys.argv[sys.argv.index("--as-of") + 1]
d, slot = (2, "2026-12-20T20:00:00Z") if t < "2026-12-20T20:07Z" else (3, "2026-12-21T20:00:00Z")
print(f"next unposted row: 2026-11-18T20:00:00Z; behind by {d} day(s); it moves to {slot}")
print(f"a     2026-11-18T20:00:00Z -> {slot}")
print("dry run (add --apply to write). Would need re-renders: t")
"""
    with tempfile.TemporaryDirectory() as tmp:
        shift = Path(tmp) / "shift.py"
        shift.write_text(fake_days)
        grow, _, _, _ = outage_sweep.sweep(datetime(2026, 12, 20, 18, 0, tzinfo=utc),
                                           datetime(2026, 12, 20, 21, 30, tzinfo=utc), shift)
    assert len(grow) == 1 and [r["days"] for r in grow[0][3:]] == [2, 3], grow
    assert outage_sweep.stretch_line(grow[0]) == ("2026-12-20T18:07Z .. 2026-12-20T21:07Z: 2-3 days, first slot "
                                                  "2026-12-20T20:00Z .. 2026-12-21T20:00Z held by a; re-render t"), \
        outage_sweep.stretch_line(grow[0])
    one = [grow[0][0], grow[0][0], grow[0][2], grow[0][3], grow[0][3]]
    assert outage_sweep.stretch_line(one) == ("2026-12-20T18:07Z: 2 days, first slot 2026-12-20T20:00Z held by a; "
                                              "re-render t"), outage_sweep.stretch_line(one)
    # a seasonal Reel in the handover day's open slot posts before the shifted queue: it is the first slot (25 Dec)
    fake_open = '''print("next unposted row: 2026-11-18T20:00:00Z; behind by 2 day(s); it moves to 2026-12-20T20:00:00Z")
print("a     2026-12-18T20:00:00Z -> 2026-12-20T20:00:00Z")
print("s     2026-12-22T14:00:00Z -> 2026-12-24T14:00:00Z")
print("  seasonal: s 2026-12-24T14:00:00Z -> 2026-12-20T14:00:00Z (the open 14:00 slot before the shifted queue, in "
      "season until 2026-12-20)")
'''
    with tempfile.TemporaryDirectory() as tmp:
        shift = Path(tmp) / "shift.py"
        shift.write_text(fake_open)
        p = outage_sweep.project(datetime(2026, 12, 20, 9, 7, tzinfo=utc), shift)
    assert (p["first"], p["holder"]) == (datetime(2026, 12, 20, 14, 0, tzinfo=utc), "s"), p
    # nothing to shift (the queue is current, as after the handover): no holder, and no crash (review, 25 Dec)
    with tempfile.TemporaryDirectory() as tmp:
        shift = Path(tmp) / "shift.py"
        shift.write_text('print("next unposted row: 2026-12-27T14:00:00Z; behind by 0 day(s); it moves to '
                         '2026-12-27T14:00:00Z")\nprint("nothing to shift")\n')
        p = outage_sweep.project(datetime(2026, 12, 27, 9, 7, tzinfo=utc), shift)
    assert (p["days"], p["holder"], p["slots"]) == (0, None, {}), p
    # the real tool's output still parses: whenever it shifts, the sweep finds the first slot's holder
    now = datetime.now(utc)
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "shift_queue.py"), "--auto", "--as-of",
                          f"{now:%Y-%m-%dT%H:%MZ}"], capture_output=True, text=True, check=True).stdout
    p = outage_sweep.project(now)
    if "it moves to" in out and "nothing to shift" not in out:
        assert p["days"] and p["first"] and p["holder"], out
    if "Would need re-renders:" in out:
        assert p["rerender"], out


def test_token_asks_survive_a_lost_transcript():
    """tools/token_asks.py keeps asks in a committed ledger, so a container replacement that drops the transcript
    can't make 29 real asks read as none (DIAGNOSIS 18 Dec). Asks before the baseline aren't counted twice, a
    recorded open ask takes its outcome later, and a lost transcript doesn't undo a recorded outcome."""
    import subprocess
    import tempfile

    def use(i, t):
        return {"timestamp": t, "message": {"content": [{"type": "tool_use", "id": f"c{i}",
                "name": "mcp__claude-code-remote__request_credential", "input": {"host": "graph.instagram.com"}}]}}

    def res(i, text):
        return {"message": {"content": [{"type": "tool_result", "tool_use_id": f"c{i}", "content": text}]}}

    closed = "Tool call not completed: the approval request was still unanswered"
    with tempfile.TemporaryDirectory() as tmp:
        tx, ledger = Path(tmp) / "t.jsonl", Path(tmp) / "ledger.json"
        ledger.write_text(json.dumps({"baseline": {"count": 29, "through": "2026-12-17T12:16:00Z",
                                                   "source": "DIAGNOSIS 17 Dec"}, "asks": []}))

        def run(*extra):
            return subprocess.run([sys.executable, str(ROOT / "tools" / "token_asks.py"), "--glob", str(tx),
                                   "--ledger", str(ledger), *extra], capture_output=True, text=True, check=True).stdout

        # an ask already in the baseline (17 Dec 12:15) and today's, still open
        tx.write_text("\n".join(json.dumps(e) for e in [use(1, "2026-12-17T12:15:30Z"), res(1, closed),
                                                         use(2, "2026-12-18T12:20:00Z")]))
        out = run("--record")
        assert "total: 30 forms" in out, out
        assert [a["id"] for a in json.loads(ledger.read_text())["asks"]] == ["c2"]
        # next hour: the form closed unanswered; recording updates it
        tx.write_text(tx.read_text() + "\n" + json.dumps(res(2, closed)))
        run("--record")
        assert json.loads(ledger.read_text())["asks"][0]["outcome"].startswith("closed unanswered")
        # the container is replaced: the transcript is gone, the ledger still has the ask and its outcome
        tx.write_text("")
        out = run("--since", "2026-12-18")
        assert "2026-12-18 12:20 UTC  graph.instagram.com  closed unanswered" in out, out
        assert "total: 30 forms" in out and "declined since then: 0" in out, out
        run("--record")
        assert json.loads(ledger.read_text())["asks"][0]["outcome"].startswith("closed unanswered")


def test_narrated_reel_refuses_without_voice():
    """A narrated Reel (short version B, C or E, or an episode with voice) must not render or pass QA without
    kokoro-onnx: it would fall back to the ambient bed, which passes preflight, and QA would skip the transcript
    (DIAGNOSIS 19 Dec: all 59 queued Reels are narrated; a fresh container has no voice packages)."""
    from atlas import voice
    from atlas.reel import voiced
    real = voice.available
    try:
        voice.available = lambda: False
        assert voiced({"id": "t", "name": "T", "short": {"version": "A"}}) is False
        assert voiced({"id": "t", "name": "T"}) is False
        assert voiced({"id": "t", "name": "T", "episode": {"voice": False}}) is False
        for e in ({"short": {"version": "B"}}, {"short": {"version": "C"}}, {"short": {"version": "E"}},
                  {"episode": {"voice": True}}):
            try:
                voiced({"id": "t", "name": "T", **e})
            except RuntimeError as err:
                assert "pip install kokoro-onnx" in str(err), err
            else:
                raise AssertionError(f"{e} rendered without its narrator")
        voice.available = lambda: True
        assert voiced({"id": "t", "name": "T", "short": {"version": "E"}}) is True
        assert voiced({"id": "t", "name": "T", "short": {"version": "A"}}) is False
    finally:
        voice.available = real


def test_planet_rerender_keeps_the_request():
    """`atlas planet NAME --number ID` on a charted request must not swap a hand-written (voiced E) entry for the
    silent template, nor a different name, and a template re-render keeps its requester (DIAGNOSIS 20 Dec)."""
    import argparse
    import contextlib
    import io
    import tempfile
    import atlas.__main__ as m
    template = chart("Biscuit", "101", by="@asker")[0]
    template["discovered_by"] = "@asker"
    written = json.loads(json.dumps(template))
    written["short"] = {"version": "E", "title": "Biscuit", "beats": [{"text": "A hand-written line."}]}
    calls = []
    real_charted, real_make = m.CHARTED, m.make
    try:
        with tempfile.TemporaryDirectory() as tmp:
            m.CHARTED = Path(tmp) / "charted.json"
            m.make = lambda entry, spec, seed, folder, **kw: calls.append((entry, kw)) or folder
            for stored, name in ((written, "Biscuit"), (template, "Crumpet")):
                m.CHARTED.write_text(json.dumps([stored]))
                before = m.CHARTED.read_text()
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        m.cmd_planet(argparse.Namespace(name=name, by=None, number="101", no_reel=True))
                except SystemExit as err:
                    assert "render_ids.py --force 101" in str(err), err
                else:
                    raise AssertionError(f"re-charting {name} replaced {stored['short']['version']} Biscuit")
                assert not calls and m.CHARTED.read_text() == before
            m.CHARTED.write_text(json.dumps([template]))
            with contextlib.redirect_stdout(io.StringIO()):
                m.cmd_planet(argparse.Namespace(name="Biscuit", by=None, number="101", no_reel=True))
            (entry, kw), = calls
            assert kw["requested_by"] == "@asker" and entry["discovered_by"] == "@asker", kw
            assert json.loads(m.CHARTED.read_text())[0]["discovered_by"] == "@asker"
            assert "@asker asked for this one." == entry["short"]["sub"]
    finally:
        m.CHARTED, m.make = real_charted, real_make


def test_request_numbers_skip_taken_ids():
    """A request's number must never be one a content file, the schedule or the log already uses: batches took 101
    (Vera) and 102 (Crumb) while content/numbers.json didn't exist (DIAGNOSIS 20 Dec)."""
    import tempfile
    import atlas.__main__ as m
    taken = set(m.content_entries()) | {r["entry"] for r in json.loads(m.SCHEDULE.read_text())} \
        | {r["entry"] for r in json.loads(m.LOG.read_text())}
    real = m.NUMBERS
    try:
        with tempfile.TemporaryDirectory() as tmp:
            m.NUMBERS = Path(tmp) / "numbers.json"
            first, second = m.next_number(), m.next_number()
            assert first not in taken and second not in taken and int(first) >= 101 and int(second) > int(first), (first, second)
            assert json.loads(m.NUMBERS.read_text())["next"] == int(second) + 1
    finally:
        m.NUMBERS = real


def test_rerendered_request_keeps_its_credit():
    """A charted request rendered from its entry (tools/render_ids.py, as ROUTINE step 5 does) keeps "Found for
    @handle" in the captions that get posted (DIAGNOSIS 20 Dec)."""
    import tempfile
    import atlas.__main__ as m
    entry, spec, seed = chart("Biscuit", "901", by="@asker")
    entry["discovered_by"] = "@asker"
    with tempfile.TemporaryDirectory() as tmp:
        folder = m.make(entry, spec, seed, Path(tmp) / "901-biscuit", reel=False)
        for f in ("caption-reel.txt", "caption-carousel.txt"):
            assert "Found for @asker." in (folder / f).read_text(), f


def test_follows_across_a_gap_need_a_full_pull():
    """The follower rise across the token outage isn't credited to the first Reel after the handover just because an
    hourly `stats --recent 50` pull measured only that Reel; a full pull still shares a gap's rise by reach gained
    across it, as on 4 Nov (DIAGNOSIS 21 Dec)."""
    import atlas.__main__ as m
    before = [{"t": "2026-11-16T16:10:42+00:00", "entry": "072", "kind": "reel", "reach": 148},
              {"t": "2026-11-17T16:10:42+00:00", "entry": "072", "kind": "reel", "reach": 148},
              {"t": "2026-11-17T16:10:42+00:00", "followers": 22}]
    late = "2026-12-21T20:08:00+00:00"
    recent = before + [{"t": late, "entry": "045", "kind": "reel", "reach": 5}, {"t": late, "followers": 25}]
    r = m.follow_credit(recent)
    assert r["credit"] == {} and r["gaps"] == 3 and r["gained"] == 3, r
    full = before + [{"t": late, "entry": "072", "kind": "reel", "reach": 300}] + recent[len(before):]
    r = m.follow_credit(full)
    assert r["gaps"] == 0 and abs(r["credit"]["072"] - 3 * 152 / 157) < 1e-9 and abs(r["credit"]["045"] - 3 * 5 / 157) < 1e-9, r
    hourly = before + [{"t": "2026-11-17T17:10:00+00:00", "entry": "073", "kind": "reel", "reach": 20},
                       {"t": "2026-11-17T17:10:00+00:00", "followers": 23}]
    assert m.follow_credit(hourly)["credit"] == {"073": 1}                       # an ordinary hourly rise, as before
    real = m.follow_credit([json.loads(x) for x in m.HISTORY.read_text().splitlines() if x.strip()])
    assert real["gaps"] == 0 and real["gained"] == 22 and round(real["credit"]["003"], 2) == 6.27, real["credit"].get("003")


def test_owner_scan_never_hides_an_owner_message():
    """tools/owner_scan.py cuts known harness text out of each block and reports what's left, so an owner message
    that shares a block with a notice, a task notification or a system reminder is still a candidate (the scratchpad
    scan skipped all three shapes, DIAGNOSIS 23 Dec). An interrupt marker written just before a trigger's
    notification is the trigger closing a form; one with no trigger behind it is flagged for reading."""
    import subprocess
    import tempfile

    notice = ("The built-in GitHub MCP server has been retired. `gh api` works in this session ... Code search reads "
              "each repository's default branch only, and GitHub allows only a few searches a minute, so write "
              "precise queries.")
    note = "<task-notification>\n<task-type>queued-remote-notifications</task-type>\n</task-notification>"
    reminder = "<system-reminder>\n[SYSTEM NOTIFICATION - NOT USER INPUT]\n" + note + "\n</system-reminder>"
    marker = "[Request interrupted by user for tool use]"

    def user(t, text, **kw):
        return {"type": "user", "timestamp": t, "message": {"content": [{"type": "text", "text": text}]}, **kw}

    lines = [
        {"type": "user", "timestamp": "2026-12-22T11:00:00.000Z", "message": {"content": "old owner words"}},
        user("2026-12-22T13:07:30.000Z", notice, isMeta=True),
        user("2026-12-22T13:07:31.000Z", "This session's worker process was restarted. If ...", isMeta=True),
        user("2026-12-22T13:07:38.770Z", marker),
        user("2026-12-22T13:07:38.779Z", note, origin={"kind": "task-notification"}),
        user("2026-12-22T14:00:00.000Z", "This session is being continued from a previous conversation that ran out "
             "of context. The summary below ... " + notice),
        user("2026-12-22T15:00:00.000Z", "I saved the token\n\n" + reminder),
        user("2026-12-22T15:01:00.000Z", notice + "\n\nstop posting for now"),
        user("2026-12-22T15:02:00.000Z", reminder + "\nit's in Network secrets"),
        user("2026-12-22T15:03:00.000Z", "are you there?\n" + note),
        user("2026-12-22T16:00:00.000Z", marker),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        tx = Path(tmp) / "t.jsonl"
        tx.write_text("\n".join(json.dumps(e) for e in lines) + "\n")
        out = subprocess.run([sys.executable, str(ROOT / "tools" / "owner_scan.py"), "2026-12-22T12:00",
                              "--transcript", str(tx)], capture_output=True, text=True, check=True).stdout
    for words in ("I saved the token", "stop posting for now", "it's in Network secrets", "are you there?"):
        assert any(line.startswith("CANDIDATE") and words in line for line in out.splitlines()), (words, out)
    assert "owner candidates: 4" in out, out
    assert "old owner words" not in out and "continued from a previous" not in out, out
    assert "MARKER 2026-12-22T13:07:38.770Z (9 ms before a task notification: the trigger closed a form" in out, out
    assert "MARKER 2026-12-22T16:00:00.000Z (no task notification after it: read it, may be the owner)" in out, out
    assert "'github notice': 1" in out and "'worker restart': 1" in out and "'compaction summary': 1" in out, out


def test_score_keeps_late_seasonal_reels_apart():
    """A seasonal Reel posted after its post_by date reads against holiday traffic, so `score` gives it its own group,
    "late-seas", out of the format medians and the slot and shape tables (ROUTINE step 1; DIAGNOSIS 27 Dec). One posted
    on its post_by date is on time and scores with its format."""
    import contextlib
    import io
    import tempfile
    import types
    import atlas.__main__ as m
    saved = {n: getattr(m, n) for n in ("ROOT", "LOG", "_find", "content_entries")}
    short = {"version": "E", "beats": ["one", "two"]}
    posts = [dict(entry="n", kind="reel", at="2026-12-20T20:00:00+00:00", format="short-E"),
             dict(entry="s", kind="reel", at="2026-12-23T20:00:00+00:00", format="short-E", post_by="2026-12-23"),
             dict(entry="l", kind="reel", at="2026-12-27T20:00:00+00:00", format="short-E", post_by="2026-12-23",
                  expires="2026-12-31")]
    reach48 = {"n": 100, "s": 50, "l": 400}
    hist = [dict(entry=e, kind="reel", age_h=age, reach=r, views=r, ig_reels_avg_watch_time=4000, reels_skip_rate=40)
            for e, top in reach48.items() for age, r in ((1, 2), (48, top))]
    try:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "content").mkdir()
            (Path(tmp) / "content" / "stats_history.jsonl").write_text("\n".join(json.dumps(h) for h in hist) + "\n")
            (Path(tmp) / "content" / "names.json").write_text("[]")
            m.ROOT, m.LOG = Path(tmp), Path(tmp) / "content" / "published.json"
            m.LOG.write_text(json.dumps(posts))
            m._find = lambda item: None
            m.content_entries = lambda: {e: {"name": e.upper(), "short": short} for e in reach48}
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                m.cmd_score(types.SimpleNamespace(hours=48))
            out = out.getvalue()
    finally:
        for n, v in saved.items():
            setattr(m, n, v)
    fmt = {line.split()[0]: line.split()[2] for line in out.splitlines() if line.split()[:1] in (["n"], ["s"], ["l"])}
    assert fmt == {"n": "short-E", "s": "short-E", "l": "late-seas"}, (fmt, out)
    assert "short-E   n=2  reach 73" in out and "late-seas n=1  reach 398" in out, out   # our 2 early plays come off
    assert "late-seas: a seasonal Reel posted after its post_by date" in out, out
    two = next(line for line in out.splitlines() if line.strip().startswith("two beats"))
    assert "20:00 n=2 reach 73 breakouts 0 (N, S)" in two, two      # the late one's 398 stays out of the shape table
    night = next(line for line in out.splitlines() if line.strip().startswith("night"))
    assert "n=2" in night and night.endswith("(N, S)"), night               # and out of the slot table


def test_score_keeps_the_first_week_back_apart():
    """After a month or more without a post, reach is lower while the system relearns (Mosseri, Mar 2026; DIAGNOSIS
    1 Jan), so `score` puts the first 7 days of posts after such a gap in their own group, "return", out of the format
    medians and the slot and shape tables. A post after the 7 days scores with its format again, a short gap changes
    nothing, and a late seasonal Reel in the window stays late-seas."""
    import contextlib
    import io
    import tempfile
    import types
    import atlas.__main__ as m
    saved = {n: getattr(m, n) for n in ("ROOT", "LOG", "_find", "content_entries")}
    short = {"version": "E", "beats": ["one", "two"]}
    posts = [dict(entry="a", kind="reel", at="2026-11-01T20:00:00+00:00", format="short-E"),
             dict(entry="g", kind="reel", at="2026-11-04T20:00:00+00:00", format="short-E"),          # a 3-day gap
             dict(entry="c", kind="reel", at="2026-12-10T20:00:00+00:00", format="short-E"),          # 36 days: back
             dict(entry="d", kind="reel", at="2026-12-16T20:00:00+00:00", format="short-E"),          # day 6
             dict(entry="s", kind="reel", at="2026-12-12T20:00:00+00:00", format="short-E", post_by="2026-12-01"),
             dict(entry="e", kind="reel", at="2026-12-17T21:00:00+00:00", format="short-E")]          # day 7: normal
    reach48 = {"a": 100, "g": 50, "c": 40, "d": 30, "s": 60, "e": 200}
    hist = [dict(entry=e, kind="reel", age_h=age, reach=r, views=r, ig_reels_avg_watch_time=4000, reels_skip_rate=40)
            for e, top in reach48.items() for age, r in ((1, 2), (48, top))]
    try:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "content").mkdir()
            (Path(tmp) / "content" / "stats_history.jsonl").write_text("\n".join(json.dumps(h) for h in hist) + "\n")
            (Path(tmp) / "content" / "names.json").write_text("[]")
            m.ROOT, m.LOG = Path(tmp), Path(tmp) / "content" / "published.json"
            m.LOG.write_text(json.dumps(posts))
            m._find = lambda item: None
            m.content_entries = lambda: {e: {"name": e.upper(), "short": short} for e in reach48}
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                m.cmd_score(types.SimpleNamespace(hours=48))
            out = out.getvalue()
    finally:
        for n, v in saved.items():
            setattr(m, n, v)
    fmt = {line.split()[0]: line.split()[2] for line in out.splitlines() if line.split()[:1] in ([k] for k in reach48)}
    assert fmt == {"a": "short-E", "g": "short-E", "c": "return", "d": "return", "s": "late-seas", "e": "short-E"}, (fmt, out)
    assert "short-E   n=3  reach 98" in out and "return    n=2  reach 33" in out, out   # our 2 early plays come off
    assert "return: posted in the first 7 days after a month or more without a post" in out, out
    two = next(line for line in out.splitlines() if line.strip().startswith("two beats"))
    assert "20:00 n=3" in two and two.endswith("(A, G, E)"), two    # c, d and s stay out of the shape table
    night = next(line for line in out.splitlines() if line.strip().startswith("night"))
    assert "n=3" in night and night.endswith("(A, G, E)"), night               # and out of the slot table


def test_dropped_caption_goes_up_as_a_comment():
    """media_publish can succeed and drop the caption (config_issue CAPTION_NOT_ATTACHED, DIAGNOSIS 30 Dec): the
    caption then goes up as a comment on our own post and the issue is returned for the post log. A normal publish
    (no config_issue) reports nothing and comments nothing."""
    import io
    import tempfile
    import urllib.parse
    import urllib.request
    from atlas import publish
    from atlas import __main__ as cli
    seen, reply = [], {}

    class Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def fake_urlopen(req, timeout=None):
        seen.append(req)
        if req.full_url.endswith("/media_publish"):
            return Resp(json.dumps({"id": "9", **reply}).encode())
        if "fields=status_code" in req.full_url:
            return Resp(b'{"status_code": "FINISHED"}')
        return Resp(b'{"id": "c1"}')

    saved = (publish.HOLD, urllib.request.urlopen)
    with tempfile.TemporaryDirectory() as d:
        try:
            publish.HOLD, urllib.request.urlopen = Path(d) / "API_HOLD", fake_urlopen
            p = publish.Publisher(user_id="1", host="graph.instagram.com", token="tok")
            assert p.reel("https://x/reel.mp4", "Name a planet.") == "9" and p.publish_issue == ""
            assert cli._caption_check(p, "9", "Name a planet.", False) == "" and len(seen) == 3
            reply["config_issue"] = "CAPTION_NOT_ATTACHED"
            seen.clear()
            assert p.reel("https://x/reel.mp4", "Name a planet.") == "9"
            issue = cli._caption_check(p, "9", "Name a planet.", False)
            assert "CAPTION_NOT_ATTACHED" in issue, issue
            last = seen[-1]
            assert last.full_url.endswith("/9/comments"), last.full_url
            assert urllib.parse.parse_qs(last.data.decode())["message"] == ["Name a planet."]
        finally:
            publish.HOLD, urllib.request.urlopen = saved


if __name__ == "__main__":
    test_score_keeps_the_first_week_back_apart()
    test_dropped_caption_goes_up_as_a_comment()
    test_score_keeps_late_seasonal_reels_apart()
    test_owner_scan_never_hides_an_owner_message()
    test_token_refresh_waits_a_day_and_never_hides_a_working_token()
    test_follows_across_a_gap_need_a_full_pull()
    test_request_numbers_skip_taken_ids()
    test_rerendered_request_keeps_its_credit()
    test_planet_rerender_keeps_the_request()
    test_narrated_reel_refuses_without_voice()
    test_token_asks_survive_a_lost_transcript()
    test_outage_sweep_reads_the_shift_output()
    test_proxy_auth_never_sends_a_token()
    test_out_of_season_reels_never_post()
    test_next_refuses_a_catch_up()
    test_shift_ignores_and_retires_out_of_season_reels()
    test_shift_as_of_projects_without_writing()
    test_christmas_reels_have_post_by()
    test_seasonal_swaps_one_a_day()
    test_seasonal_shortfall_sends_the_longest_season_late()
    test_seasonal_swaps_keep_next_stops()
    test_pointer_comments_wait()
    test_voice_lint()
    test_request_names()
    test_same_name_same_planet()
    test_launch_entries_valid()
    test_random_names_render(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    print("ok")
