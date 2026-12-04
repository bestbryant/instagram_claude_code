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
    spec = importlib.util.spec_from_file_location("shift_queue", ROOT / "tools" / "shift_queue.py")
    sq = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sq)
    slots = [f"2026-12-{d}T{h}:00:00Z" for d in range(19, 24) for h in ("14", "20")]
    rows = [{"entry": f"o{i}", "kind": "reel", "not_before": s} for i, s in enumerate(slots)]
    rows += [{"entry": f"s{i}", "kind": "reel", "not_before": f"2026-12-{24 + 2 * i}T14:00:00Z", "post_by": "2026-12-23"}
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
    assert [got[f"s{i}"] for i in range(3)] == ["2026-12-21T20:00:00Z", "2026-12-22T20:00:00Z", "2026-12-23T20:00:00Z"], got
    assert sorted(got.values()) == sorted(slots + [f"2026-12-{24 + 2 * i}T14:00:00Z" for i in range(3)])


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
            info = p.check_token(refresh=True)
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


if __name__ == "__main__":
    test_proxy_auth_never_sends_a_token()
    test_christmas_reels_have_post_by()
    test_seasonal_swaps_one_a_day()
    test_pointer_comments_wait()
    test_voice_lint()
    test_request_names()
    test_same_name_same_planet()
    test_launch_entries_valid()
    test_random_names_render(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    print("ok")
