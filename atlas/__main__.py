"""Atlas of Elsewhere: content engine CLI.

  python -m atlas launch [--only 000,001] [--no-reels] [--jobs 4] [--file content/halloween.json]
  python -m atlas planet "Biscuit" [--by @someone] [--no-reel]
  python -m atlas grid
  python -m atlas avatar
  python -m atlas process 001              # "how it's made" Reel
  python -m atlas tapstop                  # "Tap to stop. That's where you're moving."
  python -m atlas publish output/launch/001-veyra --kind reel --base-url https://… [--dry-run]
  python -m atlas prepare --days 1         # render what is due today and tomorrow
  python -m atlas next --base-url https://… [--dry-run]
  python -m atlas inbox [--chart]          # name requests from comments
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

from . import captions, text
from .season import out_of_season
from .render import Spec, build, frame, ink_palette, printed, seed_from, spec_inks, to_image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
LAUNCH = ROOT / "content" / "launch.json"
SCHEDULE = ROOT / "content" / "schedule.json"
LOG = ROOT / "content" / "published.json"
STATS = ROOT / "content" / "stats.json"
ENGINE = 5   # bump when a change to the Reel renderer should re-render every unposted Reel
GITHUB_REPO = os.environ.get("ATLAS_GITHUB_REPO", "bestbryant/instagram_claude_code")   # public repo that serves the videos


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "planet"


def _resize(img: np.ndarray, size) -> np.ndarray:
    return np.asarray(to_image(img).resize(size, Image.LANCZOS), np.float32) / 255


def focus_crop(raw: np.ndarray, focus, size, zoom=2.0) -> np.ndarray:
    """A close-up window centred on the gag."""
    H, W = raw.shape[:2]
    cw = int(W / zoom)
    ch = min(int(cw * size[1] / size[0]), H)
    x0 = int(np.clip(focus[0] * W - cw / 2, 0, W - cw))
    y0 = int(np.clip(focus[1] * H - ch * 0.55, 0, H - ch))
    return _resize(raw[y0:y0 + ch, x0:x0 + cw], size)


SLIDES = ("1-cover.jpg", "2-detail.jpg", "3-punch.jpg", "4-page.jpg", "5-invite.jpg")


def make(entry: dict, spec: Spec, seed: int, folder: Path, reel=True, by=None, requested_by=None) -> Path:
    # a charted request re-rendered from its entry (tools/render_ids.py, prepare) keeps "Found for @handle"
    by, requested_by = by or entry.get("discovered_by"), requested_by or entry.get("discovered_by")
    folder.mkdir(parents=True, exist_ok=True)
    for old in ("2-notes.jpg", "3-page.jpg", "4-guide.jpg"):
        (folder / old).unlink(missing_ok=True)
    W, H = text.ART
    scene = build(spec, seed, int(W * 1.5), int(H * 1.5))
    raw = frame(scene, grain=0)
    inks = ink_palette(_resize(raw, text.ART), extra=spec_inks(spec))
    s16 = seed & 0xFFFF
    # slide 1 leans in on the joke; slide 2 (where Instagram re-serves carousels) goes closer still
    framing = entry.get("framing", {})
    art = focus_crop(raw, scene.focus, text.ART, framing.get("cover", 1.3)) if framing.get("cover", 1.3) > 1 else _resize(raw, text.ART)
    art_img = printed(art, inks, s16)
    zoom = framing.get("detail", 1.9 if "sign" in scene.marks and spec.gag else 2.4)
    close = printed(focus_crop(raw, scene.focus, (text.PAGE[0] - 2 * text.MARGIN, 1010), zoom), inks, (seed >> 16) & 0xFFFF)
    slides = [text.cover(art_img, entry, s16), text.detail(close, entry, s16), text.punch(entry, s16),
              text.page(entry, s16), text.invite(close, entry, s16)]
    for name, img in zip(SLIDES, slides):
        img.save(folder / name, quality=93, subsampling=0)
    (folder / "caption-carousel.txt").write_text(captions.carousel(entry, by) + "\n")
    (folder / "caption-reel.txt").write_text(captions.reel(entry, by) + "\n")
    (folder / "alt-text.txt").write_text(captions.alt_text(entry, spec) + "\n")
    (folder / "entry.json").write_text(json.dumps(entry, indent=2, ensure_ascii=False) + "\n")
    if reel:
        from .reel import render_reel
        render_reel(spec, seed, entry, folder / "reel.mp4", cover_path=folder / "reel-cover.jpg", requested_by=requested_by)
        (folder / "reel-entry.json").write_text(json.dumps({**entry, "_engine": ENGINE}, indent=2, ensure_ascii=False) + "\n")
    return folder


def _launch_one(args):
    entry, reel, dest = args
    folder = OUT / dest / f"{entry['id']}-{slug(entry['name'])}"
    make(entry, Spec(**entry["spec"]), seed_from(entry["name"]), folder, reel=reel)
    return f"{entry['id']} {entry['name']} -> {folder.relative_to(ROOT)}"


def cmd_launch(a):
    src = Path(a.file) if a.file else LAUNCH
    dest = a.dest or ("launch" if src.resolve() == LAUNCH else src.stem)
    entries = json.loads(src.read_text())
    if a.only:
        keep = set(a.only.split(","))
        entries = [e for e in entries if e["id"] in keep]
    jobs = [(e, not a.no_reels, dest) for e in entries]
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as pool:
            for line in pool.map(_launch_one, jobs):
                print(line, flush=True)
    else:
        for j in jobs:
            print(_launch_one(j), flush=True)


NUMBERS = ROOT / "content" / "numbers.json"


def next_number() -> str:
    """Requested planets get real atlas numbers from 101 up, skipping any number already in a content file, the
    schedule or the log: batches took 101 and 102 before any request came, and content/numbers.json didn't exist, so the
    first request would have shared Vera's id and the second Crumb's (DIAGNOSIS 20 Dec)."""
    state = json.loads(NUMBERS.read_text()) if NUMBERS.exists() else {"next": 101}
    taken = set(content_entries())
    for f in (SCHEDULE, LOG):
        if f.exists():
            taken |= {r["entry"] for r in json.loads(f.read_text())}
    n = state["next"]
    while f"{n:03d}" in taken:
        n += 1
    NUMBERS.write_text(json.dumps({"next": n + 1}) + "\n")
    return f"{n:03d}"


def cmd_planet(a):
    from .lore import chart
    charted = json.loads(CHARTED.read_text()) if CHARTED.exists() else []
    stored = next((e for e in charted if a.number and e["id"] == a.number), None)
    by = a.by or (stored or {}).get("discovered_by")     # a re-render keeps its requester and its "request" label
    entry, spec, seed = chart(a.name, a.number or (next_number() if by else None), by=by)
    if stored and (stored["name"] != entry["name"]
                   or (stored.get("short") or {}).get("version") != entry["short"]["version"]):
        # A hand-written request (voiced E, ROUTINE step 5) re-charted from the silent template would replace its
        # entry and render, and still pass check_item and QA (DIAGNOSIS 19-20 Dec). Render it from its entry instead.
        sys.exit(f"{stored['id']} {stored['name']} (version {(stored.get('short') or {}).get('version')}) in "
                 f"content/charted.json is not the template's {entry['name']} (version {entry['short']['version']}); "
                 f"re-charting would replace it. Re-render it from its entry: python3 tools/render_ids.py --force {stored['id']}")
    if by:
        entry["discovered_by"] = by
    folder = make(entry, spec, seed, OUT / "requests" / f"{entry['id']}-{slug(entry['name'])}", reel=not a.no_reel, by=by, requested_by=by)
    if stored:     # a re-render of a queued template request: keep its entry in step
        CHARTED.write_text(json.dumps([entry if e["id"] == entry["id"] else e for e in charted], indent=2, ensure_ascii=False) + "\n")
    print(f"{entry['name']}: {entry['subtitle']} -> {folder.relative_to(ROOT)}")


def cmd_grid(a):
    """Preview of the profile grid (newest first, 3:4 tiles like the app)."""
    covers = sorted((OUT / "launch").glob("*/1-cover.jpg"), reverse=True)
    if not covers:
        sys.exit("render the launch batch first: python -m atlas launch")
    tw, th, gap = 360, 480, 4
    rows = (len(covers) + 2) // 3
    sheet = Image.new("RGB", (3 * tw + 2 * gap, rows * th + (rows - 1) * gap), (255, 255, 255))
    for i, p in enumerate(covers):
        im = Image.open(p)
        w = int(im.height * 3 / 4)
        im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height)).resize((tw, th), Image.LANCZOS)
        sheet.paste(im, ((i % 3) * (tw + gap), (i // 3) * (th + gap)))
    dest = OUT / "grid-preview.jpg"
    sheet.save(dest, quality=90)
    print(dest.relative_to(ROOT))


def cmd_process(a):
    """'How it's made' Reel for a launch entry id (e.g. 001, H02) or any name."""
    from .reel import render_process
    entries = {e["id"]: e for f in (LAUNCH, ROOT / "content" / "halloween.json") for e in json.loads(f.read_text())}
    if a.target in entries:
        entry = entries[a.target]
        spec, seed = Spec(**entry["spec"]), seed_from(entry["name"])
    else:
        from .lore import chart
        entry, spec, seed = chart(a.target)
    dest = OUT / "process" / f"{entry['id']}-{slug(entry['name'])}.mp4"
    render_process(spec, seed, entry, dest)
    caption = (f"How {entry['name']} gets made: the sky first, then each ridge from the farthest to the nearest, "
               f"then the people, then the inks, like a screen print. Every layer is drawn in code.\n\n"
               f"Leave a name in the comments and I'll draw its planet next.\n\n#illustration #creativecoding #worldbuilding")
    dest.with_suffix(".txt").write_text(caption + "\n")
    print(dest.relative_to(ROOT))


def cmd_tapstop(a):
    """'Tap to stop' Reel: every planet flashes by; wherever you pause is where you're moving."""
    from .video import H as VH, W as VW, Shot, overlay, render_shots
    from .render import print_finish
    entries = [e for f in (LAUNCH, ROOT / "content" / "halloween.json") for e in json.loads(f.read_text())]
    stills = []
    for e in entries:
        spec, seed = Spec(**e["spec"]), seed_from(e["name"])
        img = frame(build(spec, seed, VW, VH), grain=0)
        stills.append((e, print_finish(img, ink_palette(img, extra=spec_inks(spec)), seed & 0xFFFF)))
        print("drew", e["name"], flush=True)
    top = overlay([dict(text="Tap to stop.", y=0.2, kind="serif", weight="Medium", size=92),
                   dict(text="That's where you're moving.", y=0.255, kind="italic", size=62)], scrim=0.3)
    shots = []
    order = stills + stills[::-1][1:-1]     # there and back, so the loop has no jump
    for e, img in order:
        label = overlay([dict(text=e["name"], y=0.6, kind="serif", weight="Medium", size=130),
                         dict(text=e["subtitle"], y=0.675, kind="italic", size=48)], scrim=0.25)
        shots.append(Shot(a.beat, still=img, cards=[(label, 0, a.beat, 0, 0)], tick=True))
    dest = OUT / "specials" / "tap-to-stop.mp4"
    render_shots(shots, dest, seed=7, overlays=[(top, 0, sum(x.seconds for x in shots), 0, 0)])
    dest.with_suffix(".txt").write_text(
        "Tap to stop. Wherever it lands is where you're moving.\n\n"
        "Tell me where you ended up, and what you'll miss about home.\n\n#worldbuilding #illustration #imaginaryworlds\n")
    print(dest.relative_to(ROOT))


def cmd_avatar(a):
    """Profile picture: a ringed planet that still reads at 110 px."""
    spec = Spec(palette="lilac_dusk", horizon=1.6, layers=1, giant=True, ring=True, giant_size=0.23,
                giant_x=0.5, giant_y=0.5, suns=0, moons=0, mist=0.0, stars=0.8)
    seed = seed_from(a.seed)
    img = printed(frame(build(spec, seed, 1080, 1080), grain=0))
    dest = OUT / "profile-picture.jpg"
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest, quality=94)
    print(dest.relative_to(ROOT))


def _publish(folder: Path, kind: str, base_url: str, dry_run: bool):
    from .publish import Publisher
    folder = folder.resolve()
    rel = (folder.parent if kind in ("process", "special") else folder).relative_to(OUT).as_posix()
    url = lambda f: f"{base_url.rstrip('/')}/{rel}/{f}"
    p = Publisher(dry_run=dry_run)
    if kind in ("process", "special"):
        video = folder
        cap = video.with_suffix(".txt").read_text().strip()
        media = p.reel(_video_url(video, dry_run), cap,
                       audio_name=f"Atlas of Elsewhere · {video.stem.split('-', 1)[-1].replace('-', ' ').title()} (process)")
        return media, _caption_check(p, media, cap, dry_run)
    if kind == "carousel":
        cap = (folder / "caption-carousel.txt").read_text().strip()
        slides = sorted((f.name for f in folder.glob("[0-9]*-*.jpg")), key=lambda n: int(n.split("-")[0]))
        media = p.carousel([url(f) for f in slides], cap)
        return media, _caption_check(p, media, cap, dry_run)
    cap = (folder / "caption-reel.txt").read_text().strip()
    entry = json.loads((folder / "reel-entry.json").read_text()) if (folder / "reel-entry.json").exists() else {}
    name = entry.get("name", "")
    media = p.reel(_video_url(folder / "reel.mp4", dry_run), cap, cover_url=url("reel-cover.jpg"),
                   audio_name=f"Atlas of Elsewhere · {name}" if name else None)
    issue = _caption_check(p, media, cap, dry_run)
    epilogue = content_entries().get(entry.get("id"), {}).get("first_comment")
    if epilogue and not dry_run:
        # the planet's one-line epilogue, as the first comment (the owner can pin it from the app)
        try:
            p.comment(media, epilogue)
        except Exception as err:   # the Reel is up either way
            print("epilogue comment failed:", err)
    return media, issue


def _caption_check(p, media, caption, dry_run):
    """Meta can publish a post and drop its caption (media_publish answers config_issue CAPTION_NOT_ATTACHED;
    DIAGNOSIS 30 Dec). The caption carries the name offer, so a dropped one goes up as a comment on our own post,
    and the owner is told. Returns what was dropped, for the post log ("" when nothing was)."""
    if not p.publish_issue:
        return ""
    print(f"PUBLISH WARNING: {media} went up with {p.publish_issue}")
    if "CAPTION_NOT_ATTACHED" in p.publish_issue and not dry_run:
        try:
            p.comment(media, caption)
            print("CAPTION NOT ATTACHED: the caption is now a comment on the post; tell the owner to paste it into "
                  "the post's caption from the app")
        except Exception as err:   # the post is up either way
            print("caption comment failed:", err)
    return p.publish_issue


def _video_url(path: Path, dry_run: bool = False) -> str:
    """A public URL for a pushed video. The Instagram-login API needs video_url (no
    resumable upload), and raw.githubusercontent serves octet-stream, so this uses
    jsDelivr at the exact commit, which serves video/mp4 and never goes stale."""
    import subprocess
    import urllib.request
    sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    rel = path.resolve().relative_to(ROOT).as_posix()
    u = f"https://cdn.jsdelivr.net/gh/{GITHUB_REPO}@{sha}/{rel}"
    if dry_run:
        return u
    try:
        with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=60) as r:
            size = int(r.headers.get("Content-Length", 0))
            if size != path.stat().st_size or "video" not in r.headers.get("Content-Type", ""):
                raise RuntimeError(f"{u} serves {size} bytes of {r.headers.get('Content-Type')}; push the commit first")
        return u
    except (urllib.error.URLError, TimeoutError) as e:
        # since 27 Oct jsDelivr refuses the repo ("Package size exceeded the configured limit of 50 MB", a 403), and
        # since 16 Nov it answers 404 or 503: fall back to raw.githubusercontent at the same commit, which sends
        # application/octet-stream (Instagram reads the file)
        print(f"jsDelivr unavailable ({getattr(e, 'code', None) or e}); using raw.githubusercontent")
    u = f"https://raw.githubusercontent.com/{GITHUB_REPO}/{sha}/{rel}"
    with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=60) as r:
        size = int(r.headers.get("Content-Length", 0))
        if size != path.stat().st_size:
            raise RuntimeError(f"{u} serves {size} bytes; push the commit first")
    return u


def cmd_publish(a):
    media, issue = _publish(Path(a.folder), a.kind, a.base_url, a.dry_run)
    print("published media id:", media, f"(dropped: {issue})" if issue else "")


SLOT_HOUR = 22   # the daily post, UTC (6 pm New York): first showings arrive in the US evening (docs/DIAGNOSIS.md, 21 Oct)
REQUESTS = ROOT / "content" / "requests.json"
URL_RE = re.compile(r"https?://|www\.", re.I)
LEAD_RE = re.compile(r"^(please|pls|plz|can you|could you|do|chart|map|make|planet|my name is|name|for|try|"
                     r"my (dog|cat|pet|puppy|kitten|bird|bunny|hamster|horse|grandma|grandpa|nan|mom|mum|dad|"
                     r"sister|brother|friend|son|daughter|baby|girlfriend|boyfriend|wife|husband)('?s name is)?)"
                     r"\b[:,]?\s*", re.I)


def request_name(comment: str) -> str | None:
    """Pull a planet name out of a comment, or None if it isn't a request."""
    import unicodedata
    if URL_RE.search(comment):
        return None
    t = re.sub(r"@[\w.]+", " ", comment)
    t = "".join(c for c in t if unicodedata.category(c)[0] in "LNPZ")
    t = " ".join(t.split())
    while LEAD_RE.match(t):
        t = LEAD_RE.sub("", t, count=1)
    t = t.strip(" .!?:;,\"'“”")
    t = re.sub(r"[\s,]+(please|pls|plz|thanks|thank you|thx|ty)$", "", t, flags=re.I).strip(" .!?:;,\"'“”")
    words = t.split()
    if not 1 <= len(words) <= 3 or len(t) > 24 or not any(c.isalpha() for c in t):
        return None
    if len(words) > 1 and not any(w[0].isupper() for w in words):
        return None
    if t.lower() in {"wow", "nice", "love", "love it", "amazing", "beautiful", "cool", "omg", "yes", "no", "me", "first"}:
        return None
    return t


SENSITIVE = re.compile(r"\b(passed|rip|r\.i\.p|rest in peace|rainbow bridge|in memory|memorial|died|dying|put down|"
                       r"lost (him|her|them|my)|miss(ing)? (him|her|them|you)|gone too soon|funeral|late (mum|mom|dad|"
                       r"husband|wife|son|daughter|brother|sister|grandma|grandpa|nan)|grave|angel|cancer|hospice|"
                       r"miscarriage|stillborn|loss|grief|grieving)\b", re.I)
TITLES = {"grandma", "grandpa", "granny", "nan", "nana", "nanna", "aunt", "auntie", "uncle", "mr", "mrs", "ms",
          "dr", "captain", "sir", "lady", "baby", "little", "big", "old"}


def first_name_only(name: str) -> str:
    """'Emma Johnson' -> 'Emma': no private surnames on public posts. Keeps 'Grandma Rose'."""
    words = name.split()
    if len(words) >= 2 and all(w[:1].isupper() for w in words) and words[0].lower() not in TITLES:
        return words[0]
    return name


REQUEST_LEAD_HOURS = 24   # time to write a voiced planet for a request, render and check it (docs/ROUTINE.md step 5)


def queue_request(entry_id: str, by: str, now=None) -> str:
    """Give a requested planet's Reel the first queued slot at least REQUEST_LEAD_HOURS away.
    The queue keeps its slot times (two a day: content/schedule.json not_before) and everything from that slot on
    moves one slot later. Fixed nights (rows marked fixed_date, e.g. Halloween), seasonal rows (post_by: moving one
    could push it out of season, DIAGNOSIS 8 Dec) and teased pairs (a part two, the row
    with 'after', and the part one whose end card names its weekday) keep theirs. The row is held until the Reel has been checked
    (python3 tools/add_batch.py --release ID)."""
    from datetime import datetime, time, timedelta, timezone
    now = now or datetime.now(timezone.utc)
    sched = json.loads(SCHEDULE.read_text())
    posted = {(x["entry"], x["kind"]) for x in (json.loads(LOG.read_text()) if LOG.exists() else [])}
    when = lambda r: datetime.fromisoformat(r["not_before"].replace("Z", "+00:00"))
    stamp = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
    live = [r for r in sched if r.get("not_before") and r["kind"] == "reel" and not r.get("hold")
            and (r["entry"], r["kind"]) not in posted and not out_of_season(r, now)]
    lead = now + timedelta(hours=REQUEST_LEAD_HOURS)
    part_ones = {tuple(r["after"]) for r in live if r.get("after")}
    keep = lambda r: r.get("fixed_date") or r.get("post_by") or r.get("after") or (r["entry"], r["kind"]) in part_ones
    later = sorted((r for r in live if not keep(r) and when(r) >= lead), key=when)
    pinned = {when(r) for r in live if keep(r) and when(r) >= lead}
    if later:
        slots = [when(r) for r in later]
        # one more slot at the end: the same time of day as two slots back (the queue runs two a day), a day later
        end = (slots[-2] if len(slots) > 1 else slots[-1]) + timedelta(days=1)
        end = end if end > slots[-1] else slots[-1] + timedelta(days=1)
        while end in pinned:
            end += timedelta(days=1)
        slots.append(end)
        for r, t in zip(later, slots[1:]):
            r["not_before"] = stamp(t)
        slot = slots[0]
    else:
        day = lead.date()
        slot = datetime.combine(day, time(SLOT_HOUR), timezone.utc)
        if slot < lead:
            slot += timedelta(days=1)
    row = {"day": later[0]["day"] if later else 1, "entry": entry_id, "kind": "reel", "hold": True,
           "note": f"request from {by}: held until rendered and checked", "not_before": stamp(slot)}
    at = sched.index(later[0]) if later else len(sched)
    sched.insert(at, row)
    SCHEDULE.write_text(json.dumps(sched, indent=1, ensure_ascii=False) + "\n")
    return row["not_before"]


TOKEN_STATUS = ROOT / "content" / "token_status.json"


TOKEN_MIN_AGE_H = 24   # Meta refreshes only tokens "at least 24 hours old" (refresh_access_token reference)
TOKEN_DAYS = 60        # a new long-lived token lasts about 60 days (docs/PUBLISHING.md step 2)


def cmd_token(a):
    """Check the access token (/me) and, with --refresh, extend it about 60 days; record dates, never the token.

    The first time a token works, its date goes in content/token_status.json (first_ok_at, with an expiry estimated
    60 days on). --refresh skips the call until the token has worked for 24 h: Meta refreshes only tokens at least
    24 h old, and the token the owner saves at the handover is new. A refresh Meta refuses after /me passed is
    printed as a refresh failure under "token OK", never as a dead token (DIAGNOSIS 22 Dec)."""
    from datetime import datetime, timedelta, timezone
    from .publish import GraphError, Publisher
    pub = Publisher()
    info = pub.check_token()
    print(f"token OK for @{info['username']} ({info['id']})")
    now = datetime.now(timezone.utc)
    st = json.loads(TOKEN_STATUS.read_text()) if TOKEN_STATUS.exists() else {}
    if not st.get("first_ok_at") and st.get("checked_at"):
        st["first_ok_at"] = st["checked_at"]   # a status from before 22 Dec: its refresh proves a day's age then
    new = not st.get("first_ok_at")
    if new:
        st = {"first_ok_at": now.isoformat(timespec="seconds"),
              "expires_on": (now + timedelta(days=TOKEN_DAYS)).date().isoformat(), "estimated": True}
        TOKEN_STATUS.write_text(json.dumps(st, indent=1) + "\n")
        print(f"first time this token works: recorded; valid until about {st['expires_on']} (estimated: "
              f"{TOKEN_DAYS} days on; a refresh is possible from {TOKEN_MIN_AGE_H} h after now)")
    first = datetime.fromisoformat(st["first_ok_at"])
    ready = first + timedelta(hours=TOKEN_MIN_AGE_H)
    if not a.refresh:
        if st.get("checked_at"):
            print(f"last refresh {st['checked_at'][:10]}: valid until about {st['expires_on']}")
        elif not new:
            print(f"never refreshed; first worked {st['first_ok_at'][:16]}Z: valid until about {st['expires_on']} "
                  f"(estimated)")
        return
    if now < ready:
        print(f"refresh skipped: this token first worked at {st['first_ok_at'][:16]}Z, under {TOKEN_MIN_AGE_H} h ago, "
              f"and Meta refreshes only tokens at least {TOKEN_MIN_AGE_H} h old. It is valid until about "
              f"{st['expires_on']}; refresh from {ready.isoformat(timespec='minutes')[:16]}Z (the Monday runs do).")
        return
    try:
        r = pub.refresh_token()
    except GraphError as e:
        print(f"refresh FAILED, but the token works (/me passed above), so this is not a dead token: don't ask for a "
              f"new one on this alone. {str(e)[:220]}. Valid until about {st['expires_on']}"
              f"{' (estimated)' if st.get('estimated') else ''}; retry at the next run, and ask the owner for a "
              f"fresh token only if /me fails or fewer than 10 days are left.")
        return
    st.update({"checked_at": now.isoformat(timespec="seconds"), "days_left": r["days_left"],
               "expires_on": (now + timedelta(days=r["days_left"])).date().isoformat(),
               "estimated": False, "same_token": r["same_token"]})
    TOKEN_STATUS.write_text(json.dumps(st, indent=1) + "\n")
    if r["same_token"] is None:
        note = ("; whether the refresh changed the token can't be seen (a network secret, or a reply without it): if "
                "calls start failing with code 190, ask the owner to save a fresh one in the credential form")
    elif not r["same_token"]:
        note = "; the refresh returned a NEW token, so the IG_ACCESS_TOKEN setting needs updating"
    else:
        note = ""
    print(f"refreshed: valid about {r['days_left']} more days (until about {st['expires_on']})" + note)


def cmd_inbox(a):
    """Collect name requests from recent comments into content/requests.json."""
    from .publish import Publisher
    p = Publisher(dry_run=a.dry_run)
    queue = json.loads(REQUESTS.read_text()) if REQUESTS.exists() else []
    seen = {q["comment_id"] for q in queue}
    me = "" if a.dry_run else p.username()
    new = []
    for media in ([] if a.dry_run else p.recent_media(a.limit)):
        # a story episode's caption ends on a question, so a short comment there may be an answer
        # ("Mum", "Umbrella") rather than a name: those wait for a person to read them
        asks = any(line.strip().endswith("?") for line in (media.get("caption") or "").split("\n"))
        for c in p.recent_comments(media["id"]):
            if c["id"] in seen or c.get("username") == me:
                continue
            text_ = c.get("text", "")
            name = request_name(text_)
            if name:
                status = "needs_owner" if SENSITIVE.search(text_) else ("check" if asks and not LEAD_RE.match(text_.strip()) else "new")
                new.append({"comment_id": c["id"], "media_id": media["id"], "by": "@" + c.get("username", ""),
                            "name": first_name_only(name), "text": text_, "status": status})
    queue += new
    if not a.dry_run:
        REQUESTS.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(new)} new request(s); {sum(q['status'] == 'new' for q in queue)} waiting; "
          f"{sum(q['status'] == 'check' for q in queue)} to check (maybe an answer to the caption's question); "
          f"{sum(q['status'] == 'needs_owner' for q in queue)} held for the owner (sensitive)")
    for q in queue:
        if q["status"] in ("new", "check"):
            print(f"  [{q['status']}] {q['by']:<22} {q['name']:<24} ← “{q['text'][:60]}”")
    if a.chart:
        from .lore import chart
        for q in queue:
            if q["status"] != "new":
                continue
            entry, spec, seed = chart(q["name"], next_number(), by=q["by"])
            entry["discovered_by"] = q["by"]
            folder = make(entry, spec, seed, OUT / "requests" / f"{entry['id']}-{slug(entry['name'])}", reel=not a.no_reel, by=q["by"], requested_by=q["by"])
            q["status"], q["folder"], q["entry"] = "charted", str(folder.relative_to(ROOT)), entry["id"]
            charted = json.loads(CHARTED.read_text()) if CHARTED.exists() else []
            CHARTED.write_text(json.dumps(charted + [entry], indent=2, ensure_ascii=False) + "\n")
            slot = queue_request(entry["id"], q["by"])
            print(f"charted {q['name']} -> {q['folder']}; queued (held until checked) for {slot}")
        if not a.dry_run:
            REQUESTS.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n")


LAUNCH_DAY = "2026-10-18"   # schedule day 1


def _group(content_file: str) -> str:
    """The output folder for a content file's entries (the one _find looks in): request planets
    (content/charted.json) live in output/requests."""
    return {"launch.json": "launch", "charted.json": "requests"}.get(content_file, Path(content_file).stem)


def _find(item):
    if item["kind"] == "process":
        return next((OUT / "process").glob(f"{item['entry']}-*.mp4"), None)
    if item["kind"] == "special":
        hit = OUT / "specials" / f"{item['entry']}.mp4"
        return hit if hit.exists() else None
    for group in ("launch", "halloween", "sequels", "names", "requests"):
        hit = next((OUT / group).glob(f"{item['entry']}-*"), None)
        if hit:
            return hit
    return None


CONTENT_FILES = ("launch.json", "halloween.json", "sequels.json", "names.json", "charted.json")
CHARTED = ROOT / "content" / "charted.json"     # planets charted for comment requests


def content_entries() -> dict:
    out = {}
    for f in CONTENT_FILES:
        path = ROOT / "content" / f
        if path.exists():
            out.update({e["id"]: e for e in json.loads(path.read_text())})
    return out


def video_ok(path: Path) -> bool:
    import subprocess
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                           capture_output=True, text=True, timeout=60)
        return r.returncode == 0 and float(r.stdout.strip() or 0) > 3.0
    except (ValueError, subprocess.SubprocessError):
        return False


def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha1(Path(path).read_bytes()).hexdigest()


def preflight(path: Path) -> str | None:
    """What would stop Instagram recommending this Reel: not full-frame 9:16, silent, or a re-upload."""
    import subprocess
    if not video_ok(path):
        return "video missing or broken"
    if path.stat().st_size >= 19.5e6:
        return "over jsDelivr's 20 MB file limit (re-encode at a lower bitrate)"
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True, timeout=60)
    if r.stdout.strip() != "1080,1920":
        return f"not 1080x1920 ({r.stdout.strip()})"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True, timeout=120)
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
    if not m or float(m.group(1)) < -45:
        return "no audible audio (Reels without sound are shown less)"
    log = json.loads(LOG.read_text()) if LOG.exists() else []
    if file_hash(path) in {x.get("sha1") for x in log}:
        return "this exact file was already posted (re-uploads aren't recommended)"
    return None


def check_item(item, folder, entries) -> str | None:
    """Why an item can't be posted yet, or None if it's ready."""
    if folder is None:
        return "not rendered"
    if item["kind"] in ("process", "special"):
        return preflight(folder)
    src = entries.get(item["entry"])
    rendered = folder / ("reel-entry.json" if item["kind"] == "reel" else "entry.json")
    # fields only the other format uses don't make this one stale
    skip = ({"framing", "odd_line", "rule", "subtitle", "facts", "_engine"} if item["kind"] == "reel" else {"camera", "text_y", "opener", "kicker", "cta", "episode"}) | {"first_comment"}
    if item["kind"] == "reel" and rendered.exists() and json.loads(rendered.read_text()).get("_engine") != ENGINE:
        return "stale: rendered with an older Reel engine"
    if item["kind"] == "reel" and src is not None and not src.get("episode") and not src.get("short"):
        return "waiting for its story episode"      # every Reel from here on is a story; older cuts stay unposted
    same = lambda a, b: {k: v for k, v in a.items() if k not in skip} == {k: v for k, v in b.items() if k not in skip}
    if src is not None and (not rendered.exists() or not same(json.loads(rendered.read_text()), src)):
        return "stale: content changed since it was rendered"
    if item["kind"] == "reel":
        problem = preflight(folder / "reel.mp4")
        if problem:
            return problem
        if not (folder / "reel-cover.jpg").exists():
            return "reel cover missing"
    elif not list(folder.glob("[0-9]*-*.jpg")):
        return "slides missing"
    return None


COMMENTS = ROOT / "content" / "comments.json"


def post_due_comments(now, dry_run=False):
    """Comments the account adds to its own posts later (a sequel's 'part two is up', an epilogue a few
    days on), once their time has come and the post they belong on is live. The owner pins them in the app."""
    if not COMMENTS.exists():
        return
    from .publish import Publisher
    from datetime import datetime
    todo = json.loads(COMMENTS.read_text())
    media = {x["entry"]: x["media_id"] for x in (json.loads(LOG.read_text()) if LOG.exists() else []) if x["kind"] == "reel"}
    changed = False
    for c in todo:
        if c.get("posted") or now < datetime.fromisoformat(c["post_at"].replace("Z", "+00:00")) or c["on"] not in media:
            continue
        if c.get("after") and c["after"] not in media:
            continue                                    # e.g. 'part two is up' waits for part two
        if dry_run:
            print(f"would comment on {c['on']}: {c['text'][:60]}")
            continue
        c["comment_id"] = Publisher().comment(media[c["on"]], c["text"])
        c["posted"], changed = True, True
        print(f"commented on {c['on']}" + (" -- PIN THIS in the app" if c.get("pin") else "") + f": {c['text'][:60]}")
    if changed:
        COMMENTS.write_text(json.dumps(todo, indent=2, ensure_ascii=False) + "\n")


def cmd_next(a):
    """Post every scheduled item that is due (day <= today), oldest first, at most --max per run.
    With --asap the days are ignored: post the next ready item in schedule order, once at least
    --gap-hours have passed since the last post. Items that aren't ready are skipped with a warning.
    If ready Reels from two or more missed slots are waiting (a slot is missed once a later slot has begun), the
    queue is behind by more than a slot: nothing posts, and it says to run tools/shift_queue.py --auto first (the
    outage rule: never catch up; DIAGNOSIS 16 Dec). One missed slot still posts, late."""
    from datetime import date, datetime, timedelta, timezone
    schedule = json.loads(SCHEDULE.read_text())
    log = json.loads(LOG.read_text()) if LOG.exists() else []
    done = {(x["entry"], x["kind"]) for x in log}
    now = datetime.now(timezone.utc)
    today = (date.today() - date.fromisoformat(LAUNCH_DAY)).days + 1
    pause = ROOT / "content" / "PAUSED"
    if pause.exists():
        print("posting paused:", pause.read_text().strip())
        return
    post_due_comments(now, a.dry_run)
    if a.asap:
        last = max((datetime.fromisoformat(x["at"]) for x in log), default=None)
        if last and now - last < timedelta(hours=a.gap_hours):
            print(f"last post {last:%H:%M} UTC; next one allowed after {last + timedelta(hours=a.gap_hours):%H:%M} UTC")
            return
    due = [s for s in schedule if (s["entry"], s["kind"]) not in done and (a.asap or s.get("day", 0) <= today)]
    if not due:
        left = [s for s in schedule if (s["entry"], s["kind"]) not in done]
        print(f"day {today}: nothing due" + (f"; next is day {left[0]['day']}" if left else "; schedule complete"))
        return
    entries = content_entries()
    # a slot is a floating Reel's not_before (the rows tools/shift_queue.py --auto moves: kind reel, no fixed_date).
    # The current slot is the latest one that has begun, posted or not; a ready Reel whose slot came before it
    # missed its slot. One missed slot is an ordinary late run and still posts; two or more is an outage (16 Dec)
    floating = lambda r: r.get("kind") == "reel" and bool(r.get("not_before")) and not r.get("fixed_date")

    def slot(r):
        d = datetime.fromisoformat(r["not_before"].replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    current = max((slot(r) for r in schedule if floating(r) and slot(r) <= now), default=None)
    missed = lambda r: floating(r) and current is not None and slot(r) < current
    ready = []                                          # (item, folder): would post now, in schedule order
    for item in due:
        if sum(1 for i, _ in ready if missed(i)) > 1:
            break                                       # already a catch-up; checking the rest changes nothing
        if item.get("hold"):
            continue                                    # parked (see its note)
        if out_of_season(item, now):                    # never posts; retired (held) so the shift, the request
            print(f"SKIP {item['entry']} {item['kind']}: out of season (post by {item['post_by']}); retired, never posted")
            if not a.dry_run:                           # queue and the next run all leave it alone
                item["hold"] = item["retired"] = True
                item["note"] = f"out of season: missed post_by {item['post_by']}; retired {now:%Y-%m-%d}, never posted"
                SCHEDULE.write_text(json.dumps(schedule, indent=1, ensure_ascii=False) + "\n")
            continue
        if item.get("not_before") and now < datetime.fromisoformat(item["not_before"].replace("Z", "+00:00")):
            continue                                    # held for its date (e.g. Halloween night)
        if item.get("after") and tuple(item["after"]) not in done:
            continue                                    # a sequel waits for the post it follows
        folder = _find(item)
        try:
            problem = check_item(item, folder, entries)
        except Exception as err:                        # a broken render elsewhere must not stop this run's post
            problem = f"check failed: {err}"
        if problem:
            print(f"SKIP {item['entry']} {item['kind']} (day {item['day']}): {problem}")
            continue
        ready.append((item, folder))
    late = [i for i, _ in ready if missed(i)]
    if len(late) > 1:
        # Reels from two or more missed slots are ready: the queue is behind by more than a slot (an outage).
        # Posting now would catch up in list order at --gap-hours apart, off the slots, with seasonal Reels and
        # dated teasers on the wrong days. Never catch up: the shift moves every row later by whole days first
        oldest = min((slot(r) for r in due if missed(r) and not r.get("hold") and not out_of_season(r, now)),
                     default=current)
        print("CATCH-UP REFUSED: Reels that missed their slots are ready ("
              + ", ".join(f"{i['entry']} {i['not_before']}" for i in late) + f"; the oldest unposted slot is "
              f"{oldest:%Y-%m-%dT%H:%M:%SZ}), so the queue is behind by more than a slot. Run python3 "
              "tools/shift_queue.py --auto, read it, then --apply, commit and push before posting.")
        return
    posted = 0
    for item, folder in ready:
        if posted >= a.max:
            break
        media, issue = _publish(folder, item["kind"], a.base_url, a.dry_run)
        posted += 1
        print(f"posted {item['entry']} as {item['kind']}: {media}")
        if not a.dry_run:
            video = folder if item["kind"] in ("process", "special") else folder / "reel.mp4"
            sha = {"sha1": file_hash(video)} if item["kind"] != "carousel" else {}
            fmt = {"format": reel_format(entries.get(item["entry"], {}))} if item["kind"] == "reel" else {}
            dropped = {"publish_issue": issue} if issue else {}
            log.append({**item, "media_id": media, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                        **sha, **fmt, **dropped})
            LOG.write_text(json.dumps(log, indent=2) + "\n")
            done.add((item["entry"], item["kind"]))
    if posted:
        post_due_comments(datetime.now(timezone.utc), a.dry_run)   # a sequel's note on the part before it goes up with it


def cmd_stats(a):
    """Pull reach, views, watch time, likes, shares and saves for every post into content/stats.json."""
    from datetime import datetime, timezone
    from .publish import GraphError, Publisher
    p = Publisher()
    log = json.loads(LOG.read_text()) if LOG.exists() else []
    out = {}
    reel_metrics = ["reach", "views", "likes", "comments", "shares", "saved", "ig_reels_avg_watch_time", "reels_skip_rate"]
    feed_metrics = ["reach", "views", "likes", "comments", "shares", "saved"]
    now = datetime.now(timezone.utc)
    old = json.loads(STATS.read_text()).get("posts", {}) if STATS.exists() else {}
    value = lambda d: (d.get("values") or [{}])[0].get("value", (d.get("total_value") or {}).get("value"))
    history = []
    for x in log:
        age = (now - datetime.fromisoformat(x["at"])).total_seconds() / 3600
        if a.recent and age > a.recent:
            if x["media_id"] in old:
                out[x["media_id"]] = old[x["media_id"]]       # keep the last full pull for older posts
            continue
        wanted = feed_metrics if x["kind"] == "carousel" else reel_metrics
        vals = {}
        try:                                               # one call for all metrics (stays well inside the hourly call budget)
            vals = {d["name"]: value(d) for d in p._call("GET", f"{x['media_id']}/insights", metric=",".join(wanted)).get("data", [])}
        except GraphError as err:
            if "API on hold" in str(err) or "OAuthException" in str(err):
                raise
            for m in wanted:                               # an unsupported metric fails the whole call: fall back to one at a time
                try:
                    d = p._call("GET", f"{x['media_id']}/insights", metric=m).get("data", [])
                    if d:
                        vals[m] = value(d[0])
                except GraphError:
                    pass
        if vals.get("reach") and not vals.get("views"):
            # Instagram sometimes answers views 0 and skip rate 0 for a Reel that already has reach (seen 29 Oct): a
            # glitch, not a reading, so keep the last good views and skip rate rather than log a perfect 0% skip
            prev = old.get(x["media_id"], {})
            for m in ("views", "reels_skip_rate"):
                if prev.get(m):
                    vals[m] = prev[m]
                else:
                    vals.pop(m, None)
        out[x["media_id"]] = {"entry": x["entry"], "kind": x["kind"], "at": x["at"], **vals}
        history.append({"t": now.isoformat(timespec="seconds"), "entry": x["entry"], "kind": x["kind"], "age_h": round(age, 1), **vals})
        r = vals.get("reach") or 0
        print(f"{x['at'][:16]} {x['entry']:>4} {x['kind']:<8} reach {r:>5}  views {vals.get('views', '-'):>5}  "
              f"likes {vals.get('likes', '-'):>3}  shares {vals.get('shares', '-'):>3}  saves {vals.get('saved', '-'):>3}  "
              f"watch {vals.get('ig_reels_avg_watch_time', '-')}  skip {vals.get('reels_skip_rate', '-')}")
        if x["kind"] == "reel" and age >= 5 and not vals.get("views"):
            # no Reel before Selk (12 Nov) went past 4 h without a view; Selk sat at 0 for 12 h+ (not distributed)
            print(f"ALERT: {x['entry']} has 0 views at {age:.0f} h: likely held back by Instagram (see DIAGNOSIS 13 Nov)")
    acct = p._call("GET", p.user_id, fields="followers_count,media_count")
    # the account funnel over the last 7 days: strangers reached -> profile visits -> follows (follower count). Instagram
    # counts account insights by its own (Pacific) day, so a 24 h window just after its midnight reads 0
    funnel = {}
    for m in ("reach", "profile_views", "accounts_engaged"):
        try:
            d = p._call("GET", f"{p.user_id}/insights", metric=m, period="day", metric_type="total_value",
                        since=int(now.timestamp()) - 7 * 86400, until=int(now.timestamp())).get("data") or []
            if d:
                funnel[f"{m}_7d"] = (d[0].get("total_value") or {}).get("value")
        except GraphError:
            pass
    print(f"followers {acct.get('followers_count')}  posts {acct.get('media_count')}  "
          f"last 7 days: reach {funnel.get('reach_7d', '-')}  profile visits {funnel.get('profile_views_7d', '-')}")
    with (ROOT / "content" / "stats_history.jsonl").open("a") as f:      # reach over time, for the posting-rate experiment
        for h in history:
            f.write(json.dumps(h) + "\n")
        f.write(json.dumps({"t": now.isoformat(timespec="seconds"), "followers": acct.get("followers_count"),
                            "posts": acct.get("media_count"), **funnel}) + "\n")
    STATS.write_text(json.dumps({"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                 "followers": acct.get("followers_count"), "posts": out}, indent=1) + "\n")


def reel_format(entry: dict) -> str:
    """Which format test version a Reel is (docs/PLAN.md): short-A/B/C, short-D (the atlas cut), long (34 s story) or
    postcard."""
    if entry.get("discovered_by"):
        return "request"                               # a requester's planet: warm viewers, kept out of the format test
    if entry.get("short"):
        return "short-" + entry["short"].get("version", "A")
    return "long" if entry.get("episode") else "postcard"


HISTORY = ROOT / "content" / "stats_history.jsonl"


def follow_credit(hist, window=6, since=""):
    """Share every rise in the follower count between two account snapshots among Reels in proportion to each one's
    reach gain over the previous `window` hours; a part one and its part two ('003' and '003b') count as one unit.
    Returns {"credit": {unit: follows}, "series", "gained", "lost", "unexplained", "gaps"}.

    A rise across a gap longer than the window (the 2-4 Nov usage limit, the token outage from 17 Nov) built up over
    the whole gap, so it is shared by reach gain across the gap, but only when the later pull re-measured every Reel
    measured before the gap (a full `stats`, as on 4 Nov 23:08). After an hourly `stats --recent 50` pull the older
    Reels' gains over the gap can't be seen, and the whole gap's follows would land on whatever posted last; such a
    rise is counted in "gaps" and credited to no one (DIAGNOSIS 21 Dec)."""
    from bisect import bisect_right
    from datetime import datetime, timedelta
    ts = lambda s: datetime.fromisoformat(s)
    acct = sorted((h for h in hist if "followers" in h and "entry" not in h), key=lambda h: h["t"])
    unit = lambda e: e[:-1] if e.endswith("b") else e
    series, measured = {}, {}                                         # unit -> entry -> [(time, reach)]; time -> Reels
    for h in hist:
        if h.get("kind") == "reel" and "t" in h:
            series.setdefault(unit(h["entry"]), {}).setdefault(h["entry"], []).append((ts(h["t"]), h.get("reach") or 0))
            measured.setdefault(h["t"], set()).add(h["entry"])
    for u in series.values():
        for s in u.values():
            s.sort()

    def reach_at(s, t):
        i = bisect_right([x[0] for x in s], t)
        return s[i - 1][1] if i else 0

    credit, gained, lost, unexplained, gaps = {}, 0, 0, 0.0, 0
    for prev, cur in zip(acct, acct[1:]):
        d = (cur.get("followers") or 0) - (prev.get("followers") or 0)
        if cur["t"] < since:
            continue
        if d < 0:
            lost -= d
            continue
        if d == 0:
            continue
        gained += d
        t1 = ts(cur["t"])
        t0 = t1 - timedelta(hours=window)
        if ts(prev["t"]) < t0:                                        # a gap longer than the window
            before = {e for t, ents in measured.items() if ts(t) <= ts(prev["t"]) for e in ents}
            if not before <= measured.get(cur["t"], set()):
                gaps += d
                continue
            t0 = ts(prev["t"])
        gains = {u: sum(max(0, reach_at(s, t1) - reach_at(s, t0)) for s in ents.values()) for u, ents in series.items()}
        total = sum(gains.values())
        if not total:
            unexplained += d
            continue
        for u, g in gains.items():
            if g:
                credit[u] = credit.get(u, 0) + d * g / total
    return {"credit": credit, "series": series, "gained": gained, "lost": lost, "unexplained": unexplained, "gaps": gaps}


def cmd_follows(a):
    """Follow conversion per Reel (DIAGNOSIS 2 Nov 09:45 and 4 Nov): see follow_credit. Falls (unfollows) are only
    totalled."""
    hist = [json.loads(line) for line in HISTORY.read_text().splitlines() if line.strip()]
    r = follow_credit(hist, a.window, a.since)
    credit, series = r["credit"], r["series"]
    entries = content_entries()
    print(f"follower rises {r['gained']}, falls {r['lost']}, unexplained (no Reel gaining reach) {r['unexplained']:g}"
          + (f", uncredited across a gap (older Reels not re-measured: run the full stats) {r['gaps']}" if r["gaps"] else "")
          + (f", since {a.since}" if a.since else ""))
    print(f"{'unit':6} {'name':12} {'reach':>6} {'follows':>8} {'per 1,000':>9}")
    for u in sorted(series, key=lambda u: -credit.get(u, 0)):
        reach = sum(s[-1][1] for s in series[u].values())
        c = credit.get(u, 0)
        if a.since and not c:
            continue
        name = (entries.get(u) or {}).get("name", "")
        two = " (+b)" if any(e.endswith("b") for e in series[u]) else ""
        print(f"{u:6} {(name + two)[:12]:12} {reach:6d} {c:8.2f} {1000 * c / reach if reach else 0:9.2f}")


def cmd_score(a):
    """Stranger-only scoreboard from content/stats_history.jsonl, read at about 48 h (docs/PLAN.md).

    Our own plays come first (the owner, the bot's checks): the last snapshot before reach passes 3 is
    taken as that baseline and subtracted. Pass lines: skip 60% or less, strangers watch at least 40% of the
    Reel, at least 1 share or save per 100 strangers reached."""
    import statistics
    import subprocess
    from datetime import datetime, timedelta
    log = json.loads(LOG.read_text()) if LOG.exists() else []
    hist = [json.loads(line) for line in (ROOT / "content" / "stats_history.jsonl").read_text().splitlines() if line.strip()]
    # after a month or more without a post, reach is lower for a while: the system has no recent data on who wants the
    # account's Reels and has to relearn (Mosseri, Mar 2026; DIAGNOSIS 1 Jan). No source says how long, so the first
    # RETURN_DAYS of posts after such a gap are their own group, "return", kept out of the format medians and the slot
    # and shape tables like late-seas; their median against the formats' shows how deep the dip was.
    RETURN_GAP, RETURN_DAYS = timedelta(days=30), timedelta(days=7)
    times = sorted(datetime.fromisoformat(x["at"]) for x in log if x.get("at"))
    returns = [t for prev, t in zip(times, times[1:]) if t - prev > RETURN_GAP]
    entries = content_entries()
    names = {e["id"] for e in json.loads((ROOT / "content" / "names.json").read_text())}   # name planets; the rest are places
    rows = []
    for x in log:
        if x["kind"] != "reel":
            continue
        snaps = sorted((h for h in hist if h.get("entry") == x["entry"] and h.get("kind") == "reel"), key=lambda h: h["age_h"])
        if not snaps:
            continue
        early = []                                            # our own plays: the snapshots before reach passes 3
        for h in snaps:
            if (h.get("reach") or 0) > 3:
                break
            early.append(h)
        base = early[-1] if early and early[-1] is not snaps[-1] else {}   # the last of them (nothing after it: no strangers yet)
        at48 = min(snaps, key=lambda h: abs(h["age_h"] - a.hours))
        g = lambda h, k: h.get(k) or 0
        reach = g(at48, "reach") - g(base, "reach")
        views = g(at48, "views") - g(base, "views")
        watch_total = g(at48, "ig_reels_avg_watch_time") * g(at48, "views") - g(base, "ig_reels_avg_watch_time") * g(base, "views")
        skips = g(at48, "reels_skip_rate") * g(at48, "views") - g(base, "reels_skip_rate") * g(base, "views")
        watch = watch_total / views / 1000 if views > 0 else None
        skip = skips / views if views > 0 else None
        mp4 = _find({"entry": x["entry"], "kind": "reel"})
        length = None
        if mp4 is not None and (mp4 / "reel.mp4").exists():
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4 / "reel.mp4")],
                               capture_output=True, text=True)
            length = float(r.stdout.strip() or 0) or None
        sends = g(at48, "shares") + g(at48, "saved")
        likes = g(at48, "likes") - g(base, "likes")
        near6 = [h for h in snaps if h["age_h"] <= 6.5]          # how fast the first showings came (the slot test)
        reach6 = (g(max(near6, key=lambda h: h["age_h"]), "reach") - g(base, "reach")) if near6 and max(h["age_h"] for h in near6) >= 5 else None
        fmt = x.get("format") or {"001": "postcard", "008": "postcard"}.get(x["entry"]) or reel_format(entries.get(x["entry"], {}))
        # a seasonal Reel posted after its post_by date (the outage sent Noel and June late) meets holiday traffic with
        # its joke past its moment, so its read is confounded: like the requests it is its own group, kept out of the
        # format medians and the slot and shape tables (ROUTINE step 1; DIAGNOSIS 27 Dec). The posted row keeps post_by.
        if x.get("post_by") and x["at"][:10] > x["post_by"]:
            fmt = "late-seas"
        elif any(t <= datetime.fromisoformat(x["at"]) < t + RETURN_DAYS for t in returns):
            fmt = "return"
        row = dict(entry=x["entry"], name=entries.get(x["entry"], {}).get("name", "?"), format=fmt, age=at48["age_h"],
                   hour=int(x["at"][11:13]), kind="name" if x["entry"] in names else "place", reach=reach, reach6=(max(reach6, 0) if reach6 is not None else None), views=views, skip=skip, watch=watch, length=length,
                   likes100=(100 * likes / reach if reach > 0 else None),
                   loops=(views / reach if reach > 0 else None),     # views per stranger: replays (a loop that works)
                   watched=(watch / length if watch is not None and length else None), per100=(100 * sends / reach if reach > 0 else None))
        # an average watch longer than the Reel means someone left it looping (one viewer can add an hour): cap it at
        # 100% and flag it, so one looper can't pass the watch line on everyone else's behalf
        row["looper"] = row["watched"] is not None and row["watched"] > 1.0
        if row["looper"]:
            row["watched"] = 1.0
        row["pass"] = (reach >= 20 and skip is not None and skip <= 60 and (row["watched"] or 0) >= 0.4 and (row["per100"] or 0) >= 1)
        rows.append(row)
    f = lambda v, fmt_: "-" if v is None else fmt_.format(v)
    print(f"{'entry':>5} {'name':<11} {'format':<9} {'kind':<5} {'utc':>3} {'age':>5} {'reach':>5} {'at6h':>4} {'skip%':>5} {'watch':>6} {'len':>5} {'watched':>7} "
          f"{'loops':>5} {'likes/100':>9} {'sends/100':>9}  pass")
    for r in rows:
        print(f"{r['entry']:>5} {r['name'][:11]:<11} {r['format']:<9} {r['kind']:<5} {r['hour']:>3} {r['age']:>5.1f} {r['reach']:>5} {f(r['reach6'], '{:.0f}'):>4} "
              f"{f(r['skip'], '{:.0f}'):>5} {f(r['watch'], '{:.1f}s'):>6} {f(r['length'], '{:.0f}s'):>5} {f(r['watched'], '{:.0%}') + ('*' if r['looper'] else ''):>7} "
              f"{f(r['loops'], '{:.2f}'):>5} {f(r['likes100'], '{:.1f}'):>9} {f(r['per100'], '{:.1f}'):>9}  "
              f"{'yes' if r['pass'] else ('too early' if r['age'] < a.hours - 6 else 'no')}")
    if any(r["looper"] for r in rows):
        print("  * average watch longer than the Reel: someone left it looping; capped at 100%")
    if any(r["format"] == "late-seas" for r in rows):
        print("  late-seas: a seasonal Reel posted after its post_by date, read against holiday traffic (confounded);"
              " kept out of the format medians and the slot and shape tables")
    if any(r["format"] == "return" for r in rows):
        print("  return: posted in the first 7 days after a month or more without a post, while the system relearns who"
              " the account is for (lower reach expected); kept out of the format medians and the slot and shape tables")
    print("\nby format (Reels at least 40 h old with reach 20+; medians):")
    for fmt in sorted({r["format"] for r in rows}):
        rs = [r for r in rows if r["format"] == fmt and r["age"] >= 40 and r["reach"] >= 20]
        med = lambda k: statistics.median([r[k] for r in rs if r[k] is not None]) if any(r[k] is not None for r in rs) else None
        print(f"  {fmt:<9} n={len(rs)}  reach {f(med('reach'), '{:.0f}')}  skip {f(med('skip'), '{:.0f}%')}  "
              f"watched {f(med('watched'), '{:.0%}')}  loops {f(med('loops'), '{:.2f}')}  likes/100 {f(med('likes100'), '{:.1f}')}  sends/100 {f(med('per100'), '{:.1f}')}")
    # the posting hour decides when the strangers come (a 22:00 post meets them at 00-05 UTC, a 14:00 post at 05-09 the next
    # morning), so it can stand in for a format: compare the spoken shorts by slot as well
    print("\nspoken shorts (B/C/E) by posting slot (at least 40 h old, reach 20+; medians):")
    for name, hours in (("afternoon (12-19 UTC)", range(12, 20)), ("night (20-03 UTC)", (20, 21, 22, 23, 0, 1, 2, 3))):
        rs = [r for r in rows if r["format"] in ("short-B", "short-C", "short-E") and r["hour"] in hours and r["age"] >= 40 and r["reach"] >= 20]
        med = lambda k: statistics.median([r[k] for r in rs if r[k] is not None]) if any(r[k] is not None for r in rs) else None
        print(f"  {name:<21} n={len(rs)}  skip {f(med('skip'), '{:.0f}%')}  watched {f(med('watched'), '{:.0%}')}  "
              f"likes/100 {f(med('likes100'), '{:.1f}')}  ({', '.join(r['name'] for r in rs)})")
    # shape x slot (13 Dec): the queue put every three-beat Reel at 14:00 and every two-beat one at 20:00 for 24 days
    # after the return, so a 14:00-vs-20:00 difference there is slot, shape and batch at once. Only the off-diagonal
    # cells (three beats at 20:00, two beats at 14:00) separate slot from shape; breakouts are reach 300+ at the read
    print("\nspoken shorts since 1 Nov by shape and slot (at least 40 h old; median reach, breakouts past 300):")
    print("  three beats at one slot against two beats at the other mixes slot, shape and batch; read the off-diagonal cells")
    slot_of = lambda h: "14:00" if 12 <= h <= 17 else "20:00" if 18 <= h <= 21 else "22:00" if h >= 22 or h <= 3 else "other"

    def shape_of(r):
        if r["entry"].endswith("b"):
            return "part two"
        return "three beats" if len((entries.get(r["entry"], {}).get("short") or {}).get("beats") or []) >= 3 else "two beats"
    since = {x["entry"] for x in log if x["kind"] == "reel" and x["at"][:10] >= "2026-11-01"}
    for shape in ("three beats", "two beats", "part two"):
        cells = []
        for slot in ("14:00", "20:00"):
            rs = [r for r in rows if r["entry"] in since and r["format"] in ("short-B", "short-C", "short-E")
                  and r["age"] >= 40 and shape_of(r) == shape and slot_of(r["hour"]) == slot]
            mr = statistics.median([r["reach"] for r in rs]) if rs else None
            cells.append(f"{slot} n={len(rs)} reach {f(mr, '{:.0f}')} breakouts {sum(r['reach'] >= 300 for r in rs)}"
                         + (f" ({', '.join(r['name'] for r in rs)})" if rs else ""))
        print(f"  {shape:<11} " + "   |   ".join(cells))
    # and by version x planet kind (name planets vs places), with the first pool's skip for Reels under 40 h
    print("\nspoken shorts by version and kind (skip %, every Reel with reach 20+; * = under 40 h):")
    for v in ("short-B", "short-C", "short-E"):
        cells = []
        for k in ("name", "place"):
            rs = [r for r in rows if r["format"] == v and r["kind"] == k and r["reach"] >= 20 and r["skip"] is not None]
            cells.append(f"{k} " + (", ".join(f"{r['name']} {r['skip']:.0f}{'*' if r['age'] < 40 else ''}" for r in rs) or "-"))
        print(f"  {v:<8} " + "   |   ".join(cells))


def _prepare_job(job):
    e, folder, need_reel, process = job
    spec, seed = Spec(**e["spec"]), seed_from(e["name"])
    if process:
        from .reel import render_process
        render_process(spec, seed, e, Path(folder))
        return f"{e['id']} process Reel"
    make(e, spec, seed, Path(folder), reel=need_reel)
    return f"{e['id']} {'Reel and slides' if need_reel else 'slides'}"


def cmd_prepare(a):
    """Render whatever is due in the next --days days (or, with --all, everything not yet posted)
    that is missing or stale. One job per planet folder, so --jobs can render several at once."""
    from datetime import date
    schedule = json.loads(SCHEDULE.read_text())
    log = json.loads(LOG.read_text()) if LOG.exists() else []
    done = {(x["entry"], x["kind"]) for x in log}
    today = (date.today() - date.fromisoformat(LAUNCH_DAY)).days + 1
    entries = content_entries()
    groups = {}
    for f in CONTENT_FILES:
        path = ROOT / "content" / f
        if path.exists():
            groups.update({e["id"]: _group(f) for e in json.loads(path.read_text())})
    jobs = {}
    for item in schedule:
        if (item["entry"], item["kind"]) in done or item.get("hold") or (not a.all and item["day"] > today + a.days):
            continue
        problem = check_item(item, _find(item), entries)
        if not problem:
            continue
        e = entries.get(item["entry"])
        if e is None:
            print(f"cannot prepare {item['entry']}: not in content files")
            continue
        print(f"preparing {item['entry']} {item['kind']} (day {item['day']}): {problem}", flush=True)
        if item["kind"] == "process":
            dest = OUT / "process" / f"{e['id']}-{slug(e['name'])}.mp4"
            jobs[str(dest)] = (e, str(dest), False, True)
            continue
        folder = str(OUT / groups[e["id"]] / f"{e['id']}-{slug(e['name'])}")
        prev = jobs.get(folder)
        jobs[folder] = (e, folder, item["kind"] == "reel" or bool(prev and prev[2]), False)
    if a.jobs > 1 and len(jobs) > 1:
        with ProcessPoolExecutor(a.jobs) as pool:
            for line in pool.map(_prepare_job, jobs.values()):
                print("done:", line, flush=True)
    else:
        for job in jobs.values():
            print("done:", _prepare_job(job), flush=True)
    print("prepared")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="atlas", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("launch", help="render the launch batch")
    s.add_argument("--only")
    s.add_argument("--no-reels", action="store_true")
    s.add_argument("--jobs", type=int, default=1)
    s.add_argument("--file", help="another entries file, e.g. content/halloween.json")
    s.add_argument("--dest", help="folder under output/ (default: launch, or the file's name)")
    s.set_defaults(fn=cmd_launch)
    s = sub.add_parser("planet", help="chart the planet for any name (comment requests)")
    s.add_argument("name")
    s.add_argument("--by", help="who asked, e.g. @handle")
    s.add_argument("--number")
    s.add_argument("--no-reel", action="store_true")
    s.set_defaults(fn=cmd_planet)
    s = sub.add_parser("grid", help="preview the profile grid")
    s.set_defaults(fn=cmd_grid)
    s = sub.add_parser("process", help="'how it's made' Reel for an entry id or a name")
    s.add_argument("target")
    s.set_defaults(fn=cmd_process)
    s = sub.add_parser("tapstop", help="'Tap to stop' Reel across every planet")
    s.add_argument("--beat", type=float, default=0.27, help="seconds per planet")
    s.set_defaults(fn=cmd_tapstop)
    s = sub.add_parser("avatar", help="render the profile picture")
    s.add_argument("--seed", default="Atlas of Elsewhere")
    s.set_defaults(fn=cmd_avatar)
    s = sub.add_parser("publish", help="publish one folder via the Graph API")
    s.add_argument("folder")
    s.add_argument("--kind", choices=["carousel", "reel"], required=True)
    s.add_argument("--base-url", required=True, help="public URL that serves the output/ directory")
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_publish)
    s = sub.add_parser("next", help="publish what is due in content/schedule.json")
    s.add_argument("--base-url", required=True)
    s.add_argument("--max", type=int, default=3)
    s.add_argument("--asap", action="store_true", help="ignore the days: post the next ready item once --gap-hours have passed")
    s.add_argument("--gap-hours", type=float, default=2.5)
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_next)
    s = sub.add_parser("prepare", help="render what is due soon and not ready yet")
    s.add_argument("--days", type=int, default=1, help="look this many days ahead of today")
    s.add_argument("--all", action="store_true", help="everything not yet posted")
    s.add_argument("--jobs", type=int, default=1)
    s.set_defaults(fn=cmd_prepare)
    s = sub.add_parser("stats", help="reach, views, watch time, likes, shares and saves for every post")
    s.add_argument("--recent", type=float, default=0, help="only posts younger than this many hours (a light hourly check)")
    s.set_defaults(fn=cmd_stats)
    s = sub.add_parser("score", help="stranger-only scoreboard at about 48 h, by format version (no API calls)")
    s.add_argument("--hours", type=float, default=48)
    s.set_defaults(fn=cmd_score)
    s = sub.add_parser("follows", help="credit each follower rise to Reels by their reach gain over the previous 6 h (no API calls)")
    s.add_argument("--since", default="", help="only rises after this ISO time, e.g. 2026-11-05")
    s.add_argument("--window", type=float, default=6, help="hours of reach gain that earn credit")
    s.set_defaults(fn=cmd_follows)
    s = sub.add_parser("token", help="check the access token; --refresh extends it about 60 days and records the expiry")
    s.add_argument("--refresh", action="store_true")
    s.set_defaults(fn=cmd_token)
    s = sub.add_parser("inbox", help="collect name requests from recent comments (Graph API)")
    s.add_argument("--limit", type=int, default=10, help="how many recent posts to scan")
    s.add_argument("--chart", action="store_true", help="also render planets for new requests")
    s.add_argument("--no-reel", action="store_true")
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_inbox)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
