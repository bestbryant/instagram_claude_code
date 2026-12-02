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


if __name__ == "__main__":
    test_christmas_reels_have_post_by()
    test_pointer_comments_wait()
    test_voice_lint()
    test_request_names()
    test_same_name_same_planet()
    test_launch_entries_valid()
    test_random_names_render(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    print("ok")
