# Diagnosis log

Newest first. Each entry gives the symptom (numbers), the hypotheses, the evidence for and against, what was changed, and how we'll know it worked.

## 2027-01-02 daily review (12:07 UTC): day forty-six without the token; every ask went out in an hour the owner has never been seen in

- **Numbers:** about 1102 h since Lull (17 Nov 14:11 UTC), the last post; 91 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (1 Jan 13:07 to today's 12:07). Forms: 46, the latest 1 Jan 12:26, none declined (`tools/token_asks.py`). Pushes: 27 (6 Dec-1 Jan). No owner message since 27 Dec 17:24.
- **Owner scan** (`python3 tools/owner_scan.py 2027-01-01T12:26`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 interrupt marker (1 Jan 13:07:38.302, 9 ms before that hour's task notification: the trigger closed the form), 1 skill load and 1 workflow reference. 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk. Each time the pull worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean (3c7db88).
- **Guard:** unchanged: "SKIP 034 ... retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038; oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 45 days. Lode, Eve, Noel and Crumb retired, never posted. June (098) takes today's 20:00 (swap with Thaw, 076, which goes to 22 Jan 14:00), in season until 6 Jan. Re-render 018 and 046 (teasers re-dated to Monday and Saturday); pointer comments 018 to 4 Jan 20:10, 046 to 9 Jan 20:10.
- **Sweep:** as yesterday's: June holds the first slot to 6 Jan 19:07 (45-49 days; no re-render on 49), then Thaw with 018 and 046 to re-render. June's last check 6 Jan 19:07, the owner's deadline 6 Jan 13:00.
- **Question:** the queue, the shift and the handover are rehearsed (30 Nov, 19 Dec) and hold. The only blocker is the token, and the only lever on it is the daily ask. 27 pushes and 46 forms have drawn one reply. Is the ask reaching the owner at a time they can act on it?
- **Finding:** the pushes on record went out at 12:11-12:32 UTC (once 14:07, 9 Dec), and every form in the ledger since 18 Dec at 12:11-12:32 but two (27 Dec 17:25 and 18:08, right after the owner's message); each closed at the next hourly trigger. The owner has never been seen then. Every owner message on record came between 17:24 and about 23:15 UTC:
  - 18 Oct about 18:00: the project started (first commit 17:59).
  - 19 Oct about 22:15-23:15: "okay, i commented all 15 posts!" between the 22:12 and 22:32 commits ("Owner finished all 15 comments"), then "you are the creator here" before the 23:18 commit that wrote it into the operating principles.
  - 4 Nov about 23:00: "I hit my usage limit ... it has reset now" (the 23:09 commit dates the outage's end to 23:00).
  - 27 Dec 17:24: "hwo do i get the token" (transcript; the only owner message since 16 Nov).
  Four days is thin, but they agree, and none falls in 00:00-17:00 UTC. 17:00-23:00 UTC is evening in Europe and daytime in the Americas; it rules out East and South Asia, where it is the small hours. 12:10 UTC is 04:10 in California and 07:10 in New York. A push read hours later can still be acted on by the settings route, but the form, the easiest route, was always closed by then.
- **Change:** ROUTINE step 1: the push, the owner's line and the form move from the 12:07 review to the **ask run**, the first hourly run after 17:00 UTC (17:07); the form then stays open to 18:07, over the most recent owner time (17:24) and the hour after it. The review stays at 12:07 (checks, entry, change, commit); it no longer pushes. The last-day deadline rule now reads "19:00 UTC at the latest" for the 17:07 push. Step 6 and step 8 point to the ask run. Today's push and form go at 17:07.
- **Evidence:** commit times from the full history (1160 commits via the GitHub API), the 27 Dec transcript entry, the push times logged in DIAGNOSIS and the 17 timed forms in content/token_asks.json (the 29 before 18 Dec carry no times). The 27 Dec forms are the one time a form met the owner: they had just asked how to make the token, and the forms stayed open 17:25-19:07 without an answer. So timing alone didn't suffice that day; making the token at Meta is the harder step, which the push's Meta path addresses.
- **Left as is:** one ask a day, not several: a form every hour would nag, and the push already names the route that works at any hour (Network secrets). The 27 Dec case shows the form's hour is short for someone who still has to make the token at Meta, which is why the push keeps naming both places.
- **How we'll know:** a secret or an owner message in the 17:00-24:00 UTC window in the next days. If 6 Jan passes with none, the timing wasn't the blocker either, and the 7 Jan review says so.
- **Push:** sent at the 17:07 ask run, about 17:09 UTC ("Mobile push requested"; 28 since 6 Dec, the first at the new hour), with the owner's line in the same message: "Atlas: save the token by 6 Jan 13:00 UTC (June): developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) > Generate token; env menu > Network secrets" (186 characters). The form went out at 17:08, after the commit (453e921), last and alone. It closed unanswered when the 18:07 trigger arrived (`tools/token_asks.py --since 2027-01-02 --record`: 47 forms, none declined; marker 18:07:35.714, 6 ms before the task notification, so the trigger, not the owner). No secret at 18:07 (get_environment). One day at the new hour says nothing yet; June still needs one by 6 Jan 13:00.

## 2027-01-01 daily review (12:07 UTC): day forty-five without the token; the first week back will read low, and nothing would have said why

- **Numbers:** about 1078 h since Lull (17 Nov 14:11 UTC), the last post; 89 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (31 Dec 13:07 to today's 12:07). Forms: 45, the latest 31 Dec 12:11, none declined (`tools/token_asks.py`). Pushes: 26 (6-31 Dec). No owner message since 27 Dec 17:24.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-31T12:11`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 interrupt marker (31 Dec 13:07:42.493, 9 ms before that hour's task notification: the trigger closed the form), 1 skill load and 1 workflow reference. 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk. Each time the pull worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean (7e97248 from 20:07).
- **Guard:** unchanged: "SKIP 034 ... retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038; oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 44 days. Lode, Eve, Noel and Crumb (034, 045, 096, 102) retired, never posted. June (098) takes today's 20:00 (swap with Thaw, 076), in season until 6 Jan. Re-render 018 and 046 (teasers re-dated to Sunday and Friday). The year change broke nothing (guard and shift re-run at 00:07).
- **Sweep:** June holds the first slot until 6 Jan 19:07 (44-49 days), then Thaw. 018 and 046 need a re-render on every return except 5 Jan 20:07 to 6 Jan 19:07. June's last check is 6 Jan 19:07; the owner's deadline is 6 Jan 13:00.
- **Question:** the handover has every mechanical step covered. What it lacks is any view of what a seven-week silence does to the first Reels back, and whether the queue's first week is the right one to come back with (June is a Christmas Reel, first in January).
- **Method:** a read-only workflow (atlas-return-first-week, 3 agents): a web researcher (official Instagram/Mosseri statements first, then measured studies, lore marked), a reader of the first 12 shifted slots plus June against our own breakout evidence, and a skeptic told to refute three options (retire June now; lead with the strongest ordinary Reel; leave the queue) and to weigh each against "Keep it lean". Summary in RESEARCH.md, "Returning after a break".
- **Findings:**
  - Mosseri (Story Q&A, 29 Mar 2026, secondhand; podcast clip, Apr 2025): a month or two away does lower reach on return, because the system has no recent data on who wants the account's posts; keep posting and it relearns "fairly quickly". No size, no duration. Each Reel is still ranked on its own, and no source treats the first Reel back differently. Measured data is thin and points both ways (Agorapulse 2020: dormant accounts came back 11-22% higher; Buffer 2025: empty weeks grow below baseline).
  - Nothing supports leading with the strongest piece or a "we're back" post. A steady 2 a day with no catch-up fits everything official.
  - Christmas interest collapses within two days of 25 Dec (worldwide "christmas" searches at about 5% of peak on 2-6 Jan). But that measures interest in Christmas itself. June only says "June came out on Christmas Eve" (beat 2, past tense: how long she was in the shower) and "since Boxing Day" (epilogue); the hook, dedication, end line, caption and frames never mention it. It reads as "she's only just come out". The reader rated it the strongest first Reel of the 13 (three beats at 20:00, sibling relationship plus a complaint everyone knows, nothing to re-render, no chain or teaser); Molly (083) and Petal (079) were next at 7.
  - The skeptic refuted retiring June (irreversible, loses a checked Reel, adds a fifth empty slot) and refuted leading with Molly (no evidence the first slot matters, a hand swap at the most fragile step of the handover, and a day-dependent rule to protect June). It upheld leaving the queue as it is, and the current tool already retires June by itself from 6 Jan 20:07.
  - **The gap:** `atlas score` would put the first week back, read low for a reason that isn't the Reels, straight into the short-E medians and the slot and shape tables, in exactly the week the daily review judges formats. After seven weeks of silence, a dip there would look like the format failing.
- **Change:**
  - `python -m atlas score` now lists Reels posted in the first 7 days after a gap of 30+ days as format `return`, out of the format medians and the slot and shape tables (like `late-seas`, which keeps precedence), with a footnote. The `return` median against the pre-outage format medians will measure the dip Mosseri describes, which no source has sized.
  - ROUTINE (step 1, next to late-seas): no format, shape or slot decision on `return` reads; at the first review after the window, log how deep the dip was, and lengthen RETURN_DAYS if the Reels just after it still read low.
  - RESEARCH.md: a new section, "Returning after a break", with each finding graded and sourced.
  - The queue is left as it is.
- **Evidence:** `python -m atlas score` on the real history prints exactly the same before and after (no gap in it is longer than 30 days; the 2-5 Nov outage was 58 h, and its floor didn't dip: median 128 before, 132 after). A new test, `test_score_keeps_the_first_week_back_apart`, scores six fake Reels: a 3-day gap changes nothing; after a 36-day gap the Reels on day 0 and day 6 read `return`; one on day 7 reads short-E again; a late seasonal Reel inside the window stays `late-seas`; the medians, the footnote and both tables come out as expected. Four mutants each fail it (the 30-day threshold dropped, the 7-day window dropped, late-seas precedence dropped, the footnote dropped). The whole suite passes. The workflow was justified under "Keep it lean": it decided what posts first at the handover.
- **Left as is:** the four empty slots the retired Christmas Reels leave after the shift (15 Jan 20:00, 19 Jan 14:00, 25 Jan 14:00, 27 Jan 20:00). No Reel is lost: the queue keeps its length and only those half-days go without a post. Closing them means moving every later row, with its chains and comments, for two days' head start. The first new batch after the handover can take them instead.
- **How we'll know:** at the first review after a return, `atlas score` shows a `return` group, and its median against short-E's pre-outage 141 sizes the dip. If the token comes by 6 Jan 13:00, June posts first; after that, Thaw.
- **Push:** sent about 12:26 UTC, with the owner's line in the same message ("Mobile push requested"; 27 since 6 Dec): "Atlas: save the token by 6 Jan 13:00 UTC (June): developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) > Generate token; env menu > Network secrets" (186 characters: June's deadline, more than an hour away, the exact tab and the save route). The form goes out after this commit, last and alone.
- **Form:** went out at 12:26, after the commits (d60eba9, a2ea62e), and was closed unanswered by the 13:07 trigger (46 forms, none declined): marker at 13:07:38.302, 9 ms before that hour's task notification. No secret at 13:07 (get_environment), so June still needs one by 6 Jan 13:00.

## 2026-12-31 daily review (12:07 UTC): day forty-four without the token; Noel's last day, and yesterday's entry got today's push deadline wrong

- **Numbers:** about 1054 h since Lull (17 Nov 14:11 UTC), the last post; 87 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (30 Dec 13:07 to today's 12:07). Forms: 44 in all, the latest 30 Dec 12:27, none declined (`tools/token_asks.py`). Pushes: 25 (6-30 Dec). No owner message since 27 Dec 17:24.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-30T12:27`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices and 1 interrupt marker (30 Dec 13:07:35.304, 8 ms before that hour's task notification: the trigger closed the form). 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 81629c9.
- **Guard:** unchanged: "SKIP 034 reel: out of season (post by 2026-12-23); retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 43 days. Lode (034), Eve (045) and Crumb (102) retired. Noel (096) at 31 Dec 20:00 (swap with Thaw, 076), its last day in season; June (098) at 1 Jan 14:00 (swap with 083). Re-render 018 and 046 (teasers re-dated to Saturday and Thursday; 018 posts 1 Jan 20:00, so its re-render is due by 1 Jan 14:00).
- **Sweep:** Noel holds the first slot until 19:07 today (43 days), June from 20:07 today to 6 Jan 19:07 (44-49 days), then Thaw. 018 and 046 need a re-render on every return before 5 Jan 20:07. Noel's last check is 19:07 today; June's is 6 Jan 19:07 (deadline 13:00). No re-render under 6 h.
- **Finding:** yesterday's entry said today's push would name "Noel's 31 Dec 13:00, then less than a day away but still more than an hour". It isn't: the review ran at 12:07, so 13:00 was 53 minutes off when the push went out. ROUTINE already covers this case: under an hour away, the push names the Reel's last check, as the hour before it, "at the latest", with the next Reel's deadline (the 26 Dec push did the same for Lode). The rule was right; my prediction was wrong. It always lands this way on a seasonal Reel's last day: the deadline is 13:00 and the review's push goes out after 12:07. Had the push said 13:00, a reader at 13:30 would have taken Noel for lost while it could still post at 20:00.
- **Change:**
  - Today's push and the owner's line name 19:00 UTC today "at the latest" for Noel, with June's 6 Jan 13:00 after it.
  - ROUTINE's deadline rule now says this always happens on a seasonal Reel's last day, so the day before, expect "19:00 at the latest", not the 13:00 deadline. June's last day, 6 Jan, is the next and final one.
  - OWNER_TODO's Urgent line names 19:00 today and says Noel retires after tonight's 19:07 check.
- **Evidence:** the sweep prints Noel's last check as 2026-12-31T19:07Z and its owner's deadline as 13:00; the push went out at 12:11 (below). The 26 Dec entry records the same case for Lode ("Lode's 13:00 deadline was under an hour away, so it names Lode's last check (19:07) as 19:00 at the latest"). No code and no workflow: this changes no posting path (ROUTINE "Keep it lean").
- **Left as is:** the 6 h margin. A secret saved at 18:59 is seen by the 19:07 run, which then has 53 minutes for the Handover (auth mode, `atlas token`, full stats, the shift `--apply`, commit and push) before Noel's 20:00 slot. 018's re-render isn't due until 1 Jan 14:00.
- **How we'll know:** a secret by 19:00 and Noel posts at 20:00 tonight. If none comes, the 20:07 run's dry run shows Noel retired and June first, and tomorrow's push names June's 6 Jan 13:00, more than an hour away until the 6 Jan review.
- **Push:** sent about 12:11 UTC, with the owner's line in the same message ("Mobile push requested"; 26 since 6 Dec): "Atlas, 19:00 UTC today latest (Noel; June 6 Jan 13:00): developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) > Generate token; env menu > Network secrets" (193 characters: the last check, June's deadline, the exact tab and the save route; "at the latest" became "latest" and the host stayed in the owner's line to fit). The form went out at 12:11, after the commits (196f52d, 280532f, bc39dca), last and alone. It closed unanswered when the next trigger arrived (token_asks --record at 13:07: 45 forms, none declined): marker at 13:07:42.493, 9 ms before that hour's task notification, so the trigger closed it, not the owner. No owner candidates. No secret at 13:07, so Noel still needs one by 19:00.
- **20:07 check:** no secret came by Noel's last check (19:07), so Noel (096) has retired: the dry run now reads 44 days, "096 must post by 2026-12-23 ... retired (held, out of season), its slot stays empty", and June (098) takes 1 Jan 20:00 (swap with Thaw, 076); re-render 018 and 046 (teasers re-dated to Sunday and Friday). That matches the sweep. OWNER_TODO's Urgent line now names only June's 6 Jan 13:00. Four of the five Christmas Reels have now retired unposted. Their own slots stay empty at the handover (19 Jan 14:00 for Noel); weigh that at the 1 Jan review.

## 2026-12-30 daily review (12:07 UTC): day forty-three without the token; Meta's API checks out for the handover, but a post can go up without its caption and the code wouldn't notice

- **Numbers:** about 1030 h since Lull (17 Nov 14:11 UTC), the last post; 85 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (29 Dec 13:07 to today's 12:07). Forms: 43 in all, the latest 29 Dec 12:14, none declined (`tools/token_asks.py`). Pushes: 24 (6-29 Dec). No owner message since 27 Dec 17:24.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-29T12:14`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 interrupt marker (29 Dec 13:07:39.694, 8 ms before that hour's task notification: the trigger closed the form), and 1 skill load with its workflow reference (delivered with the 13:07 trigger, in yesterday's entry). 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 44b9b23.
- **Guard:** unchanged: "SKIP 034 reel: out of season (post by 2026-12-23); retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 42 days. Lode (034), Eve (045) and Crumb (102) retired. Noel (096) at 30 Dec 20:00 (swap with Thaw, 076) and June (098) at 31 Dec 14:00 (swap with 083), both late and in season. At 42 days no teaser needs a re-render (018 posts 31 Dec 20:00, 046 posts 5 Jan 20:00; their pointer comments move to 1 Jan and 6 Jan 20:10).
- **Sweep:** Noel holds the first slot from 13:07 to 31 Dec 19:07 (42-43 days), June from 31 Dec 20:07 to 6 Jan 19:07 (44-49 days), then Thaw. A return before 19:07 today needs no re-render; from 20:07 on, 018 and 046 need one again. Last checks and owner deadlines unchanged: Noel 31 Dec 19:07 (13:00), June 6 Jan 19:07 (13:00). No re-render under 6 h.
- **Question:** the handover is the first Graph call in six weeks, and the code was written against Meta's docs of October. Would any call fail, or quietly read wrong, once a token arrives? A 190 or a 100 at the first post would cost a slot that Noel can't spare (31 Dec is its last day in season).
- **Method:** a workflow of four read-only readers, one each for the version lifecycle, insights metrics, publishing and comments, and the Instagram Platform changelog, each given our exact calls. One skeptic then re-opened every source to refute them. 127 findings: 126 confirmed, 1 refuted. None of the readers called the API.
- **Finding, nothing breaks:**
  - v23.0, which every call pins, is "available until" 8 Oct 2027 (Graph API changelog's version table, checked on three copies); a call to a retired version is "defaulted to the next oldest, usable version" (versioning guide), not refused.
  - Every metric we ask for is current with Instagram Login: reach, views, likes, comments, shares, saved, ig_reels_avg_watch_time and reels_skip_rate (media insights reference); profile_views, reach and accounts_engaged as day/total_value (user insights reference). The deprecated ones (impressions, plays, video_views, time-series profile_views) aren't in our calls.
  - share_to_feed, cover_url and audio_name are documented and not Facebook-Login-only; the Reels video limits (H264, 23-60 fps, at most 300 MB) fit our files. The changelog announces nothing due between today and 1 Mar 2027, and the refresh call (ig_refresh_token, 60 days) is unchanged.
- **Finding, the gap:** media_publish's reference now has a "Sample Response with a partial success": `{"id": "...", "config_issue": "CAPTION_NOT_ATTACHED"}`, meaning "the media published without its caption". It says "The publish itself succeeded and the media ID is valid" and to "treat them as a signal to reconcile rather than as an error"; both fields are "Omitted when there is nothing to report". Our `_publish` read only `id`. The caption's first line carries the name offer (5 Nov), so a Reel that lost it would read as fewer requests per 1,000 reached, and the experiment would score the format for it with no one knowing why.
- **Change:**
  - `Publisher._publish` keeps media_publish's whole reply and records `config_issue` or `caption_add_on_attachment_status` in `publish_issue`.
  - `atlas next` prints "PUBLISH WARNING" and logs `publish_issue` on that post's row in published.json. On a dropped caption it posts the caption as a comment on our own post and prints "CAPTION NOT ATTACHED ... tell the owner".
  - ROUTINE step 4 says what to do with either line.
- **Evidence:** a new test, `test_dropped_caption_goes_up_as_a_comment`, publishes twice through a fake API. A normal reply makes three calls and no comment; a reply with `config_issue` returns the issue and ends with POST /9/comments carrying the caption. Three mutants each fail it: the reply's fields ignored, the comment skipped, and the issue not returned. The whole suite passes. A dry-run `atlas publish` of a real Reel folder prints the same three calls as before. The reference page shows graph.facebook.com only and doesn't say whether graph.instagram.com sends these fields, so the change costs nothing if it never does.
- **Left as is:**
  - The skeptic's one refutation: the IG Media reference marks `caption` "Available for Instagram API with Facebook Login only", while the 30 Jul 2026 changelog says `caption` is "returned as normal" on graph.instagram.com. `atlas inbox` reads it, and did so every run up to 17 Nov, after that changelog, so it stays. If the first inbox after the handover fails on it, drop the field there.
  - Meta's pages disagree on the publishing limit (100 or 50 posts per 24 h). We post 2.
- **How we'll know:** at the handover, `atlas token` and the first `atlas stats` pass with no 100 errors, and the first post's row in published.json has no `publish_issue`. If one ever appears, its Reel is read with that in mind. Tomorrow's push names Noel's 31 Dec 13:00, then less than a day away but still more than an hour.
- **Push:** sent about 12:27 UTC, with the owner's line in the same message ("Mobile push requested"; 25 since 6 Dec): "Atlas: developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) > Generate token. Save by 31 Dec 13:00 UTC: env menu > Edit > Network secrets, graph.instagram.com" (198 characters, the same as yesterday's: it already carries the exact tab, the deadline and the save route). The owner's line adds June's 6 Jan 13:00 and the caption fix. The form went out at 12:27, after the commits (9e61a5d, 0417731), last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-30 --record` at 13:07: 44 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:35.304) as 8 ms before the trigger's notification: the trigger, not the owner. No owner candidates. No secret at 13:07.

## 2026-12-29 daily review (12:07 UTC): day forty-two without the token; the token steps didn't use Meta's exact tab name, and a second tab beside it makes a token that can't work here

- **Numbers:** about 1006 h since Lull (17 Nov 14:11 UTC), the last post; 83 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (28 Dec 13:07 to today's 12:07). Forms: 42 in all, the latest 28 Dec 12:11, none declined (`tools/token_asks.py`). Pushes: 23 (6-28 Dec). No owner message since 27 Dec 17:24.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-28T12:11`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices and 1 interrupt marker (28 Dec 13:07:33.198, 8 ms before that hour's task notification: the trigger closed the form). 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at da6af3a.
- **Guard:** unchanged: "SKIP 034 reel: out of season (post by 2026-12-23); retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 41 days. Lode (034), Eve (045) and Crumb (102) retired. Noel (096) at 29 Dec 20:00 (swap with Thaw, 076) and June (098) at 30 Dec 14:00 (swap with 083), both late and in season. Re-render 018 and 046 (teasers re-dated to Thursday and Tuesday; 018 posts 30 Dec 20:00, so its re-render is due by 30 Dec 14:00).
- **Sweep:** Noel holds the first slot from 13:07 to 31 Dec 19:07 (41-43 days), June from 31 Dec 20:07 to 6 Jan 19:07 (44-49 days), then Thaw. A return between 29 Dec 20:07 and 30 Dec 19:07 (42 days) needs no re-render. Last checks and owner deadlines unchanged: Noel 31 Dec 19:07 (13:00), June 6 Jan 19:07 (13:00). No re-render under 6 h.
- **Finding:** yesterday's push said "Instagram API setup" and OWNER_TODO said "Instagram → API setup with Instagram login", both from PUBLISHING.md's October wording. Today I read Meta's current pages: the Instagram Login get-started page, its migration guide and the Unified Login get-started page.
  - The tab is "API setup with Instagram business login" (get-started: "click Instagram > API setup with Instagram business login in the left side menu. Click Generate token next to the Instagram account you want to access"). Tokens from the App Dashboard "are long-lived and are valid for 60 days".
  - Meta has added the Instagram API with Unified Login. Its tab, "API setup with Unified login", sits on the same Use cases → Manage messaging & content on Instagram → Customize page that OWNER_TODO gave as the newer-dashboard route. It too has a "Generate access tokens" step with a "Generate token" button. But its token is a "Business Integration System User Access Token" for graph.facebook.com, and the tab appears only for apps owned by a business portfolio. Sent to graph.instagram.com, where this code calls, such a token would most likely fail /me with 190. The Handover would read that as a bad token and ask again, with no hint why.
  - The migration guide says "Newly created apps can't set up the Instagram API with Instagram Login", and "Your existing integrations will continue to work. There is no end date yet." Atlas had a working Instagram Login token from about 18 Oct, so its setup exists. An owner who made a new app to start fresh would find no such tab.
- **Change:**
  - OWNER_TODO's steps name the exact tab on both routes. They say to skip API setup with Unified login, and to open the existing Atlas app rather than make a new one.
  - PUBLISHING step 2 says the same and quotes the guide.
  - ROUTINE's push rule carries the exact tab with "(not Unified)", and so does today's push. The Handover's 190 branch now says the re-ask names the tab.
- **Evidence:** the three pages, quoted above, read through a web-fetch agent (all three .md pages returned 200).
  - The pages give no token prefixes, so the steps keep only "starts with IGAA", our own token's format. A line saying Unified tokens start with EAA was drafted and dropped as unverified.
  - The migration guide lists "POST graph.instagram.com/{ig-user-id}/media" as the current publish call. It says Unified Login is needed for new features, not that Instagram Login stops. The publishing and insights reference pages weren't read.
  - No code and no workflow: this changes no posting path (ROUTINE "Keep it lean").
- **Left as is:**
  - No prefix check in `atlas token`. With the token as a network secret (the preferred route) the code never sees it, and /me's 190 already stops a wrong token. The Handover's re-ask now says which tab.
  - Unified Login isn't worth building for. It needs a business portfolio, a different host and a different token type, and the Instagram Login setup has no end date.
- **Push:** sent about 12:12 UTC, with the owner's line in the same message ("Mobile push requested"; 24 since 6 Dec): "Atlas: developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) > Generate token. Save by 31 Dec 13:00 UTC: env menu > Edit > Network secrets, graph.instagram.com" (198 characters; the exact tab name cost the "no token yet" opener, which the owner's line carries). Noel's deadline is more than an hour away, so it names that one; the owner's line adds June's 6 Jan 13:00. The form went out at 12:14, after the commits (ec378f2, b2b5a6a), last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-29 --record` at 13:07: 43 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:39.694) as 8 ms before the trigger's notification: the trigger, not the owner. It also counted a skill load with its workflow reference, delivered with the 13:07 trigger. No owner candidates. No secret at 13:07.
- **How we'll know:** a network secret that passes /me ("token OK") the first time. If it gives 190, the re-ask names the tab. Tomorrow's push names Noel's 31 Dec 13:00 again: still more than an hour away at tomorrow's 12:07.

## 2026-12-28 daily review (12:07 UTC): day forty-one without the token; the pushes said where to save the token but never where to make one

- **Numbers:** about 982 h since Lull (17 Nov 14:11 UTC), the last post; 81 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). 24 hourly triggers since the last review (27 Dec 13:07 to today's 12:07). Forms: 41 in all, the latest 27 Dec 18:08, none declined (`tools/token_asks.py`). Pushes: 22 (6-27 Dec). One owner message since the last review, yesterday's 17:24 question (in yesterday's entry); nothing since.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-27T18:08`): 19 GitHub notices, 18 task notifications, 2 worker-restart notices, 1 compaction summary and 1 interrupt marker (27 Dec 19:07:34.675, 8 ms before that hour's task notification: the trigger closed the form). 18 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at b197872.
- **Guard:** the dry run prints "SKIP 034 reel: out of season (post by 2026-12-23); retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 40 days. Lode (034), Eve (045) and Crumb (102) retired. Noel (096) at 28 Dec 20:00 (swap with Thaw, 076) and June (098) at 29 Dec 14:00 (swap with 083), both late and in season. Today's 14:00 stays open: Noel can still post in season, so the open-slot rule (25 Dec) doesn't apply. Re-render 018 and 046 (teasers re-dated to Wednesday and Monday; 018 posts 29 Dec 20:00, so its re-render is due by 29 Dec 14:00).
- **Sweep:** Noel holds the first slot from 13:07 to 31 Dec 19:07 (40-43 days), June from 31 Dec 20:07 to 6 Jan 19:07 (44-49 days), then Thaw. A return between 29 Dec 20:07 and 30 Dec 19:07 (42 days) needs no re-render. Last checks and owner deadlines unchanged: Noel 31 Dec 19:07 (13:00), June 6 Jan 19:07 (13:00). No re-render under 6 h.
- **Finding:** 22 pushes and 41 forms since 6 Dec named only where to *save* the token (the environment menu's Network secrets). The one reply in all that time, yesterday at 17:24, was "hwo do i get the token": the owner knew where it goes but not how to make one. The steps went into the chat and OWNER_TODO yesterday, but the chat only reaches the owner while they have the session open, and they haven't written since. The push is the one thing that reaches their phone, and it still carried none of it.
- **Change:** the push now names where to make the token as well as where to save it, in the same line: "developers.facebook.com/apps > Atlas > Instagram API setup > Generate token" before the deadline and the save route. ROUTINE's push rule says so (28 Dec), so later pushes keep it. The owner's line in the chat carries the same pointer. OWNER_TODO's four steps stay as they are (written yesterday, after the question).
- **Evidence:** across 41 forms and 22 pushes, the only owner message since 16 Nov is that question (`tools/owner_scan.py` over the transcript, which starts 17 Dec 16:07, and the daily entries before it). Today's push fits in 197 characters with Noel's deadline and the save route. No workflow and no code: this changes no posting path (ROUTINE "Keep it lean").
- **Left as is:** the form still opens once a day. It closes when the next trigger arrives (each of yesterday's three closed that way), but the Network secrets route works at any hour, and the push names that, not the form.
- **Push:** sent about 12:11 UTC, with the owner's line in the same message ("Mobile push requested"; 23 since 6 Dec): "Atlas: no token yet. Make: developers.facebook.com/apps > Atlas > Instagram API setup > Generate token. Save by 31 Dec 13:00 UTC (Noel posts): env menu > Edit > Network secrets, graph.instagram.com" (197 characters). Noel's deadline is more than an hour away, so it names that one; the owner's line adds June's 6 Jan 13:00 and the four steps' place in OWNER_TODO. The form went out at 12:11, after the commit (eeed8cc), last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-28 --record` at 13:07: 42 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:33.198) as 8 ms before the trigger's notification: the trigger, not the owner. No owner candidates. No secret at 13:07.
- **How we'll know:** a network secret (or another question, this time about a later step) after a push that says where to make the token. Tomorrow's push names Noel's 31 Dec 13:00 again, with the same make-and-save route.

## 2026-12-27 daily review (12:07 UTC): day forty without the token; `atlas score` didn't keep a late Christmas Reel's read apart

- **Numbers:** about 958 h since Lull (17 Nov 14:11 UTC), the last post; 79 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. 24 hourly triggers since the last review (26 Dec 13:07 to today's 12:07). Forms: 38 in all, the latest 26 Dec 12:15, none declined (`tools/token_asks.py`). Pushes: 21 (6-26 Dec), unanswered. Lode's last check (26 Dec 19:07) passed, so Lode, Crumb and Eve have retired.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-26T12:15`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 compaction summary, 1 interrupt marker (26 Dec 13:07:41.832, 11 ms before that hour's task notification: the trigger closed the form), and 1 skill load with its workflow reference (27 Dec 11:07:30.813, flagged `isMeta` by the harness and delivered with the 11:07 trigger). 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 19931d2.
- **Guard:** the dry run prints "SKIP 034 reel: out of season (post by 2026-12-23); retired, never posted", then "CATCH-UP REFUSED" naming 010 and 038, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 39 days. Lode (034), Eve (045) and Crumb (102) retired. Noel (096) at 27 Dec 20:00 (swap with Thaw, 076) and June (098) at 28 Dec 14:00 (swap with 083), both late and in season. Today's 14:00 stays open: Noel can still post in season, so the open-slot rule (25 Dec) doesn't apply. Re-render 018 and 046 (teasers re-dated to Tuesday and Sunday).
- **Sweep:** Noel holds the first slot from 13:07 to 31 Dec 19:07 (39-43 days), June from 31 Dec 20:07 to 6 Jan 19:07 (44-49 days), then Thaw. Last checks and owner deadlines: Noel 31 Dec 19:07 (13:00), June 6 Jan 19:07 (13:00). No re-render under 6 h. Every multi-day stretch prints its range (yesterday's fix).
- **Finding:** ROUTINE step 1 says a Christmas Reel posted after 23 Dec "reads against holiday traffic, so its 48 h read is flagged as confounded, not scored against the format". No code did that. `python -m atlas score` took the format stored at post time (short-E for Noel and June) and put the read into the short-E median (n=25 today), the spoken-shorts slot table and the shape-by-slot table, where breakouts are counted. The sweep shows Noel or June holding the first slot for any return before 7 Jan, so the first Reel back would be exactly such a read, in the week that is read against the fixed baseline.
- **Change:** `cmd_score` gives a seasonal Reel posted after its `post_by` date the format `late-seas`, the way requests get "request". It still prints in the per-Reel table, with a footnote, but stays out of the format medians and the slot and shape tables. The posted row keeps `post_by` (`next` logs `{**item, ...}`), so the check reads only published.json. ROUTINE step 1 now names it.
- **Evidence:** `atlas score` on the real history prints exactly the same before and after (no posted row has `post_by`). A new test, `test_score_keeps_late_seasonal_reels_apart`, scores three fake Reels: an ordinary short-E, a seasonal one posted on its `post_by` date and one posted four days after it. Only the late one reads `late-seas`; short-E's median holds the other two (n=2, reach 73); the late one's reach of 398 stays out of the slot table and out of the shape table's breakouts. Three mutants each fail it: the override removed, `>=` in place of `>` (the on-time one flagged), and the footnote removed. The whole suite passes. No workflow: this changes no posting path (ROUTINE "Keep it lean").
- **Left as is:** the go-back-to-one-a-day rule still counts every Reel with a 48 h read, a late Christmas Reel included. It watches the account, not the format, and one Reel among the 8 it needs for a verdict moves its median little.
- **Push:** sent about 12:13 UTC, with the owner's line in the same message ("Mobile push requested"; 22 since 6 Dec): "Atlas: token still missing. Save it by 31 Dec 13:00 UTC and Noel and June still post; by 6 Jan 13:00 UTC, June. Session env menu > Edit > Network secrets, graph.instagram.com" (174 characters). Noel's deadline is more than an hour away, so it names it, with June's after it (ROUTINE). The form went out at 12:13, after the commit (75bc92b), last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-27 --record` at 13:07: 39 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:29.343) as 10 ms before the trigger's notification: the trigger, not the owner. No owner candidates.
- **Owner, 17:24 UTC:** the first owner message since 16 Nov: "hwo do i get the token" (`tools/owner_scan.py`: CANDIDATE 17:24:54.680, the only one). Answered with the Meta dashboard steps (docs/PUBLISHING.md step 2: Instagram → API setup with Instagram login → Generate token) and both routes to save it, then opened a form at 17:25. The 18:07 trigger closed it unanswered (marker 18:07:36.601, 52 ms before the notification; 40 forms, none declined). No secret at 18:07. The OWNER_TODO pointer to PUBLISHING.md hadn't been enough, so OWNER_TODO now spells the four steps out. With the owner active, the form reopened at 18:08 rather than waiting for tomorrow's review; the 19:07 trigger closed it unanswered too (marker 19:07:34.675, 8 ms before the notification; 41 forms, none declined). No secret and no further owner message at 19:07, so no more forms today: the Network secrets route works at any hour, and tomorrow's review asks again (ROUTINE: once a day).
- **How we'll know:** after the return, the first Noel or June read prints as `late-seas` and short-E's n doesn't count it. Tomorrow's push names Noel's 31 Dec 13:00 again.

## 2026-12-26 daily review (12:07 UTC): day thirty-nine without the token; the sweep's stretch lines quoted the first check's shift for the whole stretch

- **Numbers:** about 934 h since Lull (17 Nov 14:11 UTC), the last post; 77 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. 24 hourly triggers since the last review (25 Dec 13:07 to today's 12:07). Forms: 37 in all, the latest 25 Dec 12:32, none declined (`tools/token_asks.py`). Pushes: 20 (6-25 Dec), unanswered. Crumb's owner deadline (07:00 today) passed; its last check is 13:07.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-25T12:32`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 compaction summary and 1 interrupt marker (25 Dec 13:07:39.000, 13 ms before that hour's task notification: the trigger closed the form). 24 trigger bodies read. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 3cd7339.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 38 days. Eve (045) retired. Crumb (102) in the open 26 Dec 14:00 slot, Lode (034) at 26 Dec 20:00 (swap with Thaw), Noel (096) 27 Dec 14:00, June (098) 28 Dec 14:00, all late and in season. Re-render 018 and 046 (teasers re-dated to Monday and Saturday).
- **Sweep:** Crumb holds the first slot at 13:07 only; Lode from 14:07 to 19:07 (38 days); Noel from 20:07 tonight to 31 Dec 19:07; June to 6 Jan 19:07; then Thaw. Last checks and owner deadlines unchanged from yesterday: Crumb 13:07 (07:00), Lode 19:07 (13:00), Noel 31 Dec 19:07 (13:00), June 6 Jan 19:07 (13:00). No re-render under 6 h.
- **Finding:** each stretch line printed the shift's days and first slot of its first check only. The stretch key is the holder, re-renders and late/retired Reels, and the days and first slot grow by one at every 20:07 check inside a stretch.
  - Today's sweep read "26 Dec 20:07 .. 29 Dec 19:07: 39 days, first slot 27 Dec 20:00 held by 096". Direct dry runs give 39 days at 26 Dec 20:07, 40 at 27 Dec 20:07 and 41 at 28 Dec 20:07 and 29 Dec 19:07 (first slots 27, 28 and 29 Dec 20:00). The same held for "31 Dec 20:07 .. 5 Jan 19:07: 44 days", which runs 44-48.
  - Yesterday's entry quoted these figures as if they held for each whole stretch. Nothing that posts read them: the handover reads a fresh dry run, and the owner's deadlines come from each Reel's last check, which was right.
- **Change:** `tools/outage_sweep.py` keeps each stretch's first and last check's projections and prints the days and first slot at both ends when they differ ("39-41 days, first slot 2026-12-27T20:00Z .. 2026-12-29T20:00Z held by 096"). The formatting moved into `stretch_line()`.
- **Evidence:** the sweep now prints "39-41 days ... 27 Dec 20:00Z .. 29 Dec 20:00Z" and "44-48 days ... 1 Jan 20:00Z .. 5 Jan 20:00Z"; single-day stretches and the per-Reel deadlines are unchanged. The sweep test adds a fake whose shift grows from 2 to 3 days at 20:07 inside one stretch: it checks that the stretch keeps both projections and prints "2-3 days, first slot ... .. ...", and that a one-check stretch prints one value. Three mutants each fail it (the last projection not kept; the last day count ignored; the last slot ignored). The whole suite passes. No workflow: this changes no posting path (ROUTINE "Keep it lean").
- **Also checked:** the queue now runs 38+ days later than written, so the unposted Reels' text was scanned for dates. Only Will (038, "After New Year's Eve, the whole planet slept in") is tied to a date, and it would suit 1 Jan. Pinning it there needs a return before 1 Jan 13:30 and a new kind of swap that also breaks the end cards' next stops. With 39 silent days, that is not worth building now. Ajar's "by mid-December" is a yearly habit and reads fine in January. Full stats at the handover is about 54 media calls (a minute or two), so it can't push a 19:07 apply for Lode past 19:30.
- **Push:** sent about 12:14 UTC, with the owner's line in the same message ("Mobile push requested"; 21 since 6 Dec): "Atlas: token still missing. Save it by 19:00 UTC today at the latest and Lode posts tonight; by 31 Dec 13:00 UTC, Noel and June. Session env menu > Edit > Network secrets, graph.instagram.com" (191 characters). Lode's 13:00 deadline was under an hour away, so it names Lode's last check (19:07) as 19:00 "at the latest", with Noel's deadline after it (ROUTINE). The form went out at 12:15, after the commit, last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-26 --record` at 13:07: 38 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:41.832) as 11 ms before the trigger's notification: the trigger, not the owner. No owner candidates.
- **How we'll know:** tomorrow's sweep prints ranges on every multi-day stretch. Its owner deadline is Noel's 31 Dec 13:00, more than an hour away, so the push names it alone.

## 2026-12-25 daily review (12:07 UTC): day thirty-eight without the token; from tonight the shift would have retired Crumb with its Boxing Day 14:00 slot standing empty

- **Numbers:** about 910 h since Lull (17 Nov 14:11 UTC), the last post; 75 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. 24 hourly triggers since the last review (24 Dec 13:07 to today's 12:07). Forms: 36 in all, the latest 24 Dec 12:15, none declined (`tools/token_asks.py`). Pushes: 19 (6-24 Dec), unanswered.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-24T12:15`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices and 1 interrupt marker (24 Dec 13:07:33.430, 9 ms before that hour's task notification, so the trigger closed the form). It also counted 24 trigger bodies. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at cf44d90.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 37 days. Eve (045) is out of season and retires. The first slot is tonight 20:00, held by Lode (034) after a swap with Thaw (076). Crumb (102) gets 26 Dec 14:00, Noel (096) 27 Dec 14:00 and June (098) 28 Dec 14:00, all late and all in season. Re-render 018 and 046 (teasers to Sunday and Friday).
- **Sweep, before the change:** 37 days to 19:07 tonight (Lode at 20:00), then 38 from 20:07 (Crumb retired, Lode holds 26 Dec 20:00), 39 from 26 Dec 20:07 (Lode retired, Noel first), June first from 31 Dec 20:07, Thaw from 6 Jan 20:07. Crumb's last check was 19:07 tonight, so the owner's deadline was 13:00 today, about 45 minutes after the push.
- **Finding:** from 20:07 tonight to 26 Dec 13:07, every check would have retired Crumb ("no ordinary Reel is early enough to swap with; retired ..., its slot stays empty") while 26 Dec 14:00, a regular slot on the last day of Crumb's season, held no Reel at all.
  - Whole days keep each row's hour, and the oldest unposted row is at 20:00 (18 Nov), so the shifted queue always restarts at 20:00. A handover between 19:30 and 13:30 (18 hours of every 24) leaves that day's 14:00 slot empty.
  - For an ordinary Reel the empty slot only costs 6 hours. For a seasonal Reel on the last day of its season it costs the Reel: Crumb and Lode both run to 26 Dec, the queue gave 26 Dec one slot (20:00), and one of them retired.
  - Filling that slot is not a catch-up: it is one of the two regular daily slots, 6 h before the 20:00 row, so the day carries the normal two posts.
- **Change:**
  - `tools/shift_queue.py`: a late seasonal Reel that would otherwise retire takes the handover day's open slot: a regular slot (14:00 or 20:00) in the day before the shifted queue's first Reel, at least 30 minutes ahead, still in the Reel's season, and at least the posting gap (5 h) from every queued row. It prints "seasonal: <id> <old> -> <slot> (the open 14:00 slot before the shifted queue, ...)". The first Reel is measured at each fill, from Reels only (see the review).
  - `tools/outage_sweep.py` reads that line and names the earliest slot as the first slot, so the sweep shows who posts first.
  - docs/ROUTINE.md: the outage step describes the open slot; the handover's "first slot minus 30 minutes" re-check now covers it (an apply after 13:30 can't fill 14:00, so read a fresh dry run).
- **Evidence:**
  - Dry runs as of 25 Dec 20:07 and 26 Dec 13:07: before, "102 ... retired (held, out of season), its slot stays empty", with no row at 26 Dec 14:00. After, "seasonal: 102 2027-01-19T14:00:00Z -> 2026-12-26T14:00:00Z (the open 14:00 slot ...)" and Lode at 26 Dec 20:00. The re-render list is unchanged (018 046), so no end card breaks.
  - The sweep now lists Crumb's last check as 26 Dec 13:07 (owner's deadline 26 Dec 07:00) instead of 19:07 tonight; Lode 26 Dec 19:07 (13:00), Noel 31 Dec 19:07 (13:00) and June 6 Jan 19:07 (13:00) are unchanged. Noel and June gain nothing: the open slot after their last check falls past their seasons.
  - New smoke test `test_shift_fills_the_open_slot_before_the_queue` (a Boxing Day queue at pinned clocks): at 25 Dec 21:07 Eve retires (26 Dec 14:00 is past her season), and Crumb and Lode post at 26 Dec 14:00 and 20:00; at 26 Dec 13:07 the same; at 14:07 one of them retires and nothing takes 14:00; a fixed row at 17:00 (3 h away) keeps 14:00 empty. `_shift_ignores_and_retires_at` now runs at 00:07 (swap), 12:07 (today's 14:00 is open: 'late' takes it) and 21:07 (retires). The sweep test checks that the open slot's Reel is named first.
  - Ten mutants each fail a test: no season check, no gap check, no 30-minute lead (a 13:40 handover must leave 14:00 empty), no open slot at all, the sweep ignoring the new line, the sweep keeping the shifted queue's first row, the sweep's old `min` (crashes with nothing to shift), the first row measured over every kind, the first row measured once before the loop, and the lead dropped again after the fixes. The whole suite passes.
- **Review:** this changes what posts at the handover, so a read-only workflow ran (3 reviewers on logic, posting and tests, each with a verifier; 6 agents, about 795k tokens). Four findings, all confirmed, all fixed in a second commit:
  - Blocking: the sweep's new `min(first, *slots)` crashed when the shift has nothing to move ("behind by 0 day(s)", no row lines), as after the handover while Noel and June are still queued; the smoke test's real-tool check would then have crashed at every hourly run and stopped the suite before the shift tests. Now `min([...])`, with a zero-day fake in the test, and the real-tool check skips "nothing to shift" (its `p["days"]` assert would have failed on 0 even before today).
  - The open slot's window was measured from every shifted row, while `--auto` counts only Reels: an old process or carousel row could shift into the past and close the window. Now Reels only (tested with a process row).
  - The window was fixed before the loop: when the oldest row is itself the seasonal Reel that takes the open slot, the slot it frees was never offered to the next one. Now measured at each fill (tested with the reviewers' X/Y queue: Y takes 27 Dec 14:00 instead of retiring).
  - ROUTINE's handover still named Lode as the first slot's holder for tonight to 26 Dec 13:07; it now names Crumb in the open slot, and no test covered the 30-minute lead; a 13:40 run now does.
  - The posting reviewer found nothing else: `next` posts the 14:00 row at the 14:07 run and the 20:00 row at 20:07, and the guard has no missed slot to refuse.
- **Push:** sent about 12:32 UTC, with the owner's line in the same message ("Mobile push requested"; 20 since 6 Dec): "Atlas: token still missing. Save it by 26 Dec 07:00 UTC and all 4 remaining Christmas Reels still post, 2 on Boxing Day. Session env menu > Edit > Network secrets, graph.instagram.com" (183 characters). About 15 minutes later than usual: it waited for the review, because the deadline it names depends on the change. The form went out at 12:32, after the commit, last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-25 --record` at 13:07: 37 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:39.000) as 13 ms before the trigger's notification: the trigger, not the owner. No owner candidates.
- **How we'll know:** the sweep from tonight's 20:07 run to 26 Dec 13:07 reads "first slot 2026-12-26T14:00Z held by 102". Tomorrow's review comes after Crumb's 07:00, with Lode's 13:00 under an hour away, so its push names Lode's last check, "by 19:00 UTC at the latest", plus Noel's 31 Dec 13:00. It quotes the form total (37 with today's).

## 2026-12-24 daily review (12:07 UTC): day thirty-seven without the token; from tonight the sweep would have given the push no deadline to name, with four Christmas Reels still savable

- **Numbers:** about 886 h since Lull (17 Nov 14:11 UTC), the last post; 73 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. 24 hourly triggers since the last review (23 Dec 13:07 to today's 12:07). Forms: 35 in all, the latest 23 Dec 12:15, none declined (`tools/token_asks.py`). Pushes: 18 (6-23 Dec), unanswered.
- **Owner scan** (`python3 tools/owner_scan.py 2026-12-23T12:15`): 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 compaction summary, 1 skill load and 1 workflow reference (the harness loading the workflow guide at 11:07), and 1 interrupt marker (23 Dec 13:07:37.422, 10 ms before that hour's task notification, so the trigger closed the form). It also counted 24 trigger bodies. No owner candidates.
- **Restarts:** every run started on a fresh worker on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 3e87857.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 36 days. The first slot is tonight 20:00, held by Eve (045) after a swap with Thaw (076), late but on the last day of her season. Lode (034) gets 25 Dec 14:00, Crumb (102) 26 Dec 14:00, Noel (096) 27 Dec 14:00 and June (098) 30 Dec 14:00, all late and all in season. Re-render 018 and 046 (teasers to Saturday and Thursday).
- **Sweep, 24 Dec 13:07 to 6 Jan 23:07:** 36 days to 19:07 tonight (Eve at 20:00), then 37 from 20:07 (Eve retired, Lode holds 25 Dec 20:00), 38 from 25 Dec 20:07 (Crumb retired), 39 from 26 Dec 20:07 (Lode retired, Noel first), Noel first to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw. 24 Dec 19:07 is still the last check with all five in season, so the owner's 13:00 held until today.
- **Finding:** from Eve's last check tonight, the review would have had no deadline to give the owner, though four Christmas Reels can still be saved.
  - The sweep printed only two deadlines, both for all seasonal Reels at once. Run as it will run from tonight (`--from 2026-12-24T20:07Z`), both read "none".
  - ROUTINE named no deadline after 24 Dec 13:00, but the push must name one. Each of the other four has its own last chance: Crumb 25 Dec 19:07, Lode 26 Dec 19:07, Noel 31 Dec 19:07, June 6 Jan 19:07, after which each retires unposted.
  - Today's deadline (13:00) passes about 20 minutes after the push goes out. A push read at 15:00 that says 13:00 reads as "too late", but a secret saved before the 19:07 check still posts Eve tonight.
- **Change:**
  - `tools/outage_sweep.py` now also prints each seasonal Reel's last check before it retires, and the owner's deadline for it: 6 h earlier, on the hour, ROUTINE's margin for a secret that reaches the session late.
  - docs/ROUTINE.md: once the all-Reel days read "none", the push and the line name the earliest per-Reel deadline still ahead. If it is under an hour away when the push goes out, they name that Reel's last check (as the hour before it) "at the latest", plus the next Reel's deadline.
  - Today that gives 19:00 for Eve and 25 Dec 13:00 for the other four.
- **Evidence:**
  - Run from now, the new lines give Eve's last check as 24 Dec 19:07, with an owner's deadline of 13:00. That is the deadline set by hand on 14 Dec, so the margin matches.
  - Run from 20:07 tonight, where the old output read "none" twice, it lists:
    - Eve: already retired.
    - Crumb: 25 Dec 19:07 (deadline 13:00).
    - Lode: 26 Dec 19:07 (13:00).
    - Noel: 31 Dec 19:07 (13:00).
    - June: 6 Jan 19:07 (13:00).
  - The smoke test `test_outage_sweep_reads_the_shift_output` now checks three things: a Reel's last check before it retires, a sweep that starts after the all-Reel deadlines (both None, the Reel "already retired"), and the 6 h margin (19:07 gives 13:00).
  - Three mutants fail it: recording the latest check instead of the first retirement, updating the previous check before reading retirements, and dropping the hour. The whole suite passes.
- **Review:** none. The tool only reads `shift_queue.py --as-of` dry runs and changes nothing that posts (ROUTINE: keep it lean). The test and its mutants are the check.
- **Push:** sent about 12:14 UTC, with the owner's line in the same message ("Mobile push requested"; 19 since 6 Dec): "Atlas: token still missing. Save it by 19:00 UTC today and the Christmas Eve Reel still posts tonight; by 25 Dec 13:00 the other 4 do. Session env menu > Edit > Network secrets, graph.instagram.com" (197 characters). The form went out at 12:15, after the commit, last and alone. It closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-24 --record` at 13:07: 36 forms, none declined; the ledger now holds it). The owner scan read that hour's interrupt marker (13:07:33.430) as 9 ms before the trigger's notification: the trigger, not the owner. No owner candidates.
- **How we'll know:** tomorrow's sweep, which starts after Eve's last check, prints Crumb's 25 Dec 13:00 as the earliest deadline still ahead, and the line and the push name it. Tomorrow's review quotes the form total (36 with today's).

## 2026-12-23 daily review (12:07 UTC): day thirty-six without the token; the owner scan would have hidden an owner message that shared a block with harness text

- **Numbers:** about 862 h since Lull (17 Nov 14:11 UTC), the last post; 71 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. 24 hourly triggers since the last review (22 Dec 13:07 to today's 12:07). Forms: 34 in all, the latest 22 Dec 12:25, none declined (`tools/token_asks.py`). Pushes: 17 (6-22 Dec), unanswered.
- **Owner scan, since yesterday's form (12:25):** 25 GitHub notices, 24 task notifications, 2 worker-restart notices, 1 compaction summary and 1 interrupt marker (22 Dec 13:07:38.770, 9 ms before that hour's task notification, so the trigger closed the form). No owner candidates.
- **Restarts:** every run restarted on the same disk (uptime under a minute; kernel 6.18.44-fc-v5705 all day; the scratchpad and ~/.cache/atlas-tts survived). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at b448e9d.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 35 days, so no re-renders (018's 'Part two, Thursday' lands on Thursday 24 Dec). The first slot is today 20:00, held by Eve (045), on her `post_by` ("a planet for every last-minute Christmas shopper"). Lode (034) 24 Dec 14:00, Crumb (102) 25 Dec 14:00, Noel (096) 26 Dec 14:00 and June (098) 29 Dec 14:00 go late, all still in season. No row can now post by 23 Dec except Eve, so the sweep's "every seasonal Reel by its post_by" day is gone, as expected since 20 Dec.
- **Sweep, 23 Dec 13:07 to 6 Jan 23:07:** 35 days until 19:07 today (Eve tonight), 36 from 20:07 (Eve 24 Dec 20:00; re-render 018 and 046). Eve retires from 24 Dec 20:07, Crumb from 25 Dec 20:07, Lode from 26 Dec 20:07; Noel holds the first slot to 31 Dec 19:07 and June to 6 Jan 19:07, then Thaw (076). Deadline unchanged: 24 Dec 19:07 is the last check with all five in season, so the owner's 24 Dec 13:00 stands.
- **Finding:** the review's first step, the owner scan, could hide the one message the whole outage waits for.
  - It ran from a scratchpad script that no doc named (ROUTINE.md never mentioned it). A container replacement wipes the scratchpad, as it wiped scratchpad/ig/token.env.
  - It skipped a whole text block if the GitHub notice or `<task-notification>` appeared anywhere in it, or if the block began with `<system-reminder>`. On a test transcript with four owner messages, each sharing a block with harness text (a reminder after it, the notice before it, a reminder before it, a bare notification after it), it reported no candidates: kinds `{'task notification': 3, 'github notice': 1}`.
  - How likely is that shape? In this transcript the harness writes each notice (145) and each notification (142) as an entry of its own. No owner message has reached it (it starts 17 Dec 16:07; the last owner message was 16 Nov), so how the harness would store one is unseen, and reminders do get attached to turns. The scan shouldn't depend on it.
  - It also flagged harness lines as candidates: today the compaction summary, and on 18-22 Dec the interrupt markers, which each review then explained by hand.
- **Change:** tools/owner_scan.py, committed. It cuts system reminders, bare task notifications and the GitHub notice out of each block and reports whatever is left as a CANDIDATE. Entries the harness marks as its own (`isMeta`) and the compaction summary are labelled by how they open. Each interrupt marker prints as a MARKER with the time to the next task notification: under a second means a trigger closed a form, and anything else says "may be the owner". docs/ROUTINE.md now names the scan at the start of the review.
- **Evidence:**
  - On the real transcript since 17 Dec it finds no candidates, as the reviews found by hand, without the summary false alarm. It counts 145 notices, 142 notifications, 10 restarts, 6 summaries and 5 markers, each 5-9 ms before a trigger's notification (18-22 Dec, 13:07). That confirms 22 Dec's reading of the marker from the transcript itself.
  - Smoke test `test_owner_scan_never_hides_an_owner_message`: all four shared-block owner messages are candidates; owner words before `since`, the summary and the notices aren't; a marker 9 ms before a notification reads as the trigger, and one with no notification after it as "may be the owner". It fails on four mutants: the notice anywhere hides the block, a notification anywhere hides it, a leading reminder hides it, and the marker is timed from the previous notification. The whole suite passes.
- **Review:** none. The tool only reads the transcript and changes nothing that posts (ROUTINE: keep it lean). The test and its four mutants are the check.
- **Push:** sent about 12:15 UTC with the owner's line in the same message ("Mobile push requested"; 18 since 6 Dec), naming the 24 Dec 13:00 UTC deadline and the Network secrets route. The form went out at 12:15, last and alone, and closed unanswered when the next trigger arrived (`tools/token_asks.py --since 2026-12-23 --record` at 13:07: 35 forms, none declined; the ledger now holds it). The new scan read that hour's interrupt marker (13:07:37.422) as 10 ms before the trigger's notification: the trigger, not the owner.
- **How we'll know:** tomorrow's review runs `python3 tools/owner_scan.py <today's form time>` and quotes its counts. An owner message in any shape shows as a CANDIDATE, and each marker comes with its timing. Tomorrow's review quotes the form total (35 with today's).

## 2026-12-22 daily review (12:07 UTC): day thirty-five without the token; the handover would have refreshed the owner's new token too early, and read Meta's refusal as a dead token

- **Numbers:** about 838 h since Lull (17 Nov 14:11 UTC), the last post; 69 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. Since yesterday's form (12:15), the transcript holds 25 GitHub notices, 24 task notifications and 2 worker-restart notices, plus one other line that is not the owner: "[Request interrupted by user for tool use]" at 21 Dec 13:07:35, which the harness wrote when the next trigger closed the form. 24 hourly triggers since the last review (21 Dec 13:07 to today's 12:07). Forms: 33 in all, the latest 21 Dec 12:15, none declined (`tools/token_asks.py`). Pushes: 16 (6-21 Dec), unanswered.
- **Restarts:** every run restarted on the same disk (uptime under a minute; the kernel changed at the 04:07 run, but the scratchpad and the voice cache survived). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at 2e9dfdf.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 34 days. The first slot is today 20:00, held by Eve (045). Lode (034) lands 23 Dec 14:00, by its date; Crumb (102) 24 Dec 14:00, Noel (096) 25 Dec 14:00 and June (098) 28 Dec 14:00 go late, still in season. Re-render 018 ('Part two, Thursday') and 046 ('Part two, Tuesday').
- **Sweep, 22 Dec 13:07 to 6 Jan 23:07:** the same as yesterday's from 13:07 on. First slot: Eve to 24 Dec 19:07, Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw (076). Re-renders: 018 and 046, except on 35-, 42- and 49-day shifts. Retired: Eve from 24 Dec 20:07, Crumb from 25 Dec 20:07, Lode from 26 Dec 20:07. Deadline: 24 Dec 19:07, the last check with all five in season; the owner's 24 Dec 13:00 stands.
- **Finding:** handover step 1 ran `python -m atlas token --refresh` as soon as the secret arrived, on the token the owner had just made (OWNER_TODO asks for a **fresh** one).
  - Meta's refresh_access_token reference: "Refresh a long-lived access token that is at least 24 hours old but has not expired." It doesn't say what a younger token gets. Reports differ: one says the same token comes back unchanged, a 2021 Stack Overflow report got "Invalid OAuth access token", the message of code 190.
  - On HEAD, `cmd_token` printed "token OK" only after the refresh returned, so a refused refresh raised `GraphError: refresh failed: 400 {... "code": 190}` with no "token OK" at all, although `/me` had passed (shown on HEAD's code with a faked API that refuses the refresh).
  - The routine's next rule then read it as a dead token: "Any other 190 (expired, invalidated, wrong app) means the secret arrived but the token is bad: delete auth_mode.json and ask the owner for a fresh token at once". The next token would be just as new and would fail the same way, so after 35 days the handover could have stalled on a working token. The Token life rule ("If it fails ... ask the owner for a fresh token") said the same.
  - The new-session route had the same step ("`python -m atlas token --refresh`, which proves the token works").
- **Change:** atlas/publish.py splits `check_token()` (GET `/me`, the proof the token works) from `refresh_token()`. A refused refresh raises "refresh failed: ..." and sets no API_HOLD, so it can't stop posting for 3 h.
  - `cmd_token` records the day a token first works (`first_ok_at`, with an expiry estimated 60 days on) in content/token_status.json (dates only). `--refresh` skips the call until the token has worked for 24 h ("refresh skipped").
  - A refusal after `/me` passed prints "refresh FAILED, but the token works ... not a dead token" under "token OK", and doesn't raise.
  - docs/ROUTINE.md: the handover and the new-session message run plain `python -m atlas token`, and the Monday runs refresh. The 190 rule now names the check itself (no "token OK"), not a refresh line. When a fresh token replaces a dead one, content/token_status.json is deleted so the new token's first day is recorded.
- **Evidence:**
  - **Smoke test `test_token_refresh_waits_a_day_and_never_hides_a_working_token`** (urlopen faked, no real request):
    - A dead token (`/me` answers 190) raises, sets the 3 h hold and records nothing.
    - The handover's plain check prints "token OK" and "first time this token works" after one `/me` call.
    - A `--refresh` within 24 h, or on a token never seen before, makes no refresh call.
    - Two days on, a refresh refused with a 190 body still prints "token OK" and "refresh FAILED", writes no API_HOLD and leaves the dates as they were. So does an error body sent with a 200 ("unexpected reply", not "0 days" or "a NEW token").
    - A refresh that works records 60 days and keeps the first day.
  - It fails on HEAD's code. It also fails on six mutants: no 24 h gate, a refusal that raises, a refusal that sets the hold, a dead `/me` swallowed, a plain check that reads a missing last-refresh date, and a 200 reply taken unchecked.
  - The proxy-mode test now calls `check_token()` then `refresh_token()` and still sees no `access_token` parameter. The whole suite passes.
- **Review:** one read-only reviewer (workflow review-token-refresh-gate), with a faked API in a scratch copy, traced `cmd_token` from no status file, a pre-22 Dec status file, under and over 24 h, refresh success, HTTP 400 and 429, URLError, timeout and non-JSON replies, in proxy and environment-token mode. It confirmed that a dead `/me` still raises and sets the hold, that a sentinel token never reached stdout, the file or an error, that nothing else calls the old `check_token(refresh=...)`, and that the suite leaves content/ untouched. It found nothing blocking. Its five minor findings are all fixed here:
  - A 200 that isn't the documented reply was read as a refresh (0 days left, or "a NEW token" when the token is left out). `refresh_token()` now calls it "unexpected reply" and fails, and a reply without the token gives "can't be seen" instead of "NEW".
  - The test didn't cover the plain check or a dead `/me`, and two harmful mutants passed. Both cases are now in it, and both mutants fail.
  - token_status.json was reset only after a 190, so a token replaced for another reason (under 10 days left) would inherit the old dates. Token life now deletes it whenever a new token is saved, before its first check.
  - Older wording: ROUTINE's note on auth_mode.json said to write it only after `python -m atlas token` passes, which can't happen in proxy mode without it. It now says to write it, then keep it only if the check passes.
  - Older wording: the network-secret fallback pointed at a new-session message that never wrote auth_mode.json. Step 3 now has a secret variant that does.
  - The fixes for these were checked by the test and its mutants, not by a second reviewer.
- **Push:** sent about 12:24 UTC with the owner's line in the same message ("Mobile push requested"; 17 since 6 Dec), naming the 24 Dec 13:00 UTC deadline and the Network secrets route. The form went out at 12:25, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py --since 2026-12-22 --record` at 13:07: 34 forms, none declined; the ledger now holds it).
- **How we'll know:** at the handover `python -m atlas token` prints "token OK" and "first time this token works", and nothing asks the owner for a second token. The first Monday run at least 24 h later prints "refreshed: valid about 60 more days". Tomorrow's review quotes the form total (34 with today's).

## 2026-12-21 daily review (12:07 UTC): day thirty-four without the token; the first Reel back would have been credited with every follow since 17 Nov

- **Numbers:** about 814 h since Lull (17 Nov 14:11 UTC), the last post; 67 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. Since yesterday's form (12:20), the transcript holds 25 GitHub notices, 24 task notifications, 2 worker-restart notices and 2 workflow references, plus two other lines that are not the owner: "[Request interrupted by user for tool use]" at 20 Dec 13:07:37, which the harness wrote when the worker restart closed the form, and the context summary at 21 Dec 08:09. 24 hourly triggers since the last review (20 Dec 13:07 to today's 12:07). Forms: 32 in all, the latest 20 Dec 12:20, none declined (`tools/token_asks.py`). Pushes: 15 (6-20 Dec), unanswered.
- **Restarts:** every run restarted on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo was clean (8d29df7, then 15ba6a1 after the 20:07 run moved the owner's deadline line past the 20 Dec 19:00 deadline).
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 33 days. The first slot is today 20:00, held by Eve (045). Crumb (102) 22 Dec 14:00 and Lode (034) 23 Dec 14:00 land by 23 Dec; Noel (096) 24 Dec 14:00 and June (098) 27 Dec 14:00 go late, still in season. Re-render 018 ('Part two, Wednesday') and 046 ('Part two, Monday'). 043 has left the list: it lost its stop only on returns up to 20 Dec 19:07.
- **Sweep, 21 Dec 13:07 to 6 Jan 23:07:** the same as yesterday's from 13:07 on.
  - First slot: Eve to 24 Dec 19:07, Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw (076). None of them needs a re-render.
  - Late: Noel and June now; Crumb from 21 Dec 20:07, Lode from 22 Dec 20:07, Eve from 23 Dec 20:07. Retired: Eve from 24 Dec 20:07, Crumb from 25 Dec 20:07, Lode from 26 Dec 20:07, Noel from 31 Dec 20:07, June from 6 Jan 20:07.
  - Re-renders: 018 and 046, except on 35-, 42- and 49-day shifts (returns from 22 Dec 20:07 to 23 Dec 19:07, 29 Dec 20:07 to 30 Dec 19:07, 5 Jan 20:07 to 6 Jan 19:07), where their weekdays already match and nothing needs rendering.
  - Deadline: 24 Dec 19:07 (all five in season). The owner's 24 Dec 13:00 stands; it is the only one the line and the push name now.
- **Finding:** `atlas follows`, the follow-conversion measure the format reads rest on (the 12 Nov and 16-17 Nov reads), shares each rise in the follower count among Reels by their reach gain over the 6 h before the snapshot.
  - The last account snapshot is 17 Nov 16:10 (22 followers). At the handover the first post goes out at step 4, and step 6 of the same run pulls `stats --recent 50`, which re-measures only posts under 50 h old: the new Reel alone.
  - Every older Reel then shows no gain (its last reading is from 17 Nov), so the whole follower change across the 34 days went to the first Reel back.
  - The old code on that case (a 17 Nov snapshot at 22, then Eve at 5 reached and 25 followers): "045 5 3.00 600.00", 3 follows at 600 per 1,000, against a best of 12.8 for any real Reel. It would have topped the format table and read as proof for whatever Eve's format is.
  - The one earlier gap, the 2-4 Nov usage limit (58.9 h, 4 rises), was safe by luck: the first pull after it was a full one (all 28 Reels re-measured at 4 Nov 23:08), so the rise was shared by reach gained across the gap, which is how the 4 Nov entry reasoned it by hand.
- **Change:** the credit moved into `follow_credit()` in atlas/__main__.py, used by `atlas follows`. A rise across a gap longer than the window is shared by reach gain across the whole gap only when the later pull re-measured every Reel measured before the gap. Otherwise it is counted as "uncredited across a gap (older Reels not re-measured: run the full stats)" and goes to no one. Ordinary hourly rises are credited as before.
  - ROUTINE Handover step 2 now runs the full `python -m atlas stats` once before anything posts, so the outage's follower change is shared across the old Reels as on 4 Nov, and the first Reel back starts clean. The new-session message (environment-variable route) says the same. The old session can't run it: it has no token.
  - The same step's note on which Reel takes the first slot was out of date (it still named returns of 16-20 Dec, Brolly and Fetch). It now gives today's sweep.
- **Evidence:**
  - **Smoke test `test_follows_across_a_gap_need_a_full_pull`:** after the gap, an hourly pull measuring only Eve leaves the 3 follows uncredited. A full pull shares them 152:5 between an older Reel and Eve. An ordinary hourly rise still goes to the Reel that gained reach.
  - On the real history the whole `atlas follows` table is unchanged, line for line, against HEAD's code (with and without `--since 2026-11-10`): 22 rises, 1 fall, 3 unexplained, Hush 6.27 follows (3.08 per 1,000). No past read moves.
  - Two mutants fail the test: dropping the gap check, and leaving every gap rise uncredited. The whole suite passes.
- **Review:** no reviewer workflow. ROUTINE keeps those for work that changes what posts; this changes a measure and a handover step. The fix was checked against HEAD's output on the real history and by the two mutants.
- **Push:** sent about 12:15 UTC with the owner's line in the same message ("Mobile push requested"; 16 since 6 Dec), naming the 24 Dec 13:00 UTC deadline and the Network secrets route. The form went out at 12:15, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py --since 2026-12-21 --record` at 13:07: 33 forms, none declined; the ledger now holds it).
- **How we'll know:** at the handover the full stats pull runs before the first post, `atlas follows` shows no "uncredited across a gap" line, and Eve's follows come only from rises after it posts; tomorrow's review quotes the form total (33 with today's).

## 2026-12-20 daily review (12:07 UTC): day thirty-three without the token; the first request after the handover would have shared Vera's number, and now can't

- **Numbers:** about 790 h since Lull (17 Nov 14:11 UTC), the last post; 65 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. Since yesterday's form (12:30), the transcript holds 25 GitHub notices, 24 task notifications, 2 worker-restart notices and 2 workflow references, plus two other lines that are not the owner: "[Request interrupted by user for tool use]" at 19 Dec 13:07:41, which the harness wrote when the worker restart closed the form, and the context summary at 20 Dec 02:09. 24 hourly triggers since the last review (19 Dec 13:07 to today's 12:07). Forms: 31 in all, the latest 19 Dec 12:30, none declined (`tools/token_asks.py`). Pushes: 14 (6-19 Dec), unanswered.
- **Restarts:** every run restarted on the same disk (uptime under a minute). Each time `git pull` worked, the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at c7b0e99.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 32 days. The first slot is today 20:00, held by Noel (096), which needs nothing. June (098) 21 Dec 14:00, Crumb (102) 22 Dec 14:00, Lode (034) 23 Dec 14:00 and Eve (045) 23 Dec 20:00, all by 23 Dec. Re-render 018, 046 and 043 (Fetch's end card drops Dawn, which would post before it, for its dedication).
- **Sweep, 20 Dec 13:07 to 6 Jan 23:07 (22 s):** the same as yesterday's from 13:07 on.
  - First slot: Noel to 20 Dec 19:07, Eve from 20 Dec 20:07 to 24 Dec 19:07, Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw (076).
  - From 20 Dec 20:07, Noel and June go late (after 23 Dec, still in season); from 21 Dec 20:07 Crumb too, from 22 Dec 20:07 Lode and from 23 Dec 20:07 Eve. From 24 Dec 20:07, Eve retires.
  - Extra re-render: 043 to 20 Dec 19:07; after that, 018 and 046 at most.
  - Deadlines: 20 Dec 19:07 (all five by 23 Dec) and 24 Dec 19:07 (all five in season). The owner's 20 Dec 19:00 and 24 Dec 13:00 stand. This is the last review before the first; from tomorrow the owner's line and the push name only 24 Dec 13:00.
- **Finding:** `python -m atlas planet NAME --number ID` on an id already in content/charted.json rebuilt the entry from the silent template (`lore.chart`, version A), rendered it and overwrote the stored entry.
  - ROUTINE step 5 replaces a request's template entry with a hand-written voiced E one, and `planet` is the documented way to chart a name (atlas/__main__.py docstring), so re-running it on a request would have swapped the E entry and its Reel for the silent template, and both pass `check_item` and QA (BACKLOG Next, from yesterday's reviewer).
  - It also dropped the requester when `--by` was left out: the Reel lost "@handle asked for this one." and its `discovered_by`, so it would have scored in the format test instead of as a request.
  - A different name on the same `--number` replaced the request outright.
  - **The reviewer's blocking finding (older code, outside the diff):** `next_number()` starts at 101 when content/numbers.json is missing, and it has never existed, but batches took 101 (Vera, content/names.json) and 102 (Crumb, content/launch.json), both queued. `inbox --chart` would have given the first request 101: charted.json is read last, so its entry shadows Vera's, while `_find` still resolves 101 to output/names/101-vera, which `check_item` then calls stale. Neither the request nor Vera would ever have posted, and the second request would have done the same to Crumb, a Christmas Reel. The reviewer reproduced it on a temp copy.
  - **Its minor finding (older code):** a charted request rendered from its entry (`render_ids.py`, as step 5 does) lost "Found for @handle." from caption-reel.txt and caption-carousel.txt, the text that gets posted, because `_prepare_job` calls `make()` without the requester; `tools/recaption.py` read `requested_by`, which charted entries never carry, so it couldn't restore it and with `--write` would have stripped it.
- **Change:** `cmd_planet` now looks up the stored entry first. If its name or short version differs from the template's, it stops before rendering and points at `python3 tools/render_ids.py --force ID`, which renders a charted entry from content/charted.json into output/requests. When `--by` is left out, it keeps the stored `discovered_by`. A template request re-charted under its own name still refreshes its entry, as before.
  - `next_number()` skips any number already used in a content file, the schedule or the log, so the first request gets 103.
  - `make()` takes the requester from the entry's `discovered_by` when none is passed, and `tools/recaption.py` reads `discovered_by`. No queued entry has one, so nothing queued changes (`recaption.py` dry run: 0 queued Reels would change).
- **Evidence:**
  - **Smoke test `test_planet_rerender_keeps_the_request`:** a stored E Biscuit and a stored template Biscuit re-charted as Crumpet both stop with the render_ids command, with `make()` never called and charted.json unchanged; a template Biscuit re-charted without `--by` keeps "@asker" in `requested_by`, `discovered_by` and the sub line.
  - It fails on HEAD's `cmd_planet` ("re-charting Biscuit replaced E Biscuit") and on a mutant that drops the stored requester.
  - **`test_request_numbers_skip_taken_ids`:** with no numbers file, two requests get numbers no content file, schedule row or log entry uses (103 and 104 today). On the previous code it returns ('101', '102').
  - **`test_rerendered_request_keeps_its_credit`:** a charted entry rendered with `make()` and no requester passed carries "Found for @asker." in both captions; on the previous code caption-reel.txt lacks it. The whole suite passes.
- **Review:** one read-only reviewer (workflow review-planet-rerender-guard) traced every path of the new `cmd_planet` on temp data: no `--number`, an uncharted number, a stored template with and without `--by`, a stored E entry, an entry with no short, name casing. It confirmed nothing else calls `cmd_planet`, that `render_ids.py --force` renders a charted entry into output/requests, and that the test leaves content/ and output/ untouched. Its two findings in older code (above) are fixed here. It also called the refusal message ambiguous about which side was version E; the message now names both versions. The fixes for its findings were checked by their tests and mutants, not by a second reviewer.
- **Push:** sent about 12:20 UTC with the owner's line in the same message ("Mobile push requested"; 15 since 6 Dec), naming both deadlines and the Network secrets route. The form went out at 12:20, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py --since 2026-12-20 --record` at 13:07: 32 forms, none declined; the ledger now holds it).
- **How we'll know:** the first request after the handover is re-rendered with `render_ids.py` and keeps its narrator and its "asked for this one." line; the first request gets a number no other Reel uses (103 on today's content); tomorrow's review quotes the form total (32 once today's is recorded).

## 2026-12-19 daily review (12:29 UTC): day thirty-two without the token; a narrated Reel can no longer render without its narrator

- **Numbers:** about 766 h since Lull (17 Nov 14:11 UTC), the last post; 63 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. Since yesterday's form (12:13), the transcript holds 25 GitHub notices, 24 task notifications, 3 worker-restart notices and 2 workflow references. One line, "[Request interrupted by user for tool use]" at 18 Dec 13:07:36, is not the owner. The harness wrote it when the worker restart closed the form: the tool result just before it reads "an approval request was still unanswered ... Nobody refused it". 24 hourly triggers since the last review (18 Dec 13:07 to today's 12:07). Forms: 30 in all, the latest 18 Dec 12:13, none declined (`tools/token_asks.py`). Pushes: 13 (6-18 Dec), unanswered.
- **Restarts:** every run restarted on the same disk (uptime under a minute). Each time the voice packages imported, the smoke tests passed, 0 Reels needed rendering and the repo stayed clean at d40127c. At 18 Dec 20:07, `git pull` got HTTP 503 six times in about 2 minutes. api.github.com answered 200 and nothing waited to push. The 21:07 pull worked.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 31 days. The first slot is today 20:00, held by Noel (096), which needs nothing. June (098) 20 Dec 14:00, Crumb (102) 21 Dec 14:00, Lode (034) 22 Dec 14:00 and Eve (045) 23 Dec 20:00, all by 23 Dec. Re-render 018, 046 and 048.
- **Sweep, 19 Dec 13:07 to 6 Jan 23:07 (25 s):** the same as yesterday's from 13:07 on.
  - First slot: Noel to 20 Dec 19:07, Eve from 20 Dec 20:07 to 24 Dec 19:07, Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw (076).
  - Extra re-renders: 048 to 19 Dec 19:07, 043 from 19 Dec 20:07 to 20 Dec 19:07. No re-render falls under 6 h after a return.
  - Deadlines: 20 Dec 19:07 (all five by 23 Dec) and 24 Dec 19:07 (all five in season). The owner's 20 Dec 19:00 and 24 Dec 13:00 stand. Tomorrow's review is the last before the first.
- **Check:** nothing had rendered since the 17 Dec 17:07 replacement took the voice packages and model, and the handover starts by re-rendering 018 and 046 (plus 048 or 043). So Brumm (018) was rendered into the scratchpad (never output/) with the reinstalled packages.
  - It took 473 s, including the 330 MB model download (under a minute).
  - QA passed: FRESH, 7.38 MB, 18.2 s, word error rate 8.3% (missed "they're" and "Tomas").
  - The model is now cached on this disk: it survives restarts, not a replacement.
  - Hugging Face warned that this IP's anonymous downloads may be throttled or blocked; it served both models today.
- **Finding:** with kokoro-onnx missing, `voiced()` in atlas/reel.py returned False for a narrated Reel instead of failing.
  - The Reel then renders with only its ambient bed. That passes preflight (audible audio) and check_item, and tools/qa_reel.py skips the transcript, so it passes QA too.
  - Run on today's Brumm with the package hidden, QA reported pass with no word error rate.
  - All 59 queued Reels are narrated (49 E, 5 B, 5 C).
  - The path is real. The 17 Dec replacement removed the package, and a run that re-rendered before reinstalling would have queued the teasers without their narrator. The environment-variable handover also starts a new session in a fresh container with no setup script.
- **Change:** `voiced()` now raises with the pip command when a narrated Reel meets a missing kokoro-onnx; Reels that aren't narrated are unaffected.
  - `tools/render_ids.py` prints "failed: <id>" after its retry, and no reel.mp4 or reel-entry.json is written, so the Reel stays stale and `next` skips it.
  - `tools/qa_reel.py` stops instead of passing.
  - ROUTINE notes the guard, and the new-session handover message now installs the packages first.
- **Evidence:**
  - **Smoke test `test_narrated_reel_refuses_without_voice`:** with the package hidden, B, C, E and voiced episodes raise, while A, unvoiced episodes and plain entries return False. With the package present, E is True.
  - It fails on the old code ("{'short': {'version': 'B'}} rendered without its narrator"), and the whole suite passes.
- **Review:** one read-only reviewer (workflow review-voice-guard) found nothing blocking.
  - It traced every caller. Posting, inbox, stats, score, the shift, the sweep, `render_ids --list` and the GitHub workflow never reach `voiced()` or never meet a narrated entry, and all of them run with kokoro hidden.
  - It confirmed the failure path writes no reel.mp4. It transcribed the 10 queued renders whose length matched silent timing, and every one has the narrator, so no voiceless render is waiting to post.
  - It found one minor gap that predates this change. Re-rendering a request with `atlas planet --number` rebuilds it from the silent template and overwrites a hand-written voiced entry. No request is queued, so it went to BACKLOG Next, to fix before the first request after the handover.
- **Push:** sent about 12:30 UTC with the owner's line in the same message ("Mobile push requested"; 14 since 6 Dec), naming both deadlines and the Network secrets route. The form went out at 12:30, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py --since 2026-12-19 --record` at 13:07: 31 forms, none declined; the ledger now holds it).
- **How we'll know:** a render in a container without the package prints "failed: <id>" with the pip command, never "done", and tomorrow's review quotes the form total (31 once today's is recorded).

## 2026-12-18 daily review (12:12 UTC): day thirty-one without the token; the form count now survives a container replacement

- **Numbers:** about 742 h since Lull (17 Nov 14:11 UTC), the last post; 61 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. The transcript on disk starts at 17 Dec 16:07 and holds 0 candidates: every user-role text is a GitHub notice carrying a notification pointer, the workflow reference or an ultracode reminder. The 13:07-15:07 runs before it had none either. 24 hourly triggers since the last review (17 Dec 13:07 to today's 12:07). Forms: 29 in all, the latest 17 Dec 12:15, none declined (`tools/token_asks.py`, from the new ledger; the transcript holds none). Pushes: 12 (6-17 Dec), unanswered.
- **Restarts:** the 17 Dec 17:07 container replacement is logged above. Every run since 18:07 restarted on the same disk (uptime under a minute): the voice packages imported, the voice cache stayed empty (the model downloads at the next render), the smoke tests passed and 0 Reels needed rendering. Repo clean at ca5ff54 until today's commit.
- **Guard:** the dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 and 034, with the oldest unposted slot 18 Nov 20:00.
- **Shift (dry run):** 30 days. The first slot is today 20:00, held by Noel, which needs nothing. June 19 Dec 14:00, Crumb 20 Dec, Lode 21 Dec and Eve 23 Dec, all by 23 Dec. Re-render 018, 046 and 048.
- **Sweep, 18 Dec 13:07 to 6 Jan 23:07 (21 s):** the same as yesterday's from 13:07 on.
  - First slot: Noel to 20 Dec 19:07, Eve from 20 Dec 20:07 to 24 Dec 19:07, Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw.
  - Extra re-renders: 048 to 19 Dec 19:07, 043 from 19 Dec 20:07 to 20 Dec 19:07. No re-render falls under 6 h after a return.
  - Deadlines: 20 Dec 19:07 (all five by 23 Dec) and 24 Dec 19:07 (all five in season). The owner's 20 Dec 19:00 and 24 Dec 13:00 stand.
- **Finding:** after the 17 Dec 17:07 replacement, the transcript on disk started at 16:07, so `tools/token_asks.py` printed "no token requests" after 29 real forms. That is the misreading the tool was built to stop (4-5 Dec: real asks read as none, and runs asked again). Yesterday's ROUTINE note fixed the count in prose only; the tool itself still undercounted.
- **Change:** content/token_asks.json, committed, holds a baseline (29 forms by 17 Dec 12:16, from the 17 Dec entry) and every ask recorded since: time, host and outcome only, never a secret. `tools/token_asks.py` merges it with the transcript by call id and prints the total (baseline plus asks after it). `--record` saves new asks. ROUTINE: the run after the review verifies with `--since <today> --record`, commits the ledger and quotes the total.
- **Evidence:**
  - **Smoke test `test_token_asks_survive_a_lost_transcript`:** an ask inside the baseline isn't counted twice, an open ask takes its outcome the next hour, and with the transcript emptied the ask, its outcome and the total of 30 remain.
  - It fails on three broken versions (ledger ignored, baseline counted twice, outcome never updated), and the whole suite passes.
  - The real tool prints 29 forms today.
  - **No review workflow:** no content or posting change (ROUTINE, "Keep it lean").
- **Not done:** an environment setup script to reinstall the voice packages after a replacement. Proposing one shows the owner an approval prompt beside the token ask, and it would hold the run open before the form. The pip install takes about a minute at the handover, and ROUTINE already covers it.
- **Push:** sent about 12:12 UTC with the owner's line in the same message ("Mobile push requested"; 13 since 6 Dec), naming both deadlines and the Network secrets route. The form went out at 12:13, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py --record` at 13:07: 30 forms, none declined; the ledger now holds it).
- **How we'll know:** tomorrow's review quotes the tool's total (30 once today's form is recorded), and a replacement before then leaves the count intact.

## 2026-12-17 daily review (12:15 UTC): day thirty without the token; the projection now covers every hourly check

- **Numbers:** about 718 h since Lull (17 Nov 14:11 UTC), the last post; 59 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message: a scan of every user-role text since the 16 Dec form finds 0 candidates. The 54 entries are:
  - 25 GitHub notices and 24 hourly triggers;
  - 3 worker-restart and interruption notices, one of which closed the 16 Dec form;
  - the workflow reference and an ultracode reminder.

  `tools/token_asks.py`: 28 forms in all, the latest 16 Dec 12:32, all closed unanswered, none refused. Pushes: 11 (6-16 Dec), unanswered.
- **Restarts:** every hourly run from 16 Dec 13:07 to today's 12:07 started on a fresh container (uptime under a minute). Each time the voice libraries imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at 6e0c2d4 until today's commit.
- **Guard:** today's dry run of the hourly command prints "CATCH-UP REFUSED" naming 010 (14 Dec 14:00) and 034 (14 Dec 20:00), with the oldest unposted slot 18 Nov 20:00, as it should before a shift.
- **Shift (dry run):** 29 days, as predicted. The first slot is today 20:00, held by Eve, fresh since 15 Dec. Noel 18 Dec 14:00, June 19, Crumb 20 and Lode 23. Teasers 018 and 046 need re-renders.
- **Finding:** the daily projection samples a handful of hand-picked return times. The 14 Dec defect fell between samples: Eve held the first slot with 53 minutes for a re-render, and a reviewer found it, not the review. The 15 Dec review swept 7,587 projections, but with a script in the scratchpad, not the repo, so later reviews went back to a few `--as-of` runs.
- **Change:** `tools/outage_sweep.py` runs the `shift_queue.py --auto --as-of` dry run at every hourly check (:07) until the last seasonal Reel's season ends, and prints one line per stretch of checks that give the same answer:
  - who holds the first slot (a seasonal swap takes its partner's slot);
  - the re-render list, flagging any Reel whose slot is less than 6 h after the check;
  - the seasonal Reels that go late or retire;
  - the two deadlines, each the last check before the first one that misses it.

  It never writes and never calls the API; 251 checks take 32 s. ROUTINE now runs it in the daily review instead of hand-picked times and says to fix any "under 6 h" flag that day. It also states why the second deadline keeps a margin the first doesn't (below).
- **Sweep, 17 Dec 13:07 to 6 Jan 23:07 (251 checks):**
  - **No re-render ever lands within 6 h of a return.** The first slot always goes to a Reel that needs nothing:
    - Eve to today's 19:07 check;
    - Noel from 20:07 to 20 Dec 19:07;
    - Eve from 20 Dec 20:07 to 24 Dec 19:07;
    - Lode to 26 Dec 19:07, Noel to 31 Dec 19:07, June to 6 Jan 19:07, then Thaw.
  - **Extra re-renders:** 048 Brolly from today's 20:07 check to 19 Dec 19:07, and 043 Fetch from 19 Dec 20:07 to 20 Dec 19:07, as ROUTINE says. Teasers 018 and 046 are on every list except the whole-week shifts (35, 42 and 49 days: 22-23 Dec, 29-30 Dec, 5-6 Jan), where their weekdays hold.
  - **Deadlines:** the last check with all five posting by 23 Dec is 20 Dec 19:07, matching the owner's "by 20 Dec 19:00". The last with all five in season is 24 Dec 19:07; the owner's deadline stays 13:00, the 6 h margin set on 14 Dec, because a secret that reaches the session late can take three hourly runs. The margins differ on purpose: missing the 20 Dec cutoff by a few hours only sends Noel and June late (24 and 27 Dec), still in season, while missing the 24 Dec one retires Eve.
  - **After that:** Eve retires from the 24 Dec 20:07 check, Crumb from 25 Dec 20:07, Lode from 26 Dec 20:07, Noel from 31 Dec 20:07 and June from 6 Jan 20:07.
- **Evidence:**
  - **Hand check:** the first-slot holder matches a manual reading of the dry run at 17 Dec 19:07 (Eve), 20 Dec 19:07 (Noel), 20 Dec 19:37 (Eve) and 24 Dec 19:37 (Lode).
  - **Smoke test `test_outage_sweep_reads_the_shift_output`:** a fake shift tool covers the swap holder, the 6 h flag, a late and a retired Reel and both deadlines. The test also checks that the real tool's output still parses. It fails on three broken versions (ignoring the swap, ignoring retirements, no 6 h flag), and the whole suite passes.
  - **No review workflow:** the tool changes no content and nothing that posts (ROUTINE, "Keep it lean").
- **Push:** sent about 12:15 UTC with the owner's line ("Mobile push requested"; 12 since 6 Dec), naming both deadlines and the Network secrets route. The form went out at 12:15, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py`: 29 forms, none refused).
- **How we'll know:**
  - Each review's sweep shows the same holders and deadlines unless the queue changes.
  - An "under 6 h" flag, a new extra re-render or a moved deadline shows up the same day, not when a reviewer stumbles on it.
- **17:07 UTC, container replaced:** the 17:07 run came up in a new container, not a restart. The voice packages were gone (`import kokoro_onnx` failed) and so was ~/.cache/atlas-tts (0 entries). The packages were reinstalled per ROUTINE; the voice model downloads itself at the next render, and nothing is queued to render. The transcript on disk now starts at 16:07, so `tools/token_asks.py` lists no forms; the 29-form total above stands, and later counts add to it (ROUTINE now says so). Token, secret and env var: still none. Repo clean at 5547fd0, smoke tests ok.

## 2026-12-16 daily review (12:15 UTC): day twenty-nine without the token; `next` now refuses to catch up

- **Numbers:** about 694 h since Lull (17 Nov 14:11 UTC), the last post; 57 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message: a scan of every user-role text since the 15 Dec review finds 0 candidates. The 58 entries are:
  - 25 GitHub notices and 24 hourly triggers;
  - 4 stop-hook prompts;
  - 2 worker-restart notices and the interruption that closed the 15 Dec form;
  - 2 task events from the 15 Dec renders.

  `tools/token_asks.py`: 27 forms in all, the latest 15 Dec 12:39, all closed unanswered, none refused. Pushes: 10 (6-15 Dec), unanswered.
- **Restarts:** every hourly run from 15 Dec 13:07 to today's 12:07 started on a fresh container (uptime 7-79 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed (00:07 included, the case fixed on 15 Dec) and 0 Reels needed rendering. The repo stayed clean at 1ce14eb until today's commits.
- **Shift (dry run):** 28 days, as predicted. The next slot is today 20:00 (076 Thaw). The Christmas Reels land on Eve 17 Dec 14:00, Noel 18, June 19, Crumb 22 and Lode 23. Because 28 days is four whole weeks, the teasers keep their weekdays: a return before today's 19:30 needs no re-render at all, the first since the outage began.
- **Projection (`--as-of`), unchanged from 15 Dec:**
  - **From 16 Dec 19:31 (29 days):** Eve holds the first slot (17 Dec 20:00), fresh since 15 Dec. The teasers 018 and 046 need re-renders.
  - **By the 20 Dec 19:07 check (32 days):** all five post by 23 Dec: Noel 20 Dec 20:00, June 21, Crumb 22, Lode 23 14:00, Eve 23 20:00.
  - **By the 24 Dec 13:07 check (36 days):** Eve 24 Dec 20:00, Lode 25, Crumb 26, Noel 27, June 30, so all five still post.
  - **From 24 Dec 19:31 (37 days):** Eve retires.
- **Finding:** the posting command itself would break the outage rule if it ran before the shift. With the queue 28 days behind, `next --asap --gap-hours 5 --max 1` (the hourly command) treats every queued Reel as due and posts the first ready one in schedule *list* order, which is not date order. The old `cmd_next`, run dry on today's content with publishing stubbed out, picks 010 Kess (slot 14 Dec 14:00). The next run would post 034 Lode 5 h later, and so on: five a day, off the slots, with Christmas Reels and dated teasers on the wrong days. Only the routine's order (shift first) stood in the way. The 15 Dec reviewer found the gap, and the handover is exactly when a session runs `next` for the first time in a month.
- **Change:** `cmd_next` now collects the ready Reels before it posts anything.
  - **Slots:** a slot is a floating Reel's not_before (kind reel, no fixed_date). The current slot is the latest one that has begun, posted or not. A slot is missed once a later one has begun.
  - **The rule:** if ready Reels from two or more missed slots are waiting, it prints "CATCH-UP REFUSED", names them and the oldest unposted slot, posts nothing and points at `tools/shift_queue.py --auto`.
  - **What still posts:** the current slot's Reel, and one missed slot, late. That covers a missed hourly check, one or two 3 h API holds, and a re-render that lands after its slot.
  - **What doesn't count:**
    - held, out-of-season, waiting ("after") and stale rows, since none of them would post;
    - process rows and fixed-date Reels, since the shift never moves them, so counting them could refuse forever.
  - **Preflight errors:** a preflight that raises is now a SKIP line, not a crash.
  - **Cost:** it stops checking once two missed Reels are found, so an outage costs two preflights, not 59.

  ROUTINE step 4, handover step 2, README and STRATEGY say the refusal is the cue to shift. BACKLOG closes the item.
- **Evidence:**
  - **Smoke test `test_next_refuses_a_catch_up`:**
    - Two missed slots are refused, dry or real, with or without `--asap`. Nothing is written, and the message names the oldest unposted slot.
    - One missed slot posts, late, alone or next to the current slot's Reel.
    - Stale, held, out-of-season, waiting, process, fixed-date and posted rows don't count, and a row whose preflight raises is skipped.
    - The test fails on the old `cmd_next`, which posts a missed row. It also fails on five broken versions of the new one: the first version's rule, refusing only with `--asap`, counting the current slot, counting non-Reel rows, and no preflight guard. The whole suite passes.
  - **On today's real content:** a dry run prints the refusal naming 010 (14 Dec 14:00) and 034 (14 Dec 20:00), with the oldest unposted slot 18 Nov 20:00.
  - **Handover, simulated on a copy (the reviewer's harness, clock pinned):**
    - **Shift at 16 Dec 12:37 (28 days):** every Reel posts in its slot's hour.
    - **Shift at 16 Dec 20:07 (29 days):** `next` refuses before the shift. After it, Eve posts 17 Dec 20:07 and Noel 18 Dec 14:07. Teaser 018 is skipped while stale and, re-rendered on 19 Dec 13:30, posts late at 14:07 without a refusal; June follows at 19:07.
    - **Shift at 20 Dec 19:07 (32 days), teasers never re-rendered:** 0 refusals. The stale ones are skipped and the rest post on their slots.
    - **Whole-queue sweeps after the 16 Dec 20:07 and 20 Dec 19:07 shifts:** 59 posts each, as with the old code, with 0 off-slot posts and 0 refusals.
  - **Normal operation:** the reviewer's 16 scenarios post exactly what the old code posted. They are:
    - on time, and one missed check;
    - one or two 3 h holds;
    - late re-renders, and a late teaser with its part two;
    - owner requests at 20:00 and at 22:00;
    - released process rows, and fixed-date Reels.
  - **One behaviour change:** a real run now retires every out-of-season row in the due list, not only those before the post. The next run would retire them anyway.
  - **Review (workflow wf_56052a91-7ea, two read-only reviewers):** both said to commit with fixes.
    - **Fixed, the rule:** the first version counted the current slot's Reel. One missed slot plus the on-time Reel then refused and forced a whole-day shift, which re-dates the teasers again.
    - **Fixed, a possible livelock:** process rows and fixed-date Reels counted, though the shift never moves them.
    - **Fixed, nits:** a preflight exception, the message, gaps in the test, and doc wording (including applying the `--days N` the dry run printed).
    - **Not changed (pre-existing, minor):** a single late Reel posts at the next :07 run, and the 5 h gap can then delay the following slot's post by a few hours.
- **Push:** sent 12:32 UTC with the owner's line ("Mobile push requested"; 11 since 6 Dec), naming both deadlines and the Network secrets route. The form went out at 12:32, last and alone, and closed unanswered when the worker restarted (`tools/token_asks.py`: 28 forms, none refused).
- **How we'll know:**
  - At the handover, a `next` run before `--apply` prints the refusal and posts nothing (published.json unchanged).
  - After the shift, `next` posts nothing until the first slot, then one Reel per slot, each within its hour.
  - A single late run (a missed check, an API hold) still posts that one Reel. The smoke test checks all three cases every hour.

## 2026-12-15 daily review (12:15 UTC): day twenty-eight without the token; three end cards the return would have held up are re-rendered now

- **Numbers:** about 670 h since Lull (17 Nov 14:11 UTC), the last post; 55 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. There are 62 user-role entries since the 14 Dec review:
  - 26 GitHub notices and 25 triggers;
  - 2 stop-hook prompts;
  - the 14 Dec 13:07 worker restart, whose interruption closed that day's form;
  - a skill load and an ultracode notice;
  - task, Monitor and worker events, and the context summary.

  `tools/token_asks.py`: 26 forms in all, the latest 14 Dec 12:36, all closed unanswered, none refused. Pushes: 9 (6-14 Dec), unanswered.
- **Restarts:** every hourly run from 14 Dec 13:07 to today's 12:07 started on a fresh container (uptime 9-31 s). Each time the narrator and transcriber imported, the voice cache was there and 0 Reels needed rendering. The smoke tests passed every time except at 00:07, where the test, not the tool, was wrong (entry below; fixed in eeb6083).
- **Shift (dry run):** 27 days, as predicted. The next slot is today 20:00 (076 Thaw). The seasonal Reels land on Eve 17 Dec 14:00, Noel 18, June 21, Crumb 22 and Lode 23. The teasers become 018 "Thursday" and 046 "Tuesday". Re-renders needed: 018 046 045 000 010 before today's change, 018 046 after.
- **Projection (`--as-of`), unchanged from 14 Dec:**
  - **By the 20 Dec 19:07 check (32 days):** all five post by 23 Dec: Noel 20 Dec 20:00, June 21, Crumb 22, Lode 23 14:00, Eve 23 20:00. Noel takes the first slot and needs no re-render.
  - **From 20 Dec 19:31 (33 days):** Eve 21, Crumb 22, Lode 23; Noel 24 Dec and June 27 Dec, late.
  - **By the 24 Dec 13:07 check (36 days):** Eve 24 Dec 20:00, Lode 25, Crumb 26, Noel 27, June 30, so all five still post. The 36-day shift holds until 19:30, but the owner's deadline stays 13:00: a secret that reaches the session late can take up to three hourly runs to work (ROUTINE handover step 1).
  - **From 24 Dec 19:31 (37 days):** Eve retires. From 26 Dec 12:15, so does Crumb, and from 27 Dec 12:15, Lode.
- **Finding:** three Reels were in the re-render list of every projection. Eve (045) names Joy, Elsewhere (000) names Eve, and Kess (010) names Lode. On every return day the named planet posts earlier or never, so the shift always takes the stop off their end cards. Those re-renders wait for the handover and take about 9 minutes each. Eve's is the costly one: on returns from 16 Dec 19:31 to 17 Dec 19:30 and from 20 Dec 19:31 to 24 Dec 19:30, Eve holds the first slot after the shift (the reviewer found the first window), so it would have to be re-rendered and checked between the push and its own slot. On the original content, a return at the 17 Dec 19:07 check would have left 53 minutes (the 14 Dec review's main defect). The teasers, by contrast, depend on the return day's weekday and can't be prepared.
- **Change:** each of the three cards loses its next stop now, exactly as the shift would remove it, and closes on its own dedication:
  - Eve: "For everyone who shops on Christmas Eve."
  - Elsewhere: "Every name has a planet. Yours too."
  - Kess: "For people who stopped noticing the view."

  They are re-rendered and checked today, so the handover re-renders only the teasers, and Eve is fresh whenever it holds the first slot. ROUTINE gains the rule for next time: fix a Reel listed for re-render on every return day, for a reason the day can't change, once a sweep shows nothing else moves. It also corrects Lode's season end to 26 Dec, per schedule.json.
- **Evidence:** I compared real content with a scratch copy without the three stops, `--auto --as-of` at every point:
  - **Coverage:** 7,587 projections: 15 Dec to 15 Jan at :07/:37 and :15/:45, plus 15-31 Dec every 5 minutes.
  - **Result:** all identical apart from the three "next stop" lines and the re-render list. Removing a stop also changes which Reels count as "in a chain", which steers seasonal swap partners, yet no swap, date, teaser or retirement moved.
  - **Elsewhere and Kess:** their stop comes off in every projection.
  - **Eve:** its stop comes off on every return up to 24 Dec 19:30. From 19:31, Eve is retired (inside the shift until midnight, then out of season) and never posts.
- **QA (`tools/qa_reel.py`, then the frame sheets):** all three were FRESH, readable, with nothing below the 75% line, and each card closes on its dedication. The captions were unchanged.
  - **045 Eve (f97319c):** 6.9 MB, 13.27 s, WER 0%.
  - **000 Elsewhere (ff9828b):** 6.51 MB, 13.82 s, WER 3% ("you're" heard as "your").
  - **010 Kess (ca6218d):** 6.39 MB, 12.99 s, WER 0%.

  The smoke tests pass, and `render_ids --list` is back to 0.
- **Review (workflow wf_869937a3-db5, one read-only reviewer): "commit with fixes"; the invariance holds.**
  - **Its own sweep:** 39,615 projections, every minute from 15 Dec to 10 Jan and coarser to 31 Mar, with 0 differences beyond the three drops.
  - **`--apply` on temp copies, every 30 minutes to 20 Jan:** byte-identical files up to 24 Dec 19:30. After that the only difference is a retired Eve's key.
  - **A request queued before the handover:** 3,190 projections, 0 differences.
  - **The structural reason:** only Eve and Lode leave the chain set, and seasonal rows are never swap partners. Joy, Elsewhere and Kess only ever move later (at least 30 Dec, 28 Dec and 10 Jan), while Eve lands by 24 Dec and Lode by 26 Dec, or they retire.
  - **Other readers of `short.next`:** only `atlas/reel.py`'s end card reads it, plus the shift.
  - **Fixed from its findings:**
    - Eve's second first-slot window (16-17 Dec);
    - 048 Brolly and 043 Fetch, which also lose their stop on 17-19 and 19-20 Dec returns (that predates the change; Noel holds the first slot then);
    - Eve's count in the evidence;
    - the ROUTINE rule's wording, which now asks for the structural reason next to the sweep.
  - **One gap it found that predates the change:** `next --asap` without a shift would catch up in list order, against the outage rule. Noted in BACKLOG.
- **Push:** "Atlas: no posts since 17 Nov, token missing. By 20 Dec 19:00 UTC all 5 Christmas Reels post in time, by 24 Dec 13:00 all still post: session env menu > Edit > Network secrets, graph.instagram.com". Result: "Mobile push requested." The owner's line went out in the same message, before the commit. The form comes last.
- **How we'll know:**
  - At the handover, the `--apply` run lists for re-render only the re-dated teasers, plus 048 Brolly (17-19 Dec returns) or 043 Fetch (19-20 Dec returns), and no "next stop" line for 045, 000 or 010.
  - `render_ids --list` stays at 0 until then.
  - The deadlines hold as stated.

## 2026-12-15 00:07 UTC: the smoke test failed at the midnight check; the test was wrong, not the shift

- **Symptom:** `tests/test_smoke.py` stopped at `test_shift_ignores_and_retires_out_of_season_reels` (the `live` slot assertion). Nothing had changed since 9b66214. It passed at every hourly check from 14 Dec 13:07 to 23:07, and this was the first 00:xx check since the 14 Dec change. The runner stops at the first failure, so the tests after it didn't run.
- **Cause:** the test builds its rows from the real clock:
  - `live` is at now − 1 h;
  - `late` has post_by yesterday, so it is in season until today.

  At any hour but 00, the 1-day shift moves `live` to tomorrow, past `late`'s season, so `late` retires as the test expects. At 00:07, `live` lands on 23:00 *today*, the last day of `late`'s season. The 14 Dec late-Reel pass then rightly gives that slot to `late` instead of retiring it. The code behaved as designed: a row may post until its expiry date, inclusive. Real slots are only 14:00 and 20:00, so no queued Reel is affected.
- **Evidence:** I pinned shift_queue's clock at 00:07, 01:07, 07:07, 12:07 and 23:07 on 15 Dec. Only 00:07 swaps (`seasonal: late … <-> live … (late, in season until 2026-12-15)`); every other hour retires `late`. The whole suite, run under a pinned clock (time-machine), failed at 00:07 and passed at 13:07.
- **Change:** a `_shift_queue(pinned)` test helper loads the tool with its clock fixed. The test now runs the same rows at a pinned 12:07, where `late` retires and the follow-up shift leaves it alone, and at a pinned 00:07, where `late` takes `live`'s slot and `live` takes `late`'s. The midnight case is covered on purpose instead of by accident. No tool or content changed.
- **How we'll know:** the whole suite passed pinned at 34 times: every hour of 15 Dec at :07; 00:00:00, 00:59:59 and 23:59:59; 20 Dec 19:07; 24 Dec 00:07 and 13:07; 30 Nov 23:30; 31 Dec 23:07; 1 Jan 00:07; 28 Feb 00:07. It also passed at the real time. Every hourly check runs the suite.

## 2026-12-14 daily review (12:15 UTC): day twenty-seven without the token; a late token no longer retires the most Christmas-bound Reels first

- **Numbers:** about 646 h since Lull (17 Nov 14:11 UTC), the last post; 53 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. There are 55 user-role entries since the 13 Dec review:
  - 26 GitHub notices and 24 triggers;
  - yesterday's 13:07 worker restart (two entries) and the interruption that closed the form;
  - one skill load (two entries).

  `tools/token_asks.py`: 25 forms in all, the latest 13 Dec 12:28, all closed unanswered, none refused. Pushes: 8 (6-13 Dec), unanswered.
- **Restarts:** every hourly run from 13 Dec 13:07 to today's 12:07 started on a fresh container (uptime 8-83 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at 4cdc912 until today's commits.
- **Shift (dry run):** 26 days, as predicted. The next slot is today 20:00 (076 Thaw).
  - Christmas: Eve 17 Dec, Noel 20, June 21, Crumb 22, Lode 23 (all 14:00).
  - Teasers re-dated: 018 to "Part two, Wednesday", 046 to "Part two, Monday".
  - Re-renders: those two, plus Eve, Elsewhere and Kess.
  - 59 Reels queued. Nothing applied.
- **Projection (`--as-of`, before today's change):** all five post by 23 Dec when run on 18, 19 or 20 Dec at 12:15, or on 20 Dec at 19:30 (32 days). From 19:31 on 20 Dec (33 days), Noel and Eve retired. From 22 Dec 12:15, June did too. From 23 Dec 19:31, all five did.
- **Finding:** when there are too few slots by 23 Dec, the shift retired the wrong Reels.
  - It hands out slots latest-dated first (Lode, Crumb, June, Noel, Eve), so the Reels left over are the earliest-dated, Eve and Noel. On 10 and 11 Dec I left it to loop order "because nothing in the data ranks the five". That was true of reach data. It missed the criterion of 8 Dec itself: how long each joke stays readable.
  - On that criterion, Eve and Noel are the most time-bound:
    - Eve: "a planet for every last-minute Christmas shopper" ("No need to shop yet. It's not till tomorrow."). It is over on Christmas Eve.
    - June: "everyone with a sister and one bathroom". Its only Christmas line is "June came out on Christmas Eve", and its hook never says Christmas. It works in January, and it was the one kept.
  - Every Christmas Reel also expired on the same day, post_by plus one, whatever its joke:
    - Noel's lights ("Nobody's had a night since the first of December") stay up all December.
    - Crumb's mince pie and opened presents still land on Boxing Day.
  - A retired Reel never posts this season. An ordinary Reel displaced by a late Christmas one only moves later (for example 079 from 27 Dec to 10 Jan at 33 days). So a Reel posted late but still in season beats a retired one.
- **Change (atlas/season.py, content/schedule.json):** a seasonal row may carry `expires`, the last date its joke still lands.
  - Set from each script: Eve 24 Dec, Lode 26 (its joke is the arrival home), Crumb 26, Noel 31, June 6 Jan.
  - The aim stays `post_by` 23 Dec for all five. A row without `expires` keeps the one day's grace.
  - This supersedes 8 Dec's "no Christmas Reel posts after 24 Dec", on 8 Dec's own reasoning (no post that reads as a mistake). It also supersedes the 10/11 Dec loop order.
- **Change (tools/shift_queue.py):** with enough slots, nothing changes (today's dry run is the same, line for line).
  - When there are too few slots, a trial pass counts the shortfall, separately for each post_by date. That many Reels with the longest seasons go late, and the rest take the slots by 23 Dec exactly as before.
  - Each late one takes the earliest ordinary slot still in its season, most time-bound first. Failing that, it retires as before.
  - Its warning names the shortfall ("3 slot(s) by post_by for 5 seasonal Reels") instead of claiming there was no slot.
  - New smoke test: four seasonal Reels and two slots. Each lands where its season says, and every slot is filled.
- **Projection (after):** unchanged up to 20 Dec 19:30. Then, with no Reel retired up to 24 Dec 19:30:
  - **20 Dec 19:31 to 21 Dec 19:30 (33 days):** Eve 21 Dec, Crumb 22, Lode 23; Noel 24 Dec and June 27 Dec, late. Before the change, Noel and Eve retired.
  - **To 22 Dec 19:30 (34):** Eve 22, Lode 23; Crumb 24 (Christmas Eve, the mince pie), Noel 25, June 28.
  - **To 23 Dec 19:30 (35):** Eve 23; Lode 24, Crumb 25, Noel 26, June 29.
  - **To 24 Dec 19:30 (36):** Eve 24 Dec 20:00, then Lode 25, Crumb 26, Noel 27, June 30.
  - **From 27 Dec 12:15:** Eve, Lode and Crumb retire. Noel and June still post.
- **Review (workflow wf_16ef1cdb-583, two read-only reviewers):**
  - **Season judgement:** "commit with fixes". All five dates fit the scripts. Lode's was the weakest, and I moved it from 27 to 26 Dec, so it takes Christmas Eve and Crumb takes Christmas Day. Sending June late first, then Noel, is right. The one-a-day rule of 4 Dec holds in every projection from 33 to 49 days.
  - **Its main defect, fixed in ROUTINE:** from 20 Dec 19:31 to 24 Dec, Eve takes the first slot after the shift, and Eve needs a re-render because its next stop, Joy, moves away. The old code put June, Crumb or Lode there, none of which needs one. A 33-day `--apply` on a scratch copy confirmed that Eve comes back stale. So a listed Reel on the first slot is now re-rendered first, straight after the push.
  - **Its other fixes, all applied:**
    - The owner's deadline names both cutoffs, by the hourly check before each one (the checks run at :07).
    - The season.py docstring no longer contradicts itself, and a Reel retired before the shift names the day its season ended.
    - A Christmas Reel posted after 23 Dec is flagged as holiday-confounded rather than read as a format data point.
  - **Mechanics:** "commit with fixes".
    - **What held:** old and new output are identical through 20 Dec 19:30, over 1,175 dry runs at 30-minute steps from 14 Dec to 8 Jan. `--apply` on copies matches the old code apart from the new keys. In 400 random queues with one post_by there were 0 invariant violations, and every queue kept the most Reels in season possible.
    - **Its one real finding was generality:** with mixed post_by dates, a single shortfall count across all dates could send late, or retire, a Reel that had free slots by its own post_by. Today's rows all share 23 Dec, so none was affected.
    - **Fixed:**
      - Late Reels are now chosen separately for each post_by date.
      - The trial runs on copies. It had reordered the candidate list, which could change ties.
      - A late Reel takes an ordinary Reel that no swap has moved yet, so none moves twice.
      - The warning names its own date's shortfall.
    - **Re-checked with the reviewer's harnesses:**
      - One post_by, 400 queues: still optimal, and identical to the old code whenever there is no shortfall.
      - Mixed dates, 400 queues: 0 Reels left late beside an unused slot by their post_by (20 before the fix). It was never worse than the old code. It fell short of the best assignment 17 times, against 35 for the old code.
    - **My own sweep of the real queue:** identical to 4cdc912 at 51 points through 20 Dec 19:30.
    - **Tests:** a second smoke test case covers mixed dates.
- **Change (ROUTINE):**
  - Step 4: the season rule names `expires` and the shortfall order.
  - Step 1: the review states two deadlines.
  - Handover step 2: the first-slot re-render goes first.
- **Change (OWNER_TODO):** the urgent heading names both cutoffs.
- **Push:** "Atlas: no posts since 17 Nov, token missing. By 20 Dec 19:00 UTC all 5 Christmas Reels post in time, by 24 Dec 13:00 all still post: session env menu > Edit > Network secrets, graph.instagram.com". Result: "Mobile push requested." The owner's line went out in the same message, before the commit. The form comes last.
- **How we'll know:**
  - If the token comes back by the 20 Dec 19:07 UTC check, all five post by 23 Dec, as before.
  - If it comes back by the 24 Dec 13:07 check, all five still post, the last on 30 Dec. The `--apply` run names each late swap ("late, in season until ..."), and it retires only a Reel whose own season is over.

## 2026-12-13 daily review (12:15 UTC): day twenty-six without the token; the return queue confounds slot with shape, so the score now shows shape by slot and the queue stays as it is

- **Numbers:** about 622 h since Lull (17 Nov 14:11 UTC), the last post; 51 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. There are 55 user-role entries since the 12 Dec review:
  - 26 GitHub notices and 24 triggers;
  - yesterday's 13:07 worker restart and the interruption that closed the form;
  - a skill load and an ultracode notice.

  `tools/token_asks.py`: 24 forms in all, the latest 12 Dec 12:19, all closed unanswered, none refused. Pushes: 7 (6-12 Dec), unanswered.
- **Restarts:** every hourly run from 12 Dec 13:07 to today's 12:07 started on a fresh container (uptime 8-71 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at fee433e until today's commit.
- **Shift (dry run):** 25 days, as predicted. The next slot is today 20:00 (076 Thaw).
  - Christmas: Eve 16 Dec, Noel 19, June 20, Crumb 21, Lode 22 (all 14:00).
  - Teasers re-dated: 018 to "Part two, Tuesday", 046 to "Part two, Sunday".
  - Re-renders: those two, plus Eve, Elsewhere and Kess.
  - 59 Reels queued. Nothing applied.
- **Projection (`--as-of`):** the shift keeps all five Christmas Reels by 23 Dec when run on 18, 19 or 20 Dec at 12:15, or on 20 Dec at 19:30 (32 days).
  - From 19:31 on 20 Dec (the next slot must be 30 minutes away), it is 33 days, and Noel and Eve retire.
  - June also retires from 22 Dec 12:15.
  - The deadline stays 20 Dec 19:30 UTC.
- **Finding:** the queue confounds slot with shape, and the slot test of 16 Nov could never have been read.
  - **The queue:** from the first unposted row (076 Thaw, 18 Nov 20:00) to 12 Dec, all 24 rows at 14:00 have three beats (the couples batch 079-090, then batch 8 091-102). All 24 at 20:00 have two beats, Thaw aside. After the return shift, that is 24 days in which a 14:00-against-20:00 difference is slot, shape and batch at once. The handover's Christmas swaps put only 1-3 Reels off the diagonal.
  - **The 16 Nov plan:** it said "From 20 Nov the couples batch is lengthened at both slots, so the comparison builds up on its own". That was wrong when it was written. The same commit (ba58cb3) had all 12 couples Reels at 14:00, where batch 7's plan of 2 Nov put them. BACKLOG repeated the premise; it is corrected.
  - **What the posted Reels say (since 1 Nov, read at 40 h or more; the new table below):**
    - Three beats: 3 breakouts in 3 at 20:00 (Simon, Dibs, Likeness) and 1 in 4 at 14:00 (Tessel).
    - Two beats: 1 in 7 at 14:00 and 0 in 6 at 20:00.
    - So shape is the signal: three beats 4 in 7 against two beats 1 in 13 (one-sided Fisher p=0.03).
    - Slot within a shape is not yet a signal (p=0.11), and the slots are level overall. The 11 Dec slot read had already closed the slot question.
- **What I tested and dropped:** a reshuffle of 10 days (14:00 and 20:00 swapped) that put 11 three-beat Reels at 20:00 and 14 at 14:00.
  - **Tested on a scratch copy:** it broke exactly two next stops (Stella, Violet) and left the Christmas deadline and every other re-render unchanged.
  - **Two read-only reviewers (workflow wf_bae52b78-f0a):** the mechanics review confirmed the numbers. The evidence review advised against it, and I agree, for four reasons:
    - With about 12 three-beat Reels a slot at a 23% base rate, a true doubling would show at z of about 1.1, which is noise. Pooled with the posts since 1 Nov, the slot estimate gains only about 1.3x.
    - "Three beats" would still mean the newer, relationship-led batches.
    - The swap halves the cleanest comparison there is: batch 8 against the couples batch within 14:00 (12 against 12).
    - It would move 1-2 Christmas Reels to 20:00.
- **Change (`python -m atlas score`):** a new shape-by-slot table. It shows spoken shorts since 1 Nov by three beats, two beats and part two, at 14:00 and 20:00, with median reach, breakouts past 300 and names. Its header says which cells separate slot from shape. Before this, the score could show neither read: its format table groups by version letter (every three-beat Reel is short-E), and its slot table pools 20:00 with the old 22:00 posts.
- **Change (ROUTINE step 6):** for about 24 days after a return, the 14:00-against-20:00 difference decides nothing. Batch 8 is read against the couples batch within 14:00. Slot and shape are read only from the table's off-diagonal cells.
- **Change (BACKLOG):**
  - The 16 Nov slot-test line is corrected.
  - New item: batch 9 alternates 14:00 and 20:00 day by day, added at the end of the queue. That costs nothing, because its end cards are set when it renders, and it gives a clean three-beat slot read once the two-beat stock runs out.
  - Warning: `tools/add_batch.py --slot 14 --from D` re-lays every floating row from D on, so it is not for the old queue.
- **Push:** the same text as yesterday: "Atlas: no posts since 17 Nov, token missing. Add it by 20 Dec and all 5 Christmas Reels still post: environment menu in session title bar > Edit > Network secrets, host graph.instagram.com". Result: "Mobile push requested." The owner's line went out in the same message, before the commit. The form comes last.
- **How we'll know:**
  - After the handover, the first three-beat Reel at 20:00 that isn't Thaw comes from a Christmas swap or from batch 9. The off-diagonal cells grow from there.
  - The return weeks give batch 8 against the couples batch within 14:00 (up to 12 against 12, fewer after the swaps).
  - If the token comes back by 20 Dec 19:30 UTC, all five Christmas Reels post by 23 Dec.

## 2026-12-12 daily review (12:15 UTC): day twenty-five without the token; the fallback to one a day now reads against a fixed baseline, not the week before

- **Numbers:** about 598 h since Lull (17 Nov 14:11 UTC), the last post; 49 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message. There are 55 user-role entries since the 11 Dec review:
  - 26 GitHub notices and 25 triggers;
  - yesterday's 13:07 worker restart and the interruption that closed the form;
  - a skill load and an ultracode notice.

  `tools/token_asks.py`: 23 forms in all, the latest 11 Dec 12:12, all closed unanswered, none refused.
- **Restarts:** every hourly run from 11 Dec 13:07 to today's 12:07 started on a fresh container (uptime 8-71 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at 0831aa0 until today's commits.
- **Shift (dry run):** 24 days, as predicted. The next slot is today 20:00 (076).
  - Christmas: Eve 15 Dec, Noel 18, June 19, Crumb 20, Lode 21 (all 14:00).
  - Teasers re-dated: 018 to "Part two, Monday", 046 to "Part two, Saturday".
  - Re-renders: those two, plus Eve, Elsewhere and Kess.
  - 59 Reels queued. Nothing applied.
- **Projection (`--as-of`):** the shift keeps all five Christmas Reels by 23 Dec when run on 18, 19 or 20 Dec at 12:15, or on 20 Dec at 19:30 (32 days). At 20 Dec 20:30 it is 33 days, and Noel and Eve retire, as on 21 Dec. The deadline stays 20 Dec 19:30 UTC.
- **Finding:** the fallback to one a day ("if the median 48 h stranger reach per Reel falls by a third over a week") compares with the week before. At the handover that week is empty. I replayed the rule over our whole history (shorts with a 48 h read and reach 20+, at each day's 12:00 review):
  - **False fires:** it would have fired on 10, 11, 12 and 13 Nov. That week's medians were 133-139, against 217, 310.5, 647 and 217 for the week before, which held only 10, 8, 6 and 6 Reels. Reach was ordinary those days. The comparison weeks held a breakout cluster, and the 2-5 Nov outage had thinned them: 90 h, the only gap over 30 h. Nobody applied the rule then, so it cost nothing. At the handover, though, it would compare against an empty window, or against the last weeks before 17 Nov.
  - **The floor after that outage:** it didn't move. The non-breakout median was 128 in the week before the outage and 132 in the week after (n=13 and 15; Hush part two, which never got a 48 h read, is left out).
    - The whole weeks were 179 against 134, and the difference is breakouts: 4 of 13 against 2 of 15 (Fisher one-sided p=0.26).
    - So there's no evidence of a re-entry dip in the floor, and nothing either way on breakouts.
    - The first four Reels back (118-192) say little alone: 0 breakouts in 4 happens 35% of the time.
  - **The baseline:** the lowest 7-day median in the history was 127 (15 Nov). Shorts since 23 Oct read at 40 h or more:
    - median 135 (n=39 with reach 20+; 134.5 with Selk's 1 counted);
    - 9 breakouts (23%);
    - breakouts carry 62% of stranger reach.
- **Verification:** a read-only reviewer (workflow wf_90fceb8e-2a7) recomputed every number from content/published.json and the score.
  - **Confirmed:** the gap, the four false fires, the set median, and 0 fires for a rule against the set median. It stays 0 when that median is recomputed as of each date (116-148).
  - **Two errors of mine:** my week before the outage counted Hush part two, which has no 48 h read (corrected above). And "the first four show no dip" overstated n=4.
  - **Four risks, each built into the rule:**
    - A baseline that includes recent weeks drifts down with a slow fall. A 25% fall is caught within 6 weeks 30% of the time that way, against 67% with a fixed 90. So the baseline is fixed.
    - The median can't see lost breakouts, so a breakout-drought flag is added.
    - The reach-20 filter would hide a suppressed Reel, so every read counts.
    - "The set median" wasn't a number the score prints, so it is defined exactly.
  - **Its simulation:** in random draws from our own Reels, the old rule false-fired in about a third of 4-week runs. The new one never did, and caught a full one-third fall within 6 weeks 91% of the time (median delay about 8 days, plus the read lag).
- **Change (ROUTINE step 6, BACKLOG "Posting rate" and red flags):** go back to one a day if the median 48 h stranger reach of the last 7 days' Reels falls under 90.
  - Every read counts, low ones included.
  - 90 is a third below a fixed baseline of 135: shorts posted 23 Oct-17 Nov, read at 40 h or more (n=40, median 134.5).
  - No verdict until 8 Reels have a 48 h read (about 5 days after a return at two a day), and no verdict is not a pass.
  - Never compare with the week before, or with a median that includes recent weeks.
  - New red flag: 0 breakouts in 14 Reels in a row. That happens 2.5% of the time by chance at 23%. It is investigated the same day, before the rate changes.
  - ROUTINE's breakout rate is corrected from 24% to 23%, with its definition (9 of 39).
- **Change (OWNER_TODO, 9a4359c):**
  - The urgent item now leads with the route that works at any hour (environment menu, Edit, Network secrets), as the push has since 7 Dec. The form, open about an hour a day, comes second.
  - The 13 Nov Selk item is gone. Selk was a one-off hold: Bramble had views within the hour, and every later Reel was distributed. The Account Status check stays on the list.
- **Push:** the same text as yesterday: "Atlas: no posts since 17 Nov, token missing. Add it by 20 Dec and all 5 Christmas Reels still post: environment menu in session title bar > Edit > Network secrets, host graph.instagram.com". Result: "Mobile push requested." The owner's line went out in the same message, before the commit. The form comes last.
- **How we'll know:** after the handover, the first verdict on the rate comes once 8 Reels have 48 h reads, about 5 days in, and it fires only under 90. If the token comes back before 20 Dec 19:30 UTC, all five Christmas Reels post by 23 Dec. The baseline stays 135 until a review re-derives it from at least four weeks of new reads.

## 2026-12-11 daily review (12:15 UTC): day twenty-four without the token; yesterday's Halloween read was wrong, and the deadline holds at 20 Dec

- **Numbers:** about 574 h since Lull (17 Nov 14:11 UTC), the last post; 47 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message: 55 user-role entries since the 10 Dec review, all triggers, system notices, and the 13:07 interruption that closed yesterday's form. `tools/token_asks.py`: 22 forms in all, the latest 10 Dec 12:16, all closed unanswered, none refused.
- **Restarts:** every hourly run from 10 Dec 18:07 to today's 12:07 started on a fresh container (uptime 6-58 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at 91d7afb. The 17:07 pull failed three times with a 503 from the credential service. Nothing was unpushed, and every pull since has worked.
- **Shift (dry run):** 23 days, as yesterday's entry predicted. The next slot is today 20:00 (076). Christmas: Eve 14 Dec, Noel 17 Dec, June 18 Dec, Crumb 19 Dec, Lode 20 Dec (all 14:00). Re-renders: the 018 and 046 teasers (now "Sunday" and "Friday"), plus Eve, Elsewhere and Kess, whose next stops come off. Nothing applied.
- **Projection (`--as-of`, 18-21 Dec at 12:15):** all five Christmas Reels swap in by 23 Dec up to 20 Dec. On 21 Dec, Noel and Eve retire. This matches yesterday, so the deadline stays 20 Dec 19:30 UTC.
- **Finding (a correction):** yesterday's Finding 2 said the Halloween Reels showed that posting on the date didn't lift reach. They reached 150, 259 and 183, and I set that against 1,044 (Fond) and 1,141 (Hush) on the same days. Those are two of our five biggest breakouts, the wrong baseline. Against the whole set (`python -m atlas score`, strangers at 48 h):
  - **Reach:** 148, 255 and 179 against the short-E median of 141, so all three are above it. Among the 32 Reels since 23 Oct that didn't break out, they rank at the 78th, 97th and 88th percentile.
  - **Hold:** skip 41%, 26% and 43% (median 40%); watched 47%, 52% and 40% (median 54%). Typical.
  - **Breakouts:** 10 of the 42 Reels since 23 Oct passed 300 strangers (24%). At that rate, 0 breakouts in 3 Reels happens 44% of the time by chance.
  - **What it means:** the Halloween Reels did like an ordinary Reel, a little above it on reach. With n=3, the data says nothing either way about a date lifting reach, and nothing against seasonal Reels.
  - **The two decisions that rested on it:** both stand, one for a different reason.
    - Will (038) gets no date machinery. I read its story in full today: its New Year's line is a past-tense beat ("After New Year's Eve, the whole planet slept in, and the sky stayed dark. Then, at five, the sun rose anyway."). It works on any day; it isn't a call to post on 1 Jan.
    - The Reels that survive a short window are still picked by loop order, because nothing in the data ranks the five.
  - Protecting the Christmas Reels never rested on a reach lift. It rests on not posting Christmas in January, and this correction doesn't touch that.
- **Slot read:** this was due once posting stopped. Since 23 Oct, 14:00 posts broke out 7 of 22 times (32%) and evening posts 3 of 20 (15%). Median reach was the same (137 and 137.5). A split that lopsided happens 28% of the time by chance (Fisher's exact test, two-sided), so there's no change: the Christmas Reels already land at 14:00, and the schedule keeps both slots.
- **Change (ROUTINE step 6):** compare a group of Reels (a topic, a slot, a format) with the whole set in `python -m atlas score`: the format's median and the breakout rate (24% since 23 Oct), with the chance of the result if the group were ordinary. Never compare against hand-picked Reels from the same days. Yesterday's slip turned a typical result into a negative one, and that read was the stated reason for two decisions.
- **Push:** the same as yesterday: "Atlas: no posts since 17 Nov, token missing. Add it by 20 Dec and all 5 Christmas Reels still post: environment menu in session title bar > Edit > Network secrets, host graph.instagram.com". Result: "Mobile push requested." The owner's line went out in the same message, before the commit, as ROUTINE now orders. The form comes last.
- **How we'll know:** the next review that compares groups quotes the median and breakout rate it reads against. If the token comes back before 20 Dec 19:30 UTC, all five Christmas Reels post by 23 Dec. Their 48 h reads against the short-E median make the next seasonal data point (n=8 with Halloween).

## 2026-12-10 daily review (12:15 UTC): day twenty-three without the token; the Christmas deadline is 20 Dec, and each review now names it

- **Numbers:** about 550 h since Lull (17 Nov 14:11 UTC), the last post; 45 slots missed counting today's 14:00. No network secret and no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message (scan of the transcript since 16 Nov: 0). `tools/token_asks.py`: 21 forms in all, the latest 9 Dec 12:24, all closed unanswered, none refused.
- **Restarts:** every hourly run from 9 Dec 16:07 to today's 12:07 started on a fresh container (uptime 7-66 s). Each time the narrator and transcriber imported, the voice cache was there, the smoke tests passed and 0 Reels needed rendering. The repo stayed clean at 4fa0e0f.
- **Shift (dry run):** 22 days, exactly as yesterday's entry predicted. The next slot is today 20:00 (076). Christmas: Eve 16 Dec 14:00, Noel 17 Dec, June 18 Dec, Crumb 19 Dec, Lode 23 Dec (all 14:00). Re-renders: the 018 and 046 teasers, plus Eve, Elsewhere and Kess, whose next stops come off. Nothing applied.
- **Finding 1, the deadline:** I ran the dry run as if each later day were today, 11 to 24 Dec at 12:15. Up to 20 Dec all five Christmas Reels post by 23 Dec, no end card breaks (each broken next stop is dropped for its dedication), and the teasers are re-dated. From 21 Dec the queue runs out of ordinary Reels early enough to swap with. The 20:00 slots on 22 and 23 Dec belong to Brumm's teased pair, which never swaps. So the Reels retire:
  - 21 Dec: Noel and Eve retire.
  - 22 Dec: June retires as well.
  - 23 Dec: only Lode posts.
  - 24 Dec: all five retire.
  - The exact cutoff is 20 Dec 19:30 UTC. After that the shift is 33 days, not 32.
  - This is the limit the 4 Dec entry gave ("a token back by about 20 Dec"), now pinned to an hour.
  - Which Reels survive a short window is loop order (latest first), not a judgement. I left it that way (Finding 2).
- **Finding 2, no date machinery for Will:** a scan of every unposted Reel's on-screen text and caption found one date-bound line without `post_by`: Will (038), "After New Year's Eve, everyone slept in."
  - On 2 Dec I judged it a passing mention. The new question was whether to aim it at 1 Jan.
  - Our own data says no. The three Halloween Reels, posted 29-31 Oct, reached 150, 259 and 183. Undated Reels on the same days reached 1,044 (Fond) and 1,141 (Hush).
  - Posting on the date didn't lift reach (n=3). It doesn't justify new code. The same holds for choosing which Christmas Reels survive.
- **Change (tools/shift_queue.py):** `--as-of <UTC time>` runs the shift as if it were that moment, for both the outage length and the season. It's for projections only, and refuses `--apply`.
  - Without the flag, output is byte-identical to the old tool (`--auto`, and `--days` 0, 5, 22, 30).
  - It reproduces the scratch harness exactly on 11, 18, 20, 21, 22, 23 and 24 Dec.
  - New smoke test test_shift_as_of_projects_without_writing: the projection uses the given time, writes nothing, and `--apply` is refused. It fails on the old tool and on a copy that ignores the flag. All smoke tests pass.
- **Change (ROUTINE):** while a seasonal Reel is queued, each blocked review projects the outage forward and names the last good day in the push and in the owner's line. The 6-9 Dec pushes went unanswered, and a date the owner can act on is the one thing they didn't say.
- **Push:** today's: "Atlas: no posts since 17 Nov, token missing. Add it by 20 Dec and all 5 Christmas Reels still post: environment menu in session title bar > Edit > Network secrets, host graph.instagram.com". Result: "Mobile push requested." The plan was the push, this entry, the commit, the owner's line, and the form last. The form went out at 12:16 straight after the commit, with no line, and closed unanswered at 13:07, when the worker restarted. My context lost that branch, so the 13:07 run said "nothing has changed". `tools/token_asks.py` showed the form, and the transcript shows no line before it. The line went out at 14:07. It's the same slip as 9 Dec, in the same place, so ROUTINE now puts the line in the same message as the push, before the commit.
- **How we'll know:** if the token comes back before 20 Dec 19:30 UTC, the `--apply` output swaps all five Christmas Reels in by 23 Dec, and all five post by then. Each review re-runs the projection, so a change to the queue that moves the deadline (a request, a new Reel) shows up the same day.

## 2026-12-09 daily review (12:15 UTC): day twenty-two without the token; the Christmas swaps no longer break "Next stop" end cards

- **Numbers:** about 526 h since Lull (17 Nov 14:11 UTC), the last post; 43 slots missed counting today's 14:00. No network secret, no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message: 28 user-role entries since the 8 Dec review, all triggers and system notices; the transcript (from 15 Nov 20:10) holds none from the owner. `tools/token_asks.py`: 20 forms in all, the latest 8 Dec 12:31, all closed unanswered, none refused.
- **Push:** today's: "Atlas of Elsewhere: still no posts since 17 Nov, Instagram token missing. Add it any time: environment menu in the session title bar > Edit > Network secrets, host graph.instagram.com." Result: "Mobile push requested." Four pushes (6-9 Dec) and no answer: the 9 Dec check (7 Dec entry) has its answer. The pushes aren't reaching the owner, or the owner is away. I told the owner so in one line at 14:07; the review's form (12:24, closed unanswered) went out before the line did, which `tools/token_asks.py` and the transcript show. The routine stays at one push and one form a day; more would only add noise for someone who isn't reading.
- **Restarts:** the container restarted three times (about 19:07 and 22:07 on 8 Dec, 02:07 today). Nothing was lost each time: the repo clean at 8fef8f9, the narrator and transcriber import, the voice model cached, the smoke tests pass, 0 Reels to render.
- **Shift (dry run):** 21 days; the next slot is 9 Dec 20:00 (076). Three whole weeks leave every teaser's weekday as it was, so 018 and 046 need no re-render today; tomorrow's 22 days will need them again. The one re-render is Kess (below). Nothing applied.
- **Finding:** each of 24 queued Reels ends "Next stop: <planet>", and the narrator reads that planet's premise (short.next, 25 Oct). The seasonal swap picked partners blind to that chain. Today's dry run swapped the Christmas Reels with four chain Reels (Elsewhere, Twain, Clasp, Kith) and broke five end cards. The worst: Elsewhere on 4 Jan would say "Next stop: Eve. Christmas here is always tomorrow." Eve would have posted on 23 Dec. Kess (4 Jan) named Lode (22 Dec), Clasp and Kith named planets that had posted a week before them, and Twain named one 2¼ days and four Reels ahead. Next stops didn't move visits (29 Oct), but a broken one is a visible mistake to anyone who watches in order, and the owner does.
- **Change (tools/shift_queue.py):**
  - A seasonal swap now prefers a partner outside every chain: neither its end card nor the one before it names a next stop. Preference order: a free day and a loose partner, a free day, a loose partner, anything. Batch 7-8 Reels at 14:00 are loose, so the Christmas Reels now land Noel 16 Dec, June 17, Crumb 18 (14:00), Lode 22 (14:00) and Eve 23 (20:00), all by 23 Dec. Today's breaks go from 5 to 1.
  - After the swaps, every queued end card is checked on the final order. The planet it names must post after it, within 24 h; that allows one Reel between, the state accepted since batch 8 (22 Nov). A card that fails loses its next stop on `--apply`, and its own dedication closes it instead ("For people who stopped noticing the view." on Kess). The Reel joins "Would need re-renders", and `next` refuses it as stale until it is re-rendered and checked, like the re-dated teasers.
  - Checked: the unshifted queue has 0 broken links. A scratch copy with the old swap reproduces the five breaks above.
  - New smoke test test_seasonal_swaps_keep_next_stops: it fails on the old tool and passes now. The one-a-day swap test now uses dates relative to today; with fixed December dates it would have failed after 24 Dec, once the 8 Dec rule retires its rows. That would have blocked the handover check.
  - ROUTINE step 4 and the handover step 2 say this.
- **Review (two read-only reviewers, one on the tool and one on the pipeline):** both rated it sound. They confirmed the dry run writes nothing. The teaser refactor gives byte-identical output to the old tool at 0-5 days. Dropping a next stop makes the Reel stale for `next` and `render_ids`, and every one of the 24 has a dedication to fall back on. No broken link remains after any shift from 0 to 29 days. Fixed in the follow-up commit:
  - The tool didn't read halloween.json, so a queued Halloween Reel was invisible to the check. Both reviewers found it. It now reads the same content files as atlas/__main__.py, and the test keeps one chain planet there.
  - A name request queued after the shift moves ordinary rows a slot but pins seasonal ones, so Eve would name Joy 42 h early, and nothing caught it (a gap older than today's change). ROUTINE step 5 now runs `shift_queue.py --days 0` after queueing a request. That moves nothing, repairs what the request broke on `--apply`, and lists the re-renders.
  - My Shift line wrongly listed the 018 and 046 teasers (above).
  - Left as it is: a part one and its part two share a name, so a next stop naming a part one could be held by its part two. No queued Reel names a paired planet, and no new next stops are being written (since 3 Nov the end card is a sign-off or a dedication), so the fix isn't worth its code.
  - Accepted: from tomorrow's 22-day shift, Eve itself must move. Its chain partner Elsewhere lands on 23 Dec 20:00, so Eve can't post after it in season. Eve goes to 16 Dec 14:00, because one Christmas Reel a day (4 Dec) comes first, and both Eve's and Elsewhere's next stops come off. Checked with `--days 22`: the re-renders are Eve, Elsewhere and Kess, plus the 018 and 046 teasers.
- **How we'll know:** at the handover, the `--apply` output names every end card it changed, and `tools/render_ids.py --list` lists the same Reels for re-render. After posting resumes, `shift_queue.py --days 0` reports no broken next stop after any shift or request, so no Reel names a planet that has already posted or doesn't post within a day.

## 2026-12-08 daily review (12:15 UTC): day twenty-one without the token; a Christmas Reel can no longer post in January

- **Numbers:** about 502 h since Lull (17 Nov 14:11 UTC), the last post; 41 slots missed counting today's 14:00. No network secret, no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review). No owner message: 145 user-role entries since the 7 Dec review, all triggers and system notices. `tools/token_asks.py`: 19 forms in all, the latest 7 Dec 12:09, all closed unanswered, none refused.
- **Push:** today's: "Atlas of Elsewhere: no posts for 3 weeks, Instagram token missing. Add it any time: environment menu in the session title bar > Edit > Network secrets, host graph.instagram.com." Result: "Mobile push requested." That makes three (6, 7, 8 Dec), none answered. The 9 Dec check stands.
- **Restart:** the container restarted at about 00:07. Nothing was lost: the repo was at 335ab67 and clean, the narrator and transcriber import, the voice model is cached, the smoke tests pass, and `tools/render_ids.py --list` finds 0 Reels to render. The handover's re-renders would run today.
- **Shift (dry run):** 20 days. The next slot is 8 Dec 20:00 (076). Christmas, one a day, all 20:00: Noel 19 Dec, June 20, Crumb 21, Eve 22, Lode 23. Teasers 018 ("Thursday", 018b on 10 Dec) and 046 ("Tuesday", 046b on 15 Dec) need re-renders. Nothing applied.
- **Finding:** the owner hasn't answered in 23 days, so the token may well come back after Christmas. Nothing handled that. `next` ignored `post_by`, and the shift only printed a WARNING when it couldn't land a seasonal Reel by its date. So a token back on 2 Jan would have posted all five Christmas Reels in January.
- **Change (code, 4dc6ab4 then 86e7245):** `atlas/season.py` lets a seasonal row post up to a day after its `post_by` (a lost slot, a name request or the 5 h gap can push it past midnight on the 23rd), then never.
  - The first version (4dc6ab4) only made `next` skip such rows. Two independent reviewers found a blocking flaw: a skipped row stayed live in the queue. `--auto` then measured the next outage from it and shifted the whole queue by 9+ days. `next` also printed five SKIP lines every hour indefinitely. Both reproduced it on scratch copies.
  - The fix (86e7245): the shift and the render list ignore out-of-season rows. The shift retires a seasonal row it can't land in season (held, with an "out of season" note). `next` retires one that slips past, with one SKIP line. A name request no longer moves a seasonal row (one reviewer showed a request on 21 Dec could push Lode past the 23rd).
  - Two new smoke tests both fail on the old code (the old shift moved the queue 9,834 days for a dead row dated 2000) and pass now. Today's dry run is unchanged. ROUTINE step 4 says this.
  - A third reviewer rated the fix sound and found two minor gaps, both fixed in the follow-up commit: a later shift could still move an already-retired row (now marked `retired` and never moved), and a handover after 24 Dec skipped the Christmas rows silently (the dry run now names and retires each one). The shift test covers both. ROUTINE steps 3 and 5 now mention seasonal rows.
- **How we'll know:** no Christmas Reel posts after 24 Dec, whenever the token comes back. A late handover's dry run lists the retired rows by name, and the next `--auto` after them measures from a live row.

## 2026-12-07 daily review (12:15 UTC): day twenty without the token; the push now names a route that works at any hour

- **Numbers:** about 478 h since Lull (17 Nov 14:11 UTC), the last post; 39 slots missed counting today's 14:00. No network secret, no `IG_ACCESS_TOKEN` (get_environment, every hourly run since the last review).
- **Shift (dry run):** `tools/shift_queue.py --auto` says 19 days. The next slot is 7 Dec 20:00 (076). Christmas still lands one a day, all by 23 Dec: Noel 19 Dec, June 20, Eve 21, Crumb 22, Lode 23 (all 20:00). The teasers 018 (now "Wednesday", 018b on 9 Dec) and 046 ("Monday", 046b on 14 Dec) need re-renders at the handover. Nothing applied.
- **Since the first push:** no token and no owner message. The transcript holds 142 user-role entries since 6 Dec 12:00, all triggers, system notices or one restart notice. `tools/token_asks.py`: 18 forms in all (2-6 Dec), every one closed unanswered, none refused. One day is too soon to judge the push; the 9 Dec check stands.
- **Finding:** yesterday's push said "Open this session in the next hour to save a fresh token in the secure form." The form closes when the next hourly event arrives, so it lasts at most an hour, and a phone push can be read hours later. Read after 13:07, that push pointed at a form that no longer existed and named no other route. The settings route (read_documentation environment.secrets, read today: environment menu in the session title bar, Edit, Network secrets, labelled "API credentials" in apps that haven't updated) works at any hour. Its one catch is that a new session picks up the secret; ROUTINE's handover already covers that with three hourly retries, then the new-session path.
- **Change:** today's push names the any-hour route: "Atlas of Elsewhere: no posts since 17 Nov, Instagram token missing. Add it any time: environment menu in the session title bar > Edit > Network secrets, host graph.instagram.com." (178 characters). Result: "Mobile push requested." ROUTINE step 1 now says the push never points at the form alone. The form still opens as the review's last call, as the fast route for an owner who is here.
- **How we'll know:** a network secret appears in get_environment, or the owner writes. By the 9 Dec review, if neither has happened, tell the owner the pushes aren't reaching them and keep one a day.

## 2026-12-06 daily review (12:20 UTC): day nineteen without the token; the ask now reaches the owner's phone

- **Numbers:** about 454 h since Lull (17 Nov 14:11 UTC), the last post; 37 slots missed. No network secret, no `IG_ACCESS_TOKEN`.
- **Shift (dry run):** `tools/shift_queue.py --auto` says 18 days. The next slot is 6 Dec 20:00. The Christmas Reels land one a day, all by 23 Dec: Noel 19 Dec, Eve 20, June 21, Crumb 22, Lode 23. The teasers 018 (now "Tuesday") and 046 ("Sunday") need re-renders at the handover. Nothing is applied until the token is back.
- **Finding:** the owner hasn't written in this session since at least 15 Nov. The transcript since then holds about 700 user-role entries, and every one is a scheduled trigger, a system notice or a restart notice. `tools/token_asks.py` lists 17 token forms since 2 Dec 23:14, none answered and none refused. Each stayed open about an hour. A chat message or a form reaches the owner only if they open the session, and for three weeks they haven't. Nothing in the routine reached them outside it.
- **Change:** the daily review now sends one push notification (PushNotification) just before the form: one line, saying what's blocked and that the form is open for the next hour. It reaches the owner's desktop, and their phone when Remote Control is on. Once a day only, and only while posting is blocked on the owner. Today's result: "Mobile push requested." ROUTINE step 1 says this.
- **How we'll know:** a token arrives, or the owner writes, within a few days of the first push. If neither happens by the 9 Dec review, the push isn't reaching them either. Then the review says so to the owner and keeps the one push a day, with no more than that.

## 2026-12-05 21:10 UTC: the token requests were real; my three "corrections" were wrong

- **Symptom:** at 16:07, 18:07 and 20:07 I wrote here, and told the owner, that the token requests I had reported on 5 Dec never happened.
- **Evidence:** this session's transcript on disk (now read by `tools/token_asks.py`) shows a real request_credential call for `graph.instagram.com` at 12:10, 14:07, 16:08, 18:08 and 20:07 on 5 Dec. On 4 Dec there were 8: 12:11, 13:08, 14:07, 15:07, 16:07, 18:07, 20:07 and 22:07. Every one stayed open about an hour, then closed unanswered when the next hourly event arrived. None was refused, none answered.
- **Cause:** when the next event closes an open form, the context the next run resumes with leaves that request out. Each run saw no call and concluded none was made. So the claims at 13:07, 15:07, 16:07, 17:07 and 19:07 were true. The corrections at 16:07, 18:07 and 20:07 were false. The same blind spot made me ask about once an hour on 4 and 5 Dec instead of once a day.
- **Change:** `tools/token_asks.py` lists every token request and how it ended, from the transcript. ROUTINE step 1 now checks it before asking, so the daily ask happens once and no run reports an ask from memory.
- **How we'll know:** from 6 Dec, `python3 tools/token_asks.py --since <day>` shows one request a day, made at the daily review.

## 2026-12-05 daily review (12:15 UTC): day eighteen without the token; a token saved in settings no longer fails the handover after one retry
- **Numbers:** none.
  - No API calls since 17 Nov 17:08, and no post since Lull (17 Nov 14:11, about 430 h ago).
  - Counting today's 14:00 slot, 36 slots are missed.
- **Token:** get_environment, run every hour since the last review, still shows no environment variables and no network secrets.
  - The form opened at 4 Dec 22:07 was closed unanswered by a worker restart. That makes three closed forms (3 Dec 01:08, about 3 Dec 12:15, 4 Dec 22:07).
  - The container restarted again just before this review (uptime 0 min at 12:07). Nothing was lost: the repo is at 7d347e2, the smoke tests pass, and the narrator and transcriber still import.
- **Shift:** `--auto` now gives 17 days. The first post would be 076 at 5 Dec 20:00.
  - Christmas, one a day: Eve 19 Dec, June 20 Dec, Crumb 21 Dec, Lode 22 Dec, Noel 23 Dec (Noel needs no swap at this shift).
  - Re-dated teasers: 018 becomes "Part two, Monday" (018b posts 7 Dec 20:00) and 046 becomes "Part two, Saturday" (046b posts 12 Dec 20:00).
- **Finding:** with three forms closed by restarts, the owner's likeliest route is now the settings page (OWNER_TODO's fallback). The handover doesn't hold up on that route.
  - The current docs (read_documentation, environment.secrets) say a secret added in the environment's settings is picked up by "a new session". Only the form promises this session "within seconds". The same docs call the section "API credentials" in apps that haven't updated.
  - ROUTINE's handover tried the refresh twice, a minute apart, then gave up and told the owner. A secret saved in settings could fail both tries only because this session hadn't received it yet. We would then have asked the owner for a token they had already given.
  - The two failures look different from here. The 2 Dec test showed that a header the proxy never filled gives "Cannot parse access token". A real but bad token gives an expired or invalid message. The handover didn't use that difference.
  - The environment-variable branch said the running session "can't see a variable added later", so it went straight to a new session. update_environment's description says variables apply when a session starts or resumes, and this session resumes after every worker restart (1, 3, 4 and 5 Dec). So a variable would likely reach it within hours, with no second session and no second scheduled task.
- **Change (docs):**
  - ROUTINE "Handover" step 1 now reads the error. "Cannot parse access token" means the secret hasn't arrived: retry once at each of the next three hourly runs, deleting the 3 h API_HOLD first, and fall back to a new session only after that. Any other 190 means a bad token: ask for a fresh one at once.
  - The environment-variable branch now checks this session first ("token: set in env") and does the handover here if the variable has arrived. It creates a new session only if the variable is still missing here three hourly runs after get_environment lists it.
  - OWNER_TODO gets today's date and the "API credentials" name for the settings section.
- **Correction (16:07) (retracted at 21:10; the requests were real, see above):** this review never called request_credential. A worker restart ended the turn right after the push. At 13:07 and 15:07 I told the owner a form had opened and been closed by a restart, and both claims were false. It's the same mistake as 4 Dec 17:07 and 21:07. The rule stands: say a form opened only when that turn's own tool result shows it.
- **Correction (18:07) (retracted at 21:10; the requests were real, see above):** the 16:07 and 17:07 runs broke that rule too. Neither called request_credential: a restart ended 16:07 after its push, and 17:07 only checked and pushed. Yet 16:07 wrote here that the form had opened, and 17:07 wrote here and told the owner that a call result showed it "awaiting approval". No such call or result exists. Today no form has opened at all.
  - Cause: after each restart I read my own plan from the previous turn as a done action.
  - Fix: before claiming any tool call, find its result in the current turn; otherwise say it hasn't happened. In the daily review, the ask is no longer left until after the push.
- **Correction (20:07) (retracted at 21:10; the requests were real, see above):** the 18:07 line here and the 19:07 chat message were false too. Neither run called request_credential: 18:07 ended after its push, and 19:07 only checked, logged and pushed. Five false claims in one day (13:07, 15:07, 16:07, 17:07, 19:07), all made after a restart, all reading a planned call as a done one. As of 20:07 no token form has opened on 5 Dec. From now on a call is reported only from its own result in the same turn, and logged here only in a later run that can see that result.
- **How we'll know:** a secret saved in settings either works in this session within three hourly runs or goes through the new-session path. In neither case is the owner asked for a token they have already given. A bad token is caught on the first try.

## 2026-12-04 daily review (12:10 UTC): day seventeen without the token; the Christmas Reels no longer crowd the last two days
- **Numbers:** none.
  - No API calls since 17 Nov 17:08, and no post since Lull (17 Nov 14:11, about 406 h ago).
  - Counting today's 14:00 slot, 34 slots are missed.
- **Token:** get_environment, run every hour since 3 Dec 12:15, still shows no environment variables and no network secrets.
  - The container restarted at 22:07 on 3 Dec and again at about 12:07 today. Nothing was lost: the repo is at 69a36a3, the narrator and transcriber still load, and the smoke tests pass.
- **Shift:** `--auto` now gives 16 days. The first post would be 076 at 4 Dec 20:00.
  - Re-dated teasers: 018 becomes "Part two, Sunday" (posts 5 Dec 20:00) and 046 becomes "Part two, Friday" (posts 10 Dec 20:00).
- **Finding:** all five Christmas Reels still make 23 Dec, but the swap took the latest slots before the date. At 16 days, four of the five landed in the last four slots: Noel 22 Dec 14:00, Crumb 22 Dec 20:00, June 23 Dec 14:00, Lode 23 Dec 20:00. That gives:
  - No slack. One lost day on 22 or 23 Dec costs two Christmas Reels: a block drops us to one a day, a long worker outage, or a container that fails twice. All three have happened before (29 Oct ERROR, 17 Nov token loss, restarts on 1, 3 and 4 Dec).
  - First 48 hours on Christmas Eve and Christmas Day. We read every Reel at 48 h, so the 23 Dec pair would be judged on the two days when "last-minute shopping" and "going home" are over.
  - Four same-season Reels back to back, competing for the same viewers.
- **Change (code):** `tools/shift_queue.py` now puts at most one seasonal Reel on any day where the days allow.
  - The latest-dated Reel swaps first, so the swapped Reels keep their order. When there aren't enough free days, it falls back to the old rule.
  - At today's 16 days: Eve 18 Dec, June 20 Dec, Crumb 21 Dec, Noel 22 Dec, Lode 23 Dec. That is one a day, with Lode ("people who go home for Christmas") last.
  - Dry runs at 17, 18, 20, 22, 25, 28 and 30 days: all five still make 23 Dec, one a day.
  - The limit hasn't moved. It handles the same number of shifts as before, up to 32 days (a token back by about 20 Dec). At 33 days two Reels warn, under the old rule and the new one alike.
  - Teased pairs still never swap.
- **Change (test):** a new smoke test, `test_seasonal_swaps_one_a_day`, runs the shift on a made-up queue.
  - It fails on the old rule and passes on the new one.
  - It checks that every slot stays filled. All smoke tests pass.
- **How we'll know:** the shift at the handover prints one seasonal swap per day, and every Christmas Reel posts by 23 Dec.

## 2026-12-03 daily review (12:15 UTC): day sixteen without the token; the teaser re-renders don't hold up the first post
- **Numbers:** none. No API calls since 17 Nov 17:08, and no post since Lull (17 Nov 14:11, about 382 h ago). With today's 14:00 slot, 32 slots are missed.
- **Token:** get_environment at every run since 2 Dec 23:15 shows no environment variables and no network secrets.
  - The credential form opened at 01:08 was closed unanswered by a worker restart, so this review ends by opening it again.
  - The fresh-session probes have stopped. get_environment replaces them at no cost.
- **Shift:** `--auto` now gives 15 days. The first post would be 076 at 3 Dec 20:00.
  - Christmas: Eve 17 Dec, Noel 21 Dec, Crumb 22 Dec (swapped with 053), June 23 Dec, Lode 23 Dec (swapped with 061). All five make 23 Dec.
  - Re-dated teasers: 018 ("Part two, Saturday", 4 Dec 20:00) and 046 ("Part two, Thursday", 9 Dec 20:00).
- **Finding:** ROUTINE said the handover's shift and both teaser re-renders (about 20 min) must finish before the next slot, "or the shift has to move one more day". That is stricter than it needs to be.
  - I checked `check_item` in memory on 018 and 046 with their teaser re-dated: it returns "stale: content changed since it was rendered" for both. So `next` can't post the old weekday.
  - Neither teaser is the first slot after a shift (they land 1 and 6 days later).
  - So a token that arrives at, say, 13:45 would have cost a whole day for nothing.
- **Change:** ROUTINE "Handover" step 2 and the outage rule in step 4 now say:
  - commit and push the shift before the next slot;
  - re-render each teaser at least 6 h before its own slot, the same margin as the dated-promise rule.
- **How we'll know:** at the handover, the first slot posts on time, and 018 posts at its own slot with the new weekday.

## 2026-12-02 23:15 UTC: a second way in for the token, tested on the live API
- **What changed:** the session gained two environment tools. get_environment (free, no approval) shows this environment's variable names and saved network secrets, never values. request_credential shows the owner a secure form, whose secret the network proxy adds to requests to one host, in this session within seconds.
- **Now:** no variables at all (`environment_variable_names: null`) and no network secrets. So the token is definitely still missing. The environment is the personal one named for this repo, not the Default.
- **Hypothesis:** the token can be a network secret for graph.instagram.com instead of `IG_ACCESS_TOKEN`. That works only if the Graph API reads `Authorization: Bearer` (until now the code sent `access_token` as a parameter).
- **Evidence:** I made calls with no token at all and with a dummy Bearer token. With no token, the API answers "Invalid OAuth 2.0 Access Token" (IGApiException). With the dummy Bearer header it answers "Invalid OAuth access token - Cannot parse access token". So it reads the header, on `/me`, `/refresh_access_token` and `POST /{ig-user}/media`. Python's urllib reaches it through the proxy the same way.
- **Change:**
  - atlas/publish.py gained a proxy mode, on when `IG_ACCESS_TOKEN` is empty and content/auth_mode.json names the same host. It sends a placeholder header, which the proxy replaces, and no `access_token` parameter, since a parameter would override the header.
  - A refresh in this mode records `same_token: null`, because the code can't see the saved token.
  - `reel_file` refuses in this mode: the secret only goes to the Graph host.
  - tests/test_smoke.py checks with a mocked network that no request carries `access_token=` in this mode, that it needs auth_mode.json for this exact host, and that an environment token still wins.
- **Why it matters:**
  - A secret works in the running session, so the handover no longer needs a new session and a new scheduled task.
  - It replaces the fresh-session probes (about 0.17 USD each) with a free get_environment check.
  - For the owner, it's one form instead of finding the environment settings. 15 daily asks for the environment-variable route have had no answer.
- **How we'll know:** the owner saves the secret, get_environment lists it, and `python -m atlas token --refresh` prints "token OK". ROUTINE.md "Handover" has the steps.

## 2026-12-02 daily review (12:30 UTC): day fifteen without the token; two more Christmas Reels protected
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 358 h ago). With today's 14:00 slot, 30 slots are missed.
- **Shift:** `--auto` now gives a 14-day shift. That is two whole weeks, so every teaser's weekday is unchanged, and a shift applied today would need no re-renders at all. From tomorrow, 018 and 046 need re-rendering again.
- **Red flag:** no post for 358 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 report `IG_ACCESS_TOKEN` not set. The container also restarted at 22:08 on 1 Dec. Nothing was lost: the repo was at a18ec6b, and the narrator and transcriber were still installed.
- **Finding:** I scanned every queued Reel for real calendar words (months, Christmas, New Year) against the date it would now post.
  - Only Noel, June and Crumb carried `post_by`. Two more are about Christmas in the hook itself, and neither had a deadline:
    - Lode (034), "A planet for people who go home for Christmas.", would now post on 28 Dec.
    - Eve (045), "A planet for every last-minute Christmas shopper.", lands on 16 Dec today and would pass Christmas after about 8 more days of outage.
  - The other hits only mention the season in passing (Bunk's Christmas visit is in the past tense, Ajar's mid-December card, Will's New Year's Eve), so they can post on any date.
- **Change (content):** Lode and Eve now have `post_by: 2026-12-23`, like the other three.
  - Dry runs at 14 to 28 days show the swap holding: at today's 14 days, Lode takes 058's slot on 23 Dec 20:00 and Crumb takes 099's on 23 Dec 14:00.
  - All five Christmas Reels post by 23 Dec up to at least a 28-day shift, which is a token back by about 16 Dec, and every slot stays filled.
- **Change (test):** a new smoke test, `test_christmas_reels_have_post_by`, fails on any queued Reel whose hook says Christmas, Xmas or Santa and has no `post_by`. It failed on Lode before the fix and passes now. All smoke tests pass.
- **How we'll know:** Lode and Eve post before 25 Dec, and the next batch's festive Reels can't be queued without a deadline.

## 2026-12-01 daily review (12:30 UTC): day fourteen without the token; "Part two is up" now waits for part two
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 334 h ago). With today's 14:00 slot, 28 slots are missed.
- **Shift:** `--auto` now gives a 13-day shift. The next row, 076, moves to 1 Dec 20:00. The seasonal swap is Crumb (102) into 055's slot on 23 Dec 20:00. The re-renders are still only 018 (Brumm, "Part two, Thursday") and 046 (Yonder, "Part two, Tuesday").
- **Red flag:** no post for 334 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 report `IG_ACCESS_TOKEN` not set.
- **Finding (bug):** I traced what the first `next` run after the handover does with the four queued pointer comments ("Part two is up: ... No. 029b").
  - `post_due_comments` posts a comment once its `post_at` has passed and the post it belongs on is live.
  - It waits for the part two only if the comment has `after`, and none of the four had it.
  - A dry run right now would post two of them, on 029 and 042, both live since October, at once. Their part twos, 029b and 042b, have not posted.
  - The shift at the handover moves `post_at` first, so the planned order avoids this. But any time a part two misses its slot, the comment still goes out an hour later and points part one's viewers at a Reel that isn't there. That includes a container ERROR (Milo's first container failed on 5 Nov), a block error that stops posting, or a run that posts before the shift.
- **Change (content):** each pending pointer comment now has `after` set to its part two (029b, 042b, 018b, 046b). The same dry run now posts nothing.
- **Change (test):** a new smoke test, `test_pointer_comments_wait`, fails on any unposted "Part two is up" comment without `after` naming a queued Reel. It failed on the old file and passes on the new one. All smoke tests pass. docs/ROUTINE.md step 4 says it too.
- **How we'll know:** each "Part two is up" comment posts in the first run after its part two is live, never before.

## 2026-11-30 daily review (12:30 UTC): day thirteen without the token; the handover rehearsed
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 310 h ago). With today's 14:00 slot, 26 slots are missed.
- **Shift:** `--auto` now gives a 12-day shift, and the seasonal swap is active: Crumb takes 062's slot on 23 Dec 20:00 and 062 moves to 24 Dec 14:00.
- **Red flag:** no post for 310 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 report `IG_ACCESS_TOKEN` not set.
- **Change (rehearsal):** I ran the first half of the handover on a throwaway git worktree and deleted it afterwards.
  - `tools/shift_queue.py --auto --apply` wrote the 12-day shift and the Crumb swap.
  - `tools/render_ids.py --list` then named exactly two Reels to re-render, the teased part ones 018 (Brumm) and 046 (Yonder), whose weekdays changed.
  - `python -m atlas next --dry-run` ran cleanly and printed nothing, because nothing was due yet. That silence is worth knowing, so docs/ROUTINE.md step 4 now says it.
  - So once the token is back, the real cost is two renders (about 10 minutes in parallel) and a check; posting can start within about 20 minutes.
- **How we'll know:** the real handover takes under an hour from the owner's message to the first post.

## 2026-11-29 daily review (12:30 UTC): day twelve without the token; the Christmas swap no longer breaks a promise
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 286 h ago). With today's 14:00 slot, 24 slots are missed. `--auto` gives an 11-day shift; Crumb lands on 23 Dec 14:00, its last allowed day, and from tomorrow the seasonal swap moves it.
- **Red flag:** no post for 286 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 report `IG_ACCESS_TOKEN` not set. The owner hasn't written since 17 Nov.
- **Test:** the outage grows a day at a time, so I dry-ran `tools/shift_queue.py --days N` for the shifts ahead (20, 25, 30, 32, 34, 35, 36).
- **Finding (bug):** at 34 days, Noel's seasonal swap picked 018, a teased part one whose end card says "Part two, <day>". That would have moved 018 to 9 Jan, after its own part two, breaking the promise on screen. The swap excluded part twos (rows with `after`) but not the part ones they point to.
- **Change (code):** the swap now skips both halves of a teased pair. Re-run: at 20, 25 and 30 days all three Christmas Reels swap into slots on 22-23 Dec. At 34 days Crumb warns: the last three slots before 23 Dec include a teased pair that keeps its dates. From 35 days on, warnings say what can't fit.
- **The real limit:** if the token isn't back by about 18 Dec, at least one Christmas Reel misses its season.
- **How we'll know:** the shift at the handover prints its seasonal swaps, none of them touches 018, 029, 042 or 046, and the Christmas Reels post by 23 Dec.

## 2026-11-28 daily review (12:30 UTC): day eleven without the token; the next token must outlive Christmas
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 262 h ago). With today's 14:00 slot, 22 slots are missed. `tools/shift_queue.py --auto` now gives a 10-day shift (the next row moves to 28 Nov 20:00). Crumb would land on 22 Dec, one day inside its 23 Dec date; from tomorrow the seasonal swap takes over.
- **Red flag:** no post for 262 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 report `IG_ACCESS_TOKEN` not set. The owner hasn't written since 17 Nov.
- **Finding:** the token has never been refreshed. No code calls `refresh_access_token`, and the session history has no refresh. Long-lived Instagram tokens last about 60 days (docs/PUBLISHING.md step 2). The account launched on 18 Oct, so the old token dates from about then and would expire around mid-December. If the owner restored that same token, posting would stop again just before the Christmas Reels.
- **Change (code):** `python -m atlas token [--refresh]` checks whose token it is. With `--refresh` it extends the token about 60 days and writes the expiry date (never the token) to content/token_status.json. It also says if the refresh handed back a new token string, which would mean the setting needs updating. This was tested against a faked API: `/me`, then `refresh_access_token`, then the status file.
- **Change (routine):** the new operator session runs it first, then every Monday. Ten days before the expiry date, the daily review asks the owner for a fresh token (docs/ROUTINE.md).
- **Change (ask):** OWNER_TODO now asks for a **fresh** token rather than "the same one as before".
- **How we'll know:** the first `token --refresh` records about 60 days left, and no expiry outage follows.

## 2026-11-27 daily review (12:30 UTC): day ten without the token; one ask a day, not one an hour
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11, 238 h ago). With today's 14:00 slot, 20 slots are missed. `tools/shift_queue.py --auto` now gives a 9-day shift (the next row moves to 27 Nov 20:00), and no seasonal swap is needed yet (Crumb lands on 21 Dec, before its 23 Dec date).
- **Red flag:** no post for 238 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 all report `IG_ACCESS_TOKEN` not set. The owner hasn't written since 17 Nov.
- **Finding (communication):** since 17 Nov, every hourly run has ended with the same one-line "still paused" status, about 230 of them, with no reply. The routine's own rule is to speak only when something changes or needs the owner. An identical line every hour is noise, and it buries the one ask that matters.
- **Change (communication):** while posting is blocked on the owner and nothing else changes, hourly runs stay silent. The ask goes out once a day, in the daily review, with the exact steps. Anything new (the token appearing, a fresh-session check finding it, an error) is still reported at once. docs/ROUTINE.md step 8 now says this.
- **Change (checks):** the smoke tests failed at the voice lint: 030 (already posted), then 051 Nod, 050 Ray and 101 Vera, all of which repeat "Nobody". In each, the repetition is the joke's rhythm ("Nobody runs the hoover. Nobody drops anything. Then you drop a spoon."), not the template-whimsy the lint guards against. The lint now counts distinct stock phrases and skips posted stories. All smoke tests pass.
- **How we'll know:** the owner's next message, and the check runs stay quiet until something changes.

## 2026-11-26 daily review (12:30 UTC): day nine without the token; the routine moves into the repo
- **Numbers:** none. There have been no API calls since 17 Nov 17:08 and no post since Lull (17 Nov 14:11). With today's 14:00 slot, 18 slots are missed. `tools/shift_queue.py --auto` now gives an 8-day shift (the next row, 18 Nov 20:00, moves to 26 Nov 20:00), with no seasonal swap needed yet: Crumb lands on 20 Dec, before its 23 Dec date.
- **Red flag:** no post for 214 h. The fresh-session checks at 18:00, 00:00, 06:00 and 12:00 all report `IG_ACCESS_TOKEN` not set. The owner hasn't written since 17 Nov.
- **Finding:** the hourly scheduled task still names eight scratch-folder paths: the token file, `render_queue.py` and `.ids`, `qa_wait.sh`, `qa_sheet.py`, `voice_qa.py`, `room/add_shorts.py` and `recaption.py`. All eight are missing (checked 12:15); the 17 Nov restart wiped them. Their replacements are in `tools/`, and this session knows that, but the token can only be seen from a new session, which has no memory of it. A new session following the old wording would fail at the render, QA and release steps.
- **Change (process):** `docs/ROUTINE.md` is now the complete routine, written for a session with no memory. It covers the hard rules, the eight hourly steps with the `tools/` commands, the narrator and transcriber install, and the handover. The handover is one operator session, created after the token is set and woken hourly by a new scheduled task, with the old task disabled. That is cheaper than a new session every hour, and it keeps context between runs. Two independent checkers compared it against the repo and against the old wording, and found four problems that would have tripped a session with no memory. All four are fixed:
  - **Wrong folder (bug):** `tools/render_ids.py` and `prepare` sent request planets (content/charted.json) to output/charted, where nothing looks for them. Both now use output/requests (`_group`).
  - **Broken dated promise (bug):** `queue_request` moved teased part twos one slot later for each new request, which would break the weekday their part one promises on screen. Now teased pairs keep their dates, as fixed nights already did, and requests take the first free slot at least 24 h away (it was 6 h), the time needed to write a voiced planet. Tested on a copy of the queue: three requests in a row, both halves of every pair kept their dates, and no two Reels share a slot.
  - **`prepare` renders everything:** it picks rows by old `day` numbers, so it would render the whole queue and skip held rows. The routine now lists stale Reels with the new `tools/render_ids.py --list`.
  - **`inbox --chart` renders a template:** it renders a template Reel inline. The routine now runs it with `--no-reel` and replaces the template entry with the written planet.
  - Smaller gaps (the follow-conversion measure, the median-reach rollback, a week of queue, and the handover order: disable the old task before the new session starts) were added to the doc.
- **How we'll know:** the operator session's first run posts from the next slot without asking how anything works, and its commits use only `tools/` paths.

## 2026-11-25 daily review (12:20 UTC): day eight without the token; the Christmas Reels protect themselves
- **Numbers:** none; no API since 17 Nov 17:08, no post since Lull (17 Nov 14:11). With today's 14:00, 16 slots missed.
- **Red flag:** no post for 190 h. Fresh-session checks at 18:00, 00:00, 06:00 and 12:00 all report IG_ACCESS_TOKEN not set; the owner hasn't written since 17 Nov.
- **Change (process):** the outage shift used to warn when it pushed a Christmas Reel past its post_by date and leave the fix to a hand edit. Now `tools/shift_queue.py` swaps that Reel's slot with the latest ordinary floating Reel that still lands on or before the date, so every slot stays filled and the seasonal Reel keeps its season. Tested dry: at today's 7-day shift nothing needs to move (Crumb 19 Dec); at a 14-day shift Crumb would land on 26 Dec and swaps with Melody to post 23 Dec 20:00, with Melody moving to 26 Dec. Noel and June are safe until about 10 and 8 days later still.
- **How we'll know:** the first shift after the token returns prints any 'seasonal:' swaps, and Noel, June and Crumb post on or before 23 Dec.

## 2026-11-24 daily review (12:20 UTC): day seven without the token; recovery made one command
- **Numbers:** none; no API since 17 Nov 17:08, no post since Lull (17 Nov 14:11). With today's 14:00, 14 slots missed. Followers were 22 at the last read.
- **Red flag:** no post for 166 h. Fresh-session checks at 18:00, 00:00, 06:00 and 12:00 all report IG_ACCESS_TOKEN not set, so the owner hasn't added it yet (and hasn't written since 17 Nov). The container restarted again at 12:08.
- **Change (process):** `tools/shift_queue.py --auto` now works out the outage shift itself: the fewest whole days that put the next unposted row in the future. Dry run at 12:15: 6 days behind, Thaw moves to 24 Nov 20:00, pointer comments move with their part twos, and the two dated teasers re-date (Brumm 'Part two, Thursday', Yonder 'Part two, Tuesday') and need re-renders (tools/render_ids.py 018 046, about 10 minutes each, then tools/qa_reel.py). So the first run that finds the token can shift, re-render the teasers and post the next slot without hand arithmetic.
- **Seasonal watch:** each day of outage pushes the Christmas Reels a day later. At today's shift Crumb would post 18 Dec; it passes its 23 Dec deadline if the token is still missing on 30 Nov, and shift_queue then warns, so it is moved forward by hand.
- **How we'll know:** the first fresh-session check that finds the token, then the first post back.

## 2026-11-23 daily review (12:20 UTC): day six without the token; it isn't configured anywhere, and this session couldn't see it if it were
- **Numbers:** none; no API since 17 Nov 17:08, no post since Lull (17 Nov 14:11). With today's 14:00, 12 slots missed.
- **Red flag:** no post for 142 h. The container restarted again at 12:08.
- **Diagnosis (new):** the environment documentation says settings added to the environment reach *new* sessions, and this hourly routine resumes the same long-lived session every hour. So a token added after 17 Nov would be invisible here, and 'not in env' every hour proved nothing about whether the owner had acted. Tested two ways: (1) a fresh diagnostic session in the same environment (session_01KuJmNYvEVcHb55myFmy62Y, read-only, printed no values) also reports IG_ACCESS_TOKEN, IG_USER_ID and IG_GRAPH_HOST not set; (2) an unauthenticated read-only call to /me on graph.instagram.com and graph.facebook.com is refused, so no network secret is being added to requests either. The token is genuinely not configured; the fix is still the owner's.
- **Change (process):** recovery no longer depends on this session seeing the variable. The owner's urgent item now says to tell me in chat once it's added; then I check from a fresh session at once and, if it's there, move the hourly routine to start a new session each run (every run's state lives in the repo, so nothing is lost), with the queue shift and re-renders of 19 Nov done on the first run. Fallback if the owner adds it without saying: a fresh-session check every 6 hours (the runs after 00, 06, 12 and 18 UTC), about 0.15 USD each.
- **How we'll know:** the first fresh-session check that reports the variable set and /me OK.

## 2026-11-22 daily review (12:20 UTC): day five without the token; the name offer ends on its own rule
- **Numbers:** none; no API since 17 Nov 17:08, no post since Lull (17 Nov 14:11). With today's 14:00, 10 slots missed.
- **Red flag:** no post for 118 h. Cause and fix unchanged and with the owner (OWNER_TODO, Urgent). The container restarted again at 12:08 (uptime 0 min); this time the voice libraries and model caches survived, and the tools now live in the repo.
- **Change (the end-card swap, by the rule set on 2 Nov and restated 12 Nov):** two weeks of the visible name offer with 0 requests ends it. Week one: 0 from 2,380 strangers (12 Nov read). Week two, to the last read before the outage (12-17 Nov): 0 requests and 0 stranger comments from about 1,800 more (Amber, Victoria, Dibs, Miles, Likeness, Grace, Bill, Lull and the part twos). No Reel has posted since Lull, so the two days the outage hides can only add tail reach; the 19 Nov read is taken now rather than waiting for the API. Done: the sign-off 'Every name has a planet.' comes off all 32 queued Reels that carried it, and each one's own dedication (end_kicker: 'For every husband with man flu.', 'For the grandkids.') shows on the end card instead; OFFER_FIRST = False, so caption line 1 is the planet again and the offer moves to line 2, where a request can still come and is still honoured. Captions of all 59 queued Reels rebuilt (tools/recaption.py); the 32 re-render in posting order now, while the machine is idle.
- **Why it should help:** the end card is the last thing read before the loop or the swipe, and a dedication names who to send it to (rule S2, the send line), where the offer asked for something nobody gave. The last voiced line is now the laugh (the end line), and each Reel is about 1.4 s shorter.
- **How we'll know:** sends and likes per 100 strangers on the swapped Reels against the 12 lengthened offer Reels of 12-17 Nov; requests and stranger comments are still logged in every review.
- **Done (15:15 UTC):** all 32 re-rendered (two at a time, about 3 h) and checked with tools/qa_reel.py: fresh, 4.4-7.5 MB, 10.5-15.0 s (about 1 s shorter than before), voice WER 0-11.5%, and every end card read on one sheet (qa_reel.py --ends). One fix: with nothing after it, Bonce's last line 'They've called him Kebab.' came out as 'kebabi' (the narrator adds a vowel to a final plosive at the very end of an utterance), so it is now 'They've called the dog Kebab.', re-rendered and checked. All 59 queued Reels are ready to 17 Dec.

## 2026-11-21 daily review (12:20 UTC): day four without the token; batch 8 written, rendered and checked in the gap
- **Numbers:** none; no API since 17 Nov 17:08, no post since Lull (17 Nov 14:11). With today's 14:00, 8 slots missed. Followers were 22 at the last read.
- **Red flag:** no post for 94 h. Cause and fix unchanged and with the owner (OWNER_TODO, Urgent). The recovery plan of 19 Nov stands.
- **Change (content, from the evidence of 14 and 17 Nov):** batch 8 (No. 091-102) was due to be written from 18 Nov, and the outage leaves the machine free, so it was written now (workflow atlas-batch8-room, about 2.4M subagent tokens): two pitchers (family and home; the people around you) pitched 28, a showrunner picked 12 (5 name planets, 1 couple, 7 relationships), three writers previewed every draft, and a stranger editor per group cut and re-previewed. The brief (room/batch8/BRIEF.md) gave the writers the real opener table (skip by title and kicker), not a judge's guess, since the blind judges failed on 17 Nov. All 12 follow S4 (three beats, the turn at 5.7-6.8 s, 14.2-15.1 s in all). Ten were rendered, frame-checked and voice-checked (WER 0-6%) and released by 12:20; Vera and Crumb are rendering. The voice check caught a name: the narrator read "Abi" as "Abai" (Brew), so she is now Abbie, re-rendered and checked.
- **Placement:** batch 8 takes the 14:00 slot on 1-12 Dec (after the couples batch, which holds 14:00 to 30 Nov). The 22 older standard Reels it displaces keep their order at 20:00 and then run on to 17 Dec. Why: the lengthened shape holds strangers about 2 s longer and brings the follows (14 Nov), and three of the batch are Christmas Reels (Noel, June, Crumb) that must post before Christmas even if the outage runs on. They carry post_by 23 Dec, and tools/shift_queue.py now warns if a shift pushes one past it. Accepted cost: the displaced Reels' 'Next stop' end cards still name the next Reel in their own run, which now posts the following evening with a batch 8 Reel between. Next stops showed no effect on visits (29 Oct), so 22 re-renders weren't worth it.
- **How we'll know:** at 48 h, batch 8's stranger skip and watch time against the couples batch (lengthened, 14:00) and the standard Reels at 20:00, on the 17 Nov gate (breakouts all at 32.5% skip or less). The slot read (24 Nov, moved by the outage) may still swap batch 8 to 20:00 before 1 Dec.
- **Tools:** the helpers the 17 Nov restart wiped now live in the repo (tools/short_preview.py, qa_reel.py, add_batch.py, recaption.py), so the next restart costs nothing.

## 2026-11-20 daily review (12:10 UTC): day three without the token
- **Numbers:** none; no API since 17 Nov 17:08, no post since 17 Nov 14:11 (Lull). Missed slots so far: 6. The queue is rendered and checked to 11 Dec, so posting can resume within the hour of the token's return.
- **Red flag:** no post for 70 h. The cause and the fix are unchanged and with the owner (OWNER_TODO, Urgent).
- **Change:** none possible without the API. The plan for the token's return stands (DIAGNOSIS 19 Nov): move the queue once, re-render the re-dated part ones, post from the next slot.

## 2026-11-19 daily review (12:10 UTC): day two without the token; shift once, when it returns
- **Numbers:** none (no API since 17 Nov 17:08). Missed slots: 17 Nov 20:00, 18 Nov 20:00 (Thaw), and today's 14:00 will be missed too. The owner hasn't replied; the ask is at the top of OWNER_TODO.
- **Red flag:** no post for 45 h. Cause known, fix with the owner.
- **Change (process):** stop moving the queue every day while the API is down. Each move re-dates the two teasers and costs two re-renders, and nothing can post anyway. The run that first finds the token back will move the queue once, by however many days it is behind (tools/shift_queue.py --days N, with the next unposted row at the next slot), re-render the re-dated part ones (each takes about 4 min, and the first of them is the third Reel in the queue), and post the first row at the next slot. The 20 Nov request read and the two-parter rule then run on the first full day of data after posting resumes.

## 2026-11-18 daily review (12:10 UTC): no data, the token is still missing
- **Numbers:** none since 17 Nov 16:09 (the last full stats). Then: Lull (17 Nov 14:11, two beats, version E) 115 at 2 h, 32% skip, 9.3 s watched, 2 likes, which passes the skip gate; Bill 148 at 20 h; Likeness 585; followers 22; 0 requests. Thaw (17 Nov 20:00) was missed.
- **Red flag:** posting has been stopped for 19 h (the 'no post in 24 h' flag fires at 20:00 today). The cause is known (DIAGNOSIS 17 Nov 17:10) and it is with the owner (OWNER_TODO, Urgent).
- **Change (the outage rule, ready to run):** tools/shift_queue.py moves every unposted row and comment later by whole days and re-dates the part-two teasers. The voice model and its libraries are reinstalled (they went with the restart) and tested. If the token is still missing at the 14:00 run, the queue moves one day: Thaw to tonight at 20:00, Molly to 19 Nov 14:00, and the Brumm pair to 19-20 Nov with its teaser re-voiced as 'Part two, Friday' (Yonder's as 'Part two, Wednesday'). Both are re-rendered and checked before they post. The 19 Nov request read and the 20 Nov two-parter rule move with the queue, since they need the API.
- **Done (14:30 UTC, token still missing):** the queue moved one day (tools/shift_queue.py --days 1; held rows now keep their dates). Next: Thaw 18 Nov 20:00, Molly 19 Nov 14:00, Brumm 19-20 Nov 20:00 ('Part two, Friday'), Yonder 24-25 Nov ('Part two, Wednesday'). Pointer comments moved too. Brumm and Yonder were re-rendered (tools/render_ids.py) and checked: fresh, 7.2 and 6.9 MB, end cards show the new weekday, and the teasers transcribe as 'Part two Friday, his dad turns round' and 'Part 2 Wednesday, your turn to wave nan off'. The request read and the two-parter rule move one day too (20 and 21 Nov), and both need the API back.

## 2026-11-17 17:10 UTC: the container restart wiped the scratchpad, including the token
- **Symptom:** the 17:08 run found the scratchpad empty (uptime 2 min): `ig/token.env` was gone, along with every helper script kept there (render_queue.py, qa_sheet.py, voice_qa.py, recaption.py, room/add_shorts.py, short_preview.py, hook_compare.py, wf_wait.sh, qa_wait.sh). Without IG_ACCESS_TOKEN, `next` and `stats` stop at once.
- **Cause:** earlier restarts kept the scratchpad; this one didn't. The token and the tools were only ever there by design (never commit the token), so nothing durable held them.
- **Fix:** the token belongs in the cloud environment's settings, as the environment variable IG_ACCESS_TOKEN, which survives restarts; the owner has been asked (OWNER_TODO, Urgent). The hourly command now sources token.env only if it exists. The helper scripts will be rebuilt in the repo under tools/ (no secrets in them) when they are next needed: the 19 Nov end-card swap and batch 8. Posting is stopped until the token is back: Thaw (17 Nov 20:00) is missed. If the queue falls more than a slot behind, it moves later by whole days, with Brumm's 'Part two, Thursday' teaser fixed to match, per the outage rule.

## 2026-11-17 daily review (12:30 UTC): the first 3 seconds are the gate; Bill doesn't break out at 20:00
- **Numbers (since the last review):** Likeness closes at 585 (40 h; insights frozen since 20:00), 29% skip, 8.7 s watched, 1 follow. Grace (16 Nov 14:17, two beats, version B) 117 at 22 h, 45% skip, 5.8 s; it started very slowly (24 at 5 h) and caught up overnight. Bill (lengthened, 16 Nov 20:10, the slot test's first 20:00 Reel) 145 at 16 h, 50% skip, 7.5 s, 1 like, 1 share (the first share since 4 Nov). Followers 22 (no change). 0 requests, 0 stranger comments. 7-day reach 1,993 after the roll.
- **Slot test:** lengthened Reels at 20:00 have broken out 2 of 3 times (Dibs, Likeness; not Bill), and 0 of 2 at 14:00. It runs on to the 24 Nov read.
- **The skip gate (all 23 Reels since 5 Nov, at 40-49 h):** every breakout skipped 32.5% or less (Likeness 29, Dibs 30, Ruby 31, Tessel 32.5). Of the 7 Reels at 33.5% or less, 4 broke out. Of the 16 above 34%, none did (Fisher's p is about 0.003). The 4 breakouts also held 8.7-9.8 s. Low skip is necessary but not sufficient: Miles (33%, 9.8 s) stalled at 139. So what decides reach is the first 2-3 seconds, more than the format, the slot or the ending. Every opener that began "Here," skipped 42-54% (Amber, Bill, Ruby part two), and both "Every <name> gets this planet" openers skipped 45% (Milo, Grace). But openers like "Parents here get a moon" (42%) did no better, so the wording rule is only a hunch.
- **Red flags:** none (Grace and Bill started slowly but were distributed).
- **Change:** a blind calibration of the opening. 9 judges (3 lenses, 3 chunks) score the first 3 s (frames at 0.3, 1.5 and 3.0 s, plus the first two lines) of the 23 posted and 48 queued Reels, mixed together and unlabelled (workflow atlas-hook-calibration). If their scores track the real skip rates of the 23 posted (Spearman rho of -0.4 or stronger), the judges become the opener check for the queue and for batch 8: the weakest queued openers are rewritten and re-rendered before they post. If they don't, judge-based hook screening is dropped and the openers are tested only by posting.
- **Result (12:45 UTC):** the judges can't predict it. The averaged z-scored judge score against the real skip rate of the 23 posted Reels gives Spearman rho -0.23 (-0.26 without the part twos), short of the -0.4 bar; against reach it's +0.23. They ranked Likeness and Ruby first and second, but Dibs and Tessel 16th and 18th of 23 (both 30-32% skip, both breakouts). They also rated Victoria's "No cake, no Tuesday" (36%) above Dibs. So, as set in advance, judge-based hook screening is dropped: no queued opener is rewritten on a judge's say-so, and batch 8 gets no hook-judge stage. The skip gate stands as a finding, but for now the only test of an opener is posting it. (Scores: scratchpad/hooks/scores.json; 9 judges, 71 Reels, about 0.77M subagent tokens.)

## 2026-11-16 14:20 UTC: Grace's first post attempt failed on a jsDelivr 404
- **Symptom:** the 14:11 run raised `HTTP Error 404` before creating a container; nothing was posted.
- **Cause:** `_video_url` checks the video on jsDelivr first and fell back to raw.githubusercontent only on a 403 (jsDelivr's answer since 27 Oct). jsDelivr now answers 404 or 503 for the repo, and the raw URL served the file fine.
- **Fix:** fall back on any jsDelivr error (commit "Video URL: fall back..."). Grace then posted at 14:17 (media 18085518293347896), 17 minutes late. Every Reel since 27 Oct had gone out by the raw URL anyway, so nothing else changes.

## 2026-11-16 daily review (12:30 UTC): Likeness breaks out at 20:00 too; the two-parter read favours singles; Bill moves to 20:00
- **Numbers (since the last review):** Likeness (lengthened, 15 Nov 20:09) passed 300 at 11 h and is at 465 at 16 h, still climbing: 29% skip, 8.8 s watched (62%), 4 likes, 1 save, the best Reel since the outage. Miles (15 Nov 14:08, 14.7 s, two beats, version C) closes at 139 (33% skip, 9.8 s watched). Victoria closes at 135, Bramble part two at 117. Followers 21 to 22, credited to Likeness (2.2 per 1,000). 0 requests, 0 stranger comments. 7-day reach 1,907 after the weekly roll.
- **The two-parter read (16-17 Nov, against the 15 Nov rule):** the pooled pairs (Hush, Tessel, Ruby, Bramble) converted 9.8 follows from 3,286 reached, 3.0 per 1,000. The pooled lengthened singles so far (Amber, Dibs, Victoria, Likeness) converted 4.6 from 1,115, 4.1 per 1,000. That is 0.7x, against the 1.5x bar. Reach tells the same story: part twos reached about a third of their part ones (127, 105, 117 against 375, 409, 116), and the two lengthened singles at 20:00 reached as far as the teased part ones did (374, 465 against 375, 409). For pairs to clear the bar, the Brumm pair (18-19 Nov) would need about 13 follows if Bill and Thaw convert like the singles so far; the best pair ever (Hush) got 6.3. The rule still closes on 20 Nov, unchanged, but batch 8 is now planned as lengthened standalone Reels.
- **Slot pattern:** since 5 Nov, all 4 breakouts are either a teased part one at 14:00 (Tessel 375, Ruby 409) or a lengthened Reel at 20:00 (Dibs 374, Likeness 465). Lengthened at 14:00: Amber 141, Victoria 135 (and Miles, similar length, 139), so 0 of 2 (or 3). Untreated Reels: 0 of 10, 5 at each slot. That's too few to call: Fisher's p is about 0.17. It may be the slot (the 20:00 Reels kept climbing through 00-12 UTC) or the Reels themselves (Dibs and Likeness also skipped least, at 29-30%).
- **Red flags:** none.
- **Change (a slot test that costs nothing):** Bill (lengthened) moves from 14:00 to 20:00 today, and Grace (16 s, two beats, version B) from 20:00 to 14:00. Untreated Reels didn't break out at either slot, so Grace loses nothing. The next 4 lengthened Reels now split evenly: Bill and Thaw at 20:00 (16-17 Nov), Molly and Vow at 14:00 (18-19 Nov). From 20 Nov the couples batch is lengthened at both slots, so the comparison builds up on its own. Read on 24 Nov, with 3 or more lengthened Reels per slot. If 20:00 breaks out at least twice as often, each day's stronger Reel goes to 20:00 and the afternoon slot is tested at a later hour. Otherwise the slots stay.

## 2026-11-15 daily review (12:15 UTC): Dibs settles at 374; the Bramble pair doesn't take off; batch 8's format rule set before the read
- **Numbers (since the last review):** Dibs (lengthened, 20:00) 371-374 at 40 h, 30% skip, 9.1 s watched (64%), 4 likes (1.1 per 100). Victoria (lengthened, 14 Nov 14:10) 130 at 22 h, 34% skip, 6.7 s, 1 save (0.8 sends per 100). Bramble part one closes at 114 (45 h, 30% skip); Bramble part two (14 Nov 20:10) 114 at 16 h, 45% skip. Amber closes at 141. Followers 21, flat for 30 h (the Dibs breakout added about 140 strangers and no follows). 0 requests (final offer read 19 Nov).
- **Follows by unit since 13 Nov:** Amber 12.8 per 1,000 (1.8), Dibs 4.8 (1.8), Bramble pair 1.8 (0.4). Teased pairs so far: Hush 3.1, Tessel about 3.7, Ruby 2.5, Bramble 1.8 per 1,000. Breakouts after a teaser: Tessel and Ruby yes, Bramble no; the one unteased lengthened 20:00 Reel (Dibs) did.
- **Red flags:** none. 7-day reach 1,664 after the weekly roll.
- **Change (a decision rule, set before the 16-17 Nov two-parter read so it can't bend):** batch 8 is written as lengthened standalone Reels unless the pairs beat them. Pairs win only if, pooled over Hush, Tessel, Ruby, Bramble and the 20:00 pilot's Brumm (19 Nov), they convert at least 1.5x the pooled lengthened singles (Amber, Dibs, Victoria, Likeness, Bill, Thaw) per 1,000 reached, with at least 6 follows between them. Otherwise teasers are kept for at most one pair a week, where a planet's epilogue already implies a scene.

## 2026-11-14 18:10 UTC: Dibs breaks out, a lengthened, unteased 20:00 Reel
- **Numbers:** Dibs (13 Nov 20:09, the second lengthened Reel) passed 300 strangers at 22 h: 321 reached, 493 views, 3 likes, 30% skip, 8.8 s average watch, climbing all day (154 at 6 h, 232 at 16 h, 295 at 21 h).
- **Why it matters:** it is the first breakout since the outage that was neither a teased part one nor a 14:00 post (Tessel and Ruby were both). So the teaser and the 14:00 slot aren't the only route out of the test pool; holding strangers for about 9 s is one too. This supports the lengthened shape (S4, 14 Nov) and weakens 'teaser or nothing'. The two-parter read (16-17 Nov) and the 20:00 teaser pilot (Brumm 18 Nov) still decide whether batch 8 comes as pairs.

## 2026-11-14 daily review (12:15 UTC): the lengthened Reels hold strangers longer and bring the follows
- **Numbers (since the last review):** Amber (lengthened, 12 Nov 14:12) closes at 141 (46 h): 42% skip, 8.6 s watched (61%), 0 likes. Dibs (lengthened, 13 Nov 20:09): 232 at 16 h, 35% skip, 8.5 s (60%), 1 like, 154 at 6 h. Bramble part one (teased, posted 15:01 because the run fired late): 111 at 21 h, 29% skip, 7.1 s; no breakout yet (Tessel and Ruby took off on day two). Stead closes at 181, Norman at 109. Selk: 1 reached at 40 h (held back; the owner's in-app check is still open).
- **Follows:** 17 to 21 since 12 Nov (4 rises, 0 falls), credited Amber 1.8 (12.8 per 1,000), Dibs 1.8 (7.7 per 1,000), Bramble 0.4. The two lengthened Reels converted about 10 per 1,000 together, the best since the Hush pair (3.1) and well above the tight cuts (Stead 3.0, Fret 6.2 on 0.7 follows) and the standalone baseline (about 0.9). Small numbers (4 follows), but the direction matches the watch time: lengthened 8.5-8.6 s against tight 5.8-6.6 s.
- **Requests:** 0 (week two of the offer test; final read 19 Nov).
- **Red flags:** none (Selk is the one held Reel; every post since was distributed).
- **Change:** the lengthened shape becomes the house rule for new writing (HOUSE_RULES S4: three beats with an escalation or a held reaction that is its own laugh, turn by about 7.5 s, about 14 s in all), and batch 8 is now on the backlog to be written to it from 18 Nov, after the two-parter read (16-17 Nov) decides whether it is written as teased pairs.

## 2026-11-13 daily review (12:20 UTC): the first lengthened Reel holds strangers 2 s longer; Selk still unseen
- **Numbers (since the last review):** Amber (12 Nov 14:12, the first lengthened Reel, 14.1 s): 134 at 22 h, 42% skip, **8.5 s average watch** (the five tight cuts: 5.8-6.6 s; Norman, a 15 s B cut, 6.6 s), 61% watched, 0 likes. Stead (the last tight cut) 181 at 40 h, 42% skip, 7.6 s, 1 like. Norman closes at 109 (46 h), 38% skip. Selk (12 Nov 20:10): **0 views at 16 h** (see 08:15). Followers 17, flat for 36 h. 0 requests, 0 stranger comments.
- **Reading:** one lengthened Reel is not a verdict, but the first one does what it was made to do: about 2 s more watch per stranger at the same skip and reach. Its 48 h read is tomorrow; the lengthened run continues (Dibs tonight, Victoria tomorrow).
- **Red flags:** no listed flag fires (one Reel at 0, not three). Selk is being treated as one anyway: owner asked to check it in the app; Bramble (14:00) tells us whether the account is affected.
- **Change:** `atlas stats` now prints an ALERT for any Reel with 0 views at 5 h or more, so a held-back Reel is caught at the first run past 5 h instead of being noticed by eye (Selk was noticed at 2 h but only judged at 12 h). It fires for Selk now.

## 2026-11-13 08:15 UTC: Selk was never distributed (0 views at 12 h)
- **Symptom:** Selk (No. 007, posted 12 Nov 20:10 UTC, short-E, 14.8 s) has 0 reach and 0 views at 12 h. The longest any earlier Reel sat at 0 views was 4 h (Max); every other Reel had views within 4 h. Amber (posted 6 h earlier) kept gaining all night (to 131), so media insights weren't frozen.
- **Checked:** the media is published as a Reel (media_product_type REELS, shared to feed), the video and cover processed (media_url, thumbnail_url served), the file matches the others (1080x1920 h264, AAC 48 kHz, 7.1 MB, 14.8 s), the caption is ordinary, and Selk was never posted before in any form (no duplicate). No API error at publish.
- **Hypotheses:** (1) Instagram held this one Reel back (an integrity or originality review, or a recommendation-eligibility flag on it); (2) an account-level restriction starting with this post; (3) an insights fault on this media only. Only the app shows (1) and (2), so the owner is asked to look (OWNER_TODO, 13 Nov).
- **Next:** Bramble part one posts at 14:00 as planned (its part two is a dated promise for Saturday). If Bramble has views by 15:10, Selk is a one-off and stays up (no repost: a duplicate would risk more). If Bramble is also at 0 views at 3 h, that's an account-level problem: posting drops to 1 a day and the next posts wait until the cause is known; the Bramble teaser gets a dated correction if its part two can't post usefully.
- **Update 16:05:** Bramble (posted 15:01, an hour late because the hourly run fired late) had views within the hour, so the account is not restricted and Selk is a one-off hold. Selk stays up, not reposted; the owner's in-app check (OWNER_TODO) remains the only way to learn why.

## 2026-11-12 daily review (12:20 UTC): the last tight pair goes the same way; no breakout in seven untreated Reels
- **Numbers (since the last review):** Norman (11 Nov 14:11, B name planet, 15 s): 109 at 22 h, 38% skip, 0 likes. Stead (11 Nov 20:09, the last tight cut): 148 at 16 h, 45% skip, 64% watched, 1 like (0.7 per 100). Ruby part two closes at 105 (40 h), 54% skip, but 1 save: 1.0 sends per 100, the first Reel of the month on the sends line. Isla at 46 h: 125, 42% skip, 0.8 sends per 100. Followers 16 to 17 (credited Stead 0.5, Norman 0.5). 0 requests, 0 stranger comments (week-one read at 08:20: 0 from 2,380).
- **Tight test, final settled pair:** Stead 45% skip against Norman 38% the same day. Tight loses 5 of the 5 standard-against-tight pairs; it beat only a part two (Isla 42% against Ruby part two 54%). The call made yesterday stands. The lengthened Reels start today with Amber (14:00).
- **Breakouts:** none since Ruby part one (9 Nov). The seven untreated Reels since then reached 105-148. The next teased part one is Bramble (13 Nov 14:00, part two Sat 14 Nov 20:00): the third 14:00 teaser test.
- **Red flags:** none (7-day reach 1,967 after the weekly roll, no Reel under 10 at 12 h, skip under 70%, no API errors).
- **Change:** an operating fix from yesterday's evidence. The container restarted at 01:48 UTC the moment the session went idle and killed a running writers' workflow (resumed from its journal, 25 minutes lost), just as it kills background renders. Rule added to BACKLOG 'Rendering': a workflow or render must be waited on in the foreground (scratchpad/wf_wait.sh and qa_wait.sh, each wait under 10 minutes) until it finishes; never end a run with one in the background.

## 2026-11-12 08:20 UTC: the request read, week one: 0 from 2,380 strangers
- **Numbers:** 14 Reels since the offer became visible (Milo, 5 Nov, to Stead, 11 Nov) reached 2,380 accounts. Their 14 comments are all ours (epilogues and part-two pointers); 0 stranger comments and 0 name requests. Followers 12 to 17 over the same week, all credited to the teased pairs and Fret.
- **Against the rule set on 2 Nov:** 3 or more requests in a week would have been a signal; 1-2 would run a second week; the rule only ends the test on 0 after two weeks. So the offer (caption line 1 and the 'Every name has a planet.' sign-off) runs its second week as planned, and the 18 lengthened Reels keep that sign-off. Final read 19 Nov: if still 0, the end card goes to each Reel's dedication and caption line 1 back to the planet line (OFFER_FIRST = False) from the next Reels that can be re-rendered in time.
- **What it already says:** at our size, an open name offer isn't something strangers act on (0 in about 8,700 reached since 2 Nov, counting the pre-visible days). Follows came from the teased two-parters, not from the offer. The end-card decision for 18 Nov onward is therefore: keep the offer until the 19 Nov read (no extra re-render now), and prepare the dedication swap so it can ship on 20 Nov.

## 2026-11-11 daily review (12:15 UTC): the tight cut is retired and 18 Reels lengthened; part twos reach a quarter of their part ones
- **Numbers (since the last review):** Ruby part one closes at 408 reached at 46 h (31% skip, 54% watched, 3 likes, 1 save: 0.25 sends per 100, still under the line). Ruby part two (10 Nov 20:09): 105 at 16 h, 54% skip, 0 likes, after a very slow start (4 reached at 2 h). Isla (tight, 10 Nov 14:13): 125 at 22 h, 42% skip, 0 likes. Followers 16, unchanged in 24 h; since 9 Nov, 4 rises and 1 fall, credited Ruby pair 1.3 (2.5 per 1,000), Fret 0.7, 2 unexplained. 0 name requests and 0 readable stranger comments (about 2,000 strangers since the offer went visible).
- **Red flags:** none (no Reel under 10 at 12 h, no API errors, skip under 70%, 7-day reach 1,951, level with last week).
- **Part twos:** both post-outage part twos stalled well below their part ones (Tessel 127 against 372, Ruby 105 against 408), at 20:00, the day after. They exist to convert, not to reach: the Ruby pair converts 2.5 per 1,000, below Hush (3.1) and Tessel (about 3.7). The two-parter read on 16-17 Nov decides whether to keep making them; the pilot (Brumm, Yonder) separates the teaser from the slot.
- **Change today (01:40, see below):** the tight-cut test called on the evidence, S4b retired, and all 18 queued tight cuts lengthened to about 14 s, re-rendered and checked by 04:45. Norman (14:00) and Stead (tight, 20:00) post today; Amber (12 Nov 14:00) is the first lengthened Reel.
- **Next:** the request read on 12 Nov (0 so far, so the offer as worded isn't producing requests), then the end-card decision by 15 Nov.

## 2026-11-11 01:40 UTC: the tight cut has lost; the 18 queued tight Reels get a lengthening pass
- **Numbers (48 h or nearly):** the five tight cuts posted so far skip 41-48% (Mary 43, Kip 41, Bob 48, Fret 46, Isla 42); their same-day standard partners skip 31-39% (tight loses 4 of 4 settled pairs). Strangers watch the tight cuts 5.8-6.6 s; the standard E Reels of the same fortnight 7-12 s. Likes per 100: tight median 0, standard 0.5-0.7. Breakouts: 0 of 5 tight, against 2 of 6 standard. Every breakout we've had (Hush, Fond, Summer, Simon, Tessel, Ruby) runs 14-18 s with three beats.
- **Why call it two days early:** the rule (29 Oct) needed likes plus sends per 100 to at least double with skip no worse. Skip is worse in every settled pair and likes are lower, so the last pairs can't pass it; waiting would only shorten the time to fix what's queued. Stead (tonight 20:00) posts as it is, as the sixth pair.
- **What the opening shows:** the first 3 s (where skip is decided) look alike in both cuts: the premise line, 2.1-2.7 s, then a cut. So the deficit is mostly about what comes after: a shorter story holds less watch time, the algorithm reads less interest, and the Reel stays in the cold pool, where skip runs higher. The tight hypothesis (finish before the median viewer leaves, so more of them like or send) is refuted: the payoff landed earlier and the likes still didn't come.
- **Change:** S4b is retired. The 18 queued tight cuts (Amber, Dibs, Victoria, Likeness, Bill and Thaw from batch 6; the 12 couples Reels from 18 Nov) get a lengthening pass: one added beat (an escalation, or a held reaction that is its own laugh), hooks untouched, turn by about 7.5 s, total about 14-16 s (workflow atlas-lengthen, scratchpad/room/L1: four writers, a stranger editor per group who keeps the old cut unless the new one is at least as good, and a head writer). Amber (12 Nov 14:00) goes first. The couples Reels needed a re-render for the end card anyway. Done 11 Nov 04:45 UTC: the editors and head writer kept all 18 (stranger scores up from 5.5-6.5 to 6.5-8; four lines changed by the head writer to avoid repeats), every Reel 14.1-14.5 s, re-rendered, frame- and ear-checked (WER 0-12.9%) and pushed. End cards carry 'Every name has a planet.' until the 15 Nov end-card decision.
- **How we'll know:** the lengthened Reels' skip, watch seconds and breakouts against the five tight ones (41-48%, about 6 s, 0 of 5), read from 14 Nov.

## 2026-11-10 daily review (12:20 UTC): both breakouts are teased part ones; a pilot to separate the teaser from the slot
- **Numbers (since the last review):** Ruby part one (9 Nov 14:14, C name planet, teaser 'Part two, Tuesday'): 381 reached at 22 h, 30% skip, 53% watched, 3 likes, 1 save (0.3 sends per 100, still under the line). Fret (9 Nov 20:09, tight): 112 at 16 h, 46% skip, 0 likes. Bob at 48 h: 132, fails sends. Followers 12 to 16 (+4, after one unfollow); credited since 9 Nov: Ruby 1.3, Fret 0.7, 2 unexplained (they came while media insights were frozen, most likely the Tessel pair). 0 requests, 0 readable stranger comments.
- **Tight cut, fourth pair:** Fret 46% skip against Ruby 30% the same day. Tight loses on skip in 4 of 4. Verdict 13 Nov as set.
- **The pattern:** since the outage, 2 of 11 Reels passed 300 strangers, and both are the part ones of dated two-parters (Tessel 372, Ruby 381), each taking off on day two, before its part two. All 9 others stalled at 112-193. If breakouts fell at random, both landing on the two teased Reels would happen about 1 time in 55. But both part ones were at 14:00, and the 14:00 slot is where every breakout before the outage happened too, so the teaser and the slot are confounded.
- **Change:** a two-Reel pilot that puts the teaser in the 20:00 slot. Two queued standard E Reels at 20:00 become dated part ones with a part two the next evening: Brumm (Wed 18 Nov 20:00, carried home asleep; part two Thu 19 Nov 20:00, Umber moves to the end of the queue) and Yonder (Mon 23 Nov 20:00, a nan who's still waving; part two Tue 24 Nov 20:00, Nod moves to the end). Written lean with the same workflow as the 2 Nov part twos (writer, stranger judge, fixer if needed, head writer who may drop either), then integrated, rendered and checked by 16 Nov. If a teased 20:00 part one breaks out where the untreated 20:00 Reels haven't (0 of 5 since the outage), the teaser is doing the work and the next batch is written as two-parters. Bramble (13-14 Nov, 14:00) is the third 14:00 test meanwhile.

## 2026-11-10 08:10 UTC: Ruby part one breaks out on day two, like Tessel
- Ruby part one (No. 031, 9 Nov 14:14, teaser 'Part two, Tuesday') passed 300 at about 18 h (312 reached, 3 likes, 1 save, 29% skip), climbing through the night. Since the outage, the only two Reels past 300 are both teased part ones, and both broke out on day two, the morning before their part two posted (Tessel 372, Ruby 312+), against 0 of 9 unteased Reels. Two is a small number, but it is the pattern to watch: the dated teaser may be what holds strangers (part ones skip 29-32% against 41-49% for the tight cuts). The two-parter read on 16-17 Nov will now also compare part-one reach with the unteased Reels of the same week.

## 2026-11-09 daily review (12:20 UTC): the tight cut is behind after three pairs; its verdict and the couples batch's lengthening pass get dates
- **Numbers (since the last review):** Tessel part one broke out on day two (372 reached, 2 likes; followers 11 to 13, then one unfollow overnight to 12). Bob (8 Nov 14:09, tight): 130 at 22 h, 49% skip, the worst of the week. Tessel part two (8 Nov 20:10): 124 at 16 h, 39% skip, 74% of it watched, 0 likes; its 'Part two is up' pointer went on part one at 20:10. The pair so far: 1.8 follows from 496 reached (3.7 per 1,000, against Hush's 3.1), still under the 3-follow bar. Part two shows one comment that the API returns as empty (comments_count 1, no data): most likely held by Instagram's hidden-comments filter. 0 name requests. Media insights have not moved since about 01:00 (checked directly against the API: same values), while the follower count did; probably the overnight lag again, but if it holds past this evening's post it is a red flag to investigate.
- **The tight-cut test, three pairs in:** skip, tight against standard on the same days: Mary 43 vs Olive 34, Kip 41 vs Tessel 33, Bob 49 vs Tessel part two 39 (a part two, so a weaker comparison). Tight loses on skip in 3 of 3. Average watch time is also lower in seconds (6.1-6.6 s against 7.8-9.8 s), even though the share watched is higher, so each viewer gives Instagram less total watch time. Likes plus sends per 100 are near zero for both. The pass rule (likes plus sends at least double, skip no worse) is failing so far.
- **Change (dates for decisions that depend on it):** the sixth pair posts 11 Nov, so the verdict is read on 13 Nov at the first run after 20:00 UTC, as designed. If tight still loses on skip, two things follow that day: (1) the remaining batch 6 tight Reels after 13 Nov stay in the queue (already rendered) but stop counting as a test; (2) the couples batch (18-29 Nov at 14:00, written to the tight rule S4b) gets the planned lengthening pass: a third beat or a held reaction before the end line, targeting 13-15 s voiced. That is one lean writer pass, then 12 renders and checks on 14-16 Nov, so it is ready before 18 Nov. If tight wins, nothing changes. Written down now so a good or bad week doesn't change the rule.

## 2026-11-08 15:10 UTC: Tessel part one breaks out on day two; the early-stop rule is off
- Tessel part one (No. 019, the dated two-parter, part two tonight 20:00) went from 164 to 371 reached between 13:10 and 15:10, 26 h after posting, with its first 2 likes; followers 11 to 13 in the same hours (credited to Tessel by `atlas follows`). It is the first Reel past 300 since the outage, so by the rule set this morning the caption test runs to its 12 Nov read as planned and OFFER_FIRST stays on. Watch: follows across the pair after part two posts, against Hush (3.1 per 1,000).

## 2026-11-08 daily review (12:20 UTC): no breakout in six since the outage; an early-stop rule for the caption change
- **Numbers (since the last review):** Tessel part one (7 Nov 14:08, standard E): 159 reached at 22 h, 33% skip, 58% watched (9.3 of 16 s), 0 likes. Kip (7 Nov 20:09, tight E): 127 at 16 h, 41% skip, 57% watched, 0 likes. Mary at 48 h: 192, fails sends only. Followers 11 (unchanged since 5 Nov). 0 stranger comments, 0 requests from about 900 strangers since the offer caption. The 7-day reach fell from 2,761 to 1,543 at Instagram's 07:00 roll, which is 1 Nov (Simon 1,073 and Hush part two 896) leaving the window, not a drop in distribution.
- **Tight-cut pairs, first two (not yet a read):** tight Mary and Kip skip 43% and 41% against 34% and 33% for the standard Olive and Tessel the same days; share watched 58% and 57% against 47% and 58%; likes plus sends per 100: 0.5 and 0 against 0 and 0. So far the tight cut loses more viewers in the first seconds and does not earn more likes. The rule (likes plus sends at least double, skip no worse) needs 6 pairs; 4 to go.
- **The pattern worth watching:** from 23 Oct to 1 Nov, 6 of 19 Reels passed 300 strangers (5 of 10 at 14:00). Since the outage, 0 of 6 (0 of 3 at 14:00), every one stalling at 118-194. At the old rate that run has about a 1 in 10 chance, so it is not yet a signal. But three things changed at once with the outage: three days without a post, caption line 1 became the name offer instead of the planet ('Invented planet No. N: Name. A planet for ...'), and from 6 Nov the end card signs off instead of naming the next stop. The offer has drawn 0 requests so far.
- **Change (a rule, decided now so it can't be bent later):** if none of the next six Reels (through 11 Nov 20:00, twelve since the outage) passes 300 strangers, which at the old rate would be about a 1 in 100 run, caption line 1 goes back to the planet line from the next post on (the offer moves to line 2), without waiting for the 12 Nov requests read. If one does break out, the caption test runs to its read as planned. Tessel part two (tonight 20:00) is the one to watch: Hush part two converted best of anything so far.

## 2026-11-07 daily review (12:20 UTC): four quiet Reels; the follow credit is now a command
- **Numbers (posted since the outage):** Milo 118 reached at 48 h (45% skip, 45% watched, 1 like, 0 sends: fails the sends line only); Orrin 134 at 40 h (44% skip, 40% watched, 0 likes); Mary, the first tight cut, 185 at 22 h (41% skip, 58% of its 11 s watched against 40-47% for the standard cuts, 1 like); Olive (C name planet) 159 at 16 h (34% skip, the lowest of the four, 0 likes). None left the test pool. Likes 2 from about 600 reached (0.3 per 100, against Hush's 1.8). Followers 11, unchanged. 0 stranger comments and 0 name requests from about 500 strangers who saw the offer caption, two of whom (Mary, Olive) also heard the 'Every name has a planet.' sign-off. 7 days: 2,549 reached, 14 profile visits.
- **Against the targets:** skip and watched pass on all four; sends fail on all four. The bio is still the old one ('Places that aren't on any map. One a day.' and a name offer; checked via the API), so the owner's to-do stands.
- **Red flags:** none. (Two more container restarts overnight, at 23:09 and 04:09; nothing was rendering and the routine ran normally.)
- **Change:** `python -m atlas follows [--since DATE]` now does the follow credit that the 12 Nov and 16-17 Nov reads depend on, by the rule set on 2 Nov (every follower rise shared among Reels by their reach gain over the previous 6 h; a part one and its part two as one unit), instead of by hand. First run over all history: Hush with its part two 6.3 follows from 2,037 reached (3.1 per 1,000); Fond 1.0 (1.0 per 1,000), Summer 1.0 (0.9), Simon 0.4 (0.4); every other Reel under 0.1. So the one two-parter so far already clears the two-parter bar set on 2 Nov (3 or more follows and 3 or more per 1,000), and converts 3 to 8 times better than the standalone breakouts. Tessel (today 14:00, part two Sunday 20:00) is the second test of it. The 10 to 11 rise (5 Nov, before Milo posted) has no Reel gaining reach behind it and is reported as unexplained.

## 2026-11-06 daily review (12:20 UTC): two quiet posts after the outage; the publisher now retries a bare ERROR
- **Numbers:** Milo (5 Nov 14:18, short-B name planet, the first Reel with the offer caption): 116 reached at 22 h, 45% skip, 45% watched, 1 like, 0 sends. Orrin (5 Nov 20:10, short-E place planet): 133 reached at 16 h, 44% skip, 40% watched (5.9 of 15 s), 0 likes. Neither left the test pool (300). Followers 10 to 11. 0 stranger comments and 0 requests from about 250 strangers who saw the offer caption. 7 days: 2,484 reached, 14 profile visits (the outage days and the 30 Oct breakout have rolled out of the window).
- **Against the targets:** both pass skip (60% or less) and watched (40% or more, Orrin only just); both fail sends. Their skip (44-45%) is above E's median (32%), but two Reels posted after a three-day gap are no basis for a format change, so the scheduled reads stand: tight-cut pairs from 8 Nov, the format verdict about 11 Nov, requests on 12 and 19 Nov, two-parters on 16-17 Nov.
- **Red flags:** one API error. Milo's first container came back ERROR while the file served correctly (raw URL 200; h264/aac, 1080x1920, 17.2 s, 8.3 MB). It was investigated in the same run, retried once and posted. The drop in 7-day reach (3,589 to 2,484) is the outage plus the 30 Oct roll-off, not a change in distribution. Insights were also frozen from 23:09 to 06:10 (identical numbers on fresh API reads for 7 h) and then moved again: Meta's lag, not a stall, noted so a flat night isn't misread later.
- **Change:** atlas/publish.py now retries a bare container ERROR once, with a new container after 30 s (tested against a simulated failure). Yesterday's slot was saved only because the run was attended; an unattended failure would have cost a slot, and a missed slot can break a dated part-two promise.

## 2026-11-05 daily review (12:20 UTC): no new posts yet; part twos for the breakouts
- **Numbers:** nothing has posted since Simon (1 Nov 20:10); Milo, the first Reel with the offer caption, posts at 14:00 today. Followers 10. 7 days (after Instagram's day rolled): 3,589 reached, 15 profile visits. 0 stranger comments, 0 requests.
- **Against the targets:** reach and follows can't move without posts; the outage cost 6 posts. No red flag fires (the queue is fresh to 5 Dec).
- **Change (decided by a rule set on 30 Oct: "if Hush part two lifts follows, write part twos for Fond and Summer"):** Hush part two converted about 6 follows from about 900 strangers, about 10x the standalone breakouts, so the rule fires. Part twos are written now for the three standalone breakouts, Fond (1,044), Summer (1,105) and Simon (1,071), each standing alone like Hush part two (no teaser on a part one that already posted; a 'Part two is up' comment goes on the original when it posts). They go in the 20:00 slots of 18-20 Nov, opposite the couples batch at 14:00, so neither experiment confounds the other; the 20:00 Reels they displace move to the end. Written lean (one writer each, one cold judge), per the budget principle.
- **How we'll know:** follows credited per Reel (6 h proportional rule) for the three sequels against the standalone 14:00 and 20:00 Reels of the same week; the rule to make every breakout a two-parter is 3 or more follows per 1,000 pooled over the three.

## 2026-11-04 review (23:20 UTC): a 2.5-day outage; the sequel brought the follows
- **Outage:** the session hit its weekly usage limit at about 12:30 UTC on 2 Nov and resumed at 23:00 UTC on 4 Nov. Nothing posted, no stats were logged and no comments were read for 58 hours. The queue moved exactly 3 days later (Milo now Thu 5 Nov 14:00); the two-parter teasers were changed to the new weekdays before any of them posted, so no dated promise was broken. Lesson: one long session is a single point of failure; the posting routine has no fallback when this session cannot run.
- **Numbers since 2 Nov 12:13:** Hush part two (14:10 on 1 Nov) grew from 593 to 896 strangers (30% skip, 4 likes); Simon from 1,056 to 1,071 (final). **Followers 6 to 10.** With nothing new posted, Hush part two was the only Reel still gaining reach (about +300), so the 4 follows came from it: about 13 per 1,000, matching the 2 follows in its first pool. Over its life Hush part two converted about 6 follows from about 900 strangers, against about 1 per 1,100 for the standalone breakouts (Summer, Fond, Hush, Simon). Small numbers, but it is now the strongest evidence we have, and it points the same way as the outside research: a continuation converts viewers into followers.
- **7 days:** 4,607 reached, 20 profile visits (0.43%, up from 0.34%). 0 stranger comments or name requests (the offer captions have not posted yet; Milo is the first).
- **Change:** the two-parter plan (Tessel 7-8 Nov, Ruby 9-10 Nov, Bramble 13-14 Nov) stays, now with a stronger prior. If the part ones convert like Hush part two, the next writers' batch is written as pairs. The read dates move with the queue: requests on 12 and 19 Nov, two-parters on 16-17 Nov, tight cuts from 8 Nov.

## 2026-11-02 daily review (12:15 UTC): two more breakouts, still no follows
- **Numbers (strangers):** Simon (C, name, the first 20:00 post) at 16 h: 1,056 reached, 26% skip, 69% watched, 1.61 views each, 7 likes, 0 sends. Hush part two (E, 14:10) at 22 h: 593 and still climbing (its wave came 05-12 UTC), 30% skip, 3 likes. Mothwing final 179, 43% (the weakest E opening); Hollow final 255, 26%. Followers 6, unchanged in 24 h although these two added about 1,650 reached. 7 days: 4,764 reached, 15 profile visits.
- **Slot tally:** 14:00: 5 of 11 past 300 (Summer, Frank, Fond, Hush, Hush part two). 20:00: 1 of 1 (Simon). 22:00: 0 of 9. The late-evening slot was the problem, not the second slot; 20:00 stays.
- **Against the targets:** skip under 50% and watched over 40%: met by every spoken Reel this week. Reach week on week: met (this week four Reels past 500). Sends or saves 1 per 100: missed (0 on both breakouts). Follower growth: missed: 0 follows from about 1,650 breakout reach in 24 h.
- **What the breakouts share, revised:** Simon is not a love story; it is a game everyone played ('Everyone does what Simon says'). With Summer (a nan who was right), Fond ('Take a coat') and Hush (a proposal shouted across a valley), the common thread is a premise built on something every viewer already knows, then made literal. Couples remain the strongest on likes (Hush 1.8 per 100). A sequel can break out: Hush part two, which opens on its own premise, is past 590.
- **Change today:** the follow-conversion experiment set up this morning (entry below): the name offer is caption line 1 on every queued Reel (from Milo, 14:00 today), 'Every name has a planet.' replaces 'Next stop' on 3-14 Nov end cards, and three dated two-parters (Tessel 4-5 Nov, Ruby 6-7 Nov, Bramble 10-11 Nov) end their part one on 'Part two, <day>: ...'. Measures and thresholds are in the entry below. The tight-cut test (3-14 Nov) is unchanged and balanced.
- **Next:** first tight-cut pair reads 5 Nov 14:00 (Mary). Requests read 9 Nov. If followers stay at 6 through Simon's and Hush part two's runs, the Reel itself is confirmed as the leak, which is what the experiment targets.

## 2026-11-02 (09:45 UTC): reach works, follows don't; the name offer was never visible
- **Numbers:** last 7 days 4,434 accounts reached, 15 profile visits (0.34%), followers 6. Four Reels past 1,000 strangers (Summer, Fond, Hush, Simon: 1,051 in 12 h at the new 20:00 slot). Summed over every Reel: 0.73 likes per 100 reached, 1 share and 5 saves ever, **0 comments from strangers ever** (all 16 counted comments are our own epilogues), 0 name requests.
- **Research (workflow follow-conversion: data analyst, web researcher, funnel audit, strategist, three critics):**
  - Every new follower (1 to 6) arrived 1-3 h after a burst of reach, about 1 per 1,100 strangers: normal for one-off short videos (about 0.4-2 per 1,000), far below serial or recurring-character accounts (about 7-10 per 1,000, case studies).
  - The decision happens inside the Reel: breakout viewers watch about one full play, so they see the end card, then do nothing. Each Reel is a finished postcard; 'Next stop' teases a planet nobody has seen and measured nothing (4.9 vs 4.8 visits per 1,000).
  - **The name offer has never been shown.** Under a Reel only the caption's first ~40 characters show; ours were cut to a posting-rate claim ('A new planet twice a day. Any name you l...'). The offer has never been on screen in a Reel.
  - Instagram: watch time, likes and sends rank Reels; 'how likely you are to follow the author' is predicted, with follows earned by the Reel as an input. Bait is asking for a specific word or emoji; open-ended invitations are fine. Linked Reels (Aug 2025) and a Series test (Jun 2026) point to serial Reels.
  - The profile (bio, pins: owner) is a secondary leak: it only sees about 15 visitors a week.
- **Changes (today):**
  1. **Captions (E1):** line 1 is the offer, 37 characters or fewer, 4 variants ('Leave any name. I'll find its planet.'); line 2 says what happens to a name. All 65 queued captions rebuilt; starts with Milo, 14:00 today.
  2. **End card (E3, single arm):** 'Next stop' is retired on the 24 Reels of 3-14 Nov. The narrator closes on a sign-off, 'Every name has a planet.' (3 variants; a series tagline like the 'No. N' eyebrow, so rule 1 doesn't apply; Elsewhere keeps 'Yours too.'). Both arms of the tight test get it, so that test stays balanced. Reels from 15 Nov keep their next stops until the verdict.
  3. **Requests are fulfilled by hand:** a request gets an undated in-voice reply at once, then a hand-written, voiced name planet (writer and stranger judge), not the silent template, and a dated reply once it passes its check. Offensive, public-figure and grief names are never auto-charted into a reply.
  4. **Dated two-parters (E2), from 6 Nov:** three regular 14:00 Reels end on 'Part two, <day>: ...' instead of the offer, with a part two in the next regular slot. Each part two is written and checked first and must stand alone and be at least as funny as part one, or part one posts unchanged.
- **How we'll know (set now):**
  - Requests (zero baseline: 0 from about 6,300 reached since the offer became line 1): on Reels from 2 Nov, 3 or more in a week is a signal (p about 0.07); 1-2 runs a second week; 0 after two weeks means captions and end cards aren't something strangers act on at our size, and the end card goes to each Reel's dedication (S2).
  - Comments on Reels posted before today (Simon, Hush, Hush part two, still gaining reach) are the concurrent control.
  - Follows: per Reel, each hourly rise credited across Reels in proportion to their reach gain over the previous 6 h (pairs credited as one unit); the 3-hour top-Reel rule as a sensitivity check. Baseline about 0.9 per 1,000. Two-parters succeed at 3 or more follows per 1,000 pair reach with at least 3 follows; fail at 1 or fewer over at least 1,000 reach.
  - Shares and saves can't be read in a week at our volume; they are context only.
  - Safety: if 48 h stranger reach per Reel falls by a third, or three posts in a row stay under 10 reach at 12 h, revert the caption line first.

## 2026-11-01 daily review (12:15 UTC): breakouts are love and family stories; the profile still doesn't convert
- **Numbers (strangers):** Hush final at 46 h: 1,138, 28% skip, 67% watched, 20 likes (1.8 per 100), 2 saves. Lantern final: 148, 41%. Hollow (22:09) at 38 h: 255, 26%, the best 22:00 post yet but short of 300. Mothwing (moved to 14:10) at 22 h: 162, 42% skip, the weakest E opening since Lantern. Followers 4 (no change in 24 h). 7 days: 3,407 reached, 13 profile visits.
- **Slot tally:** 14:00 posts 4 of 9 past 300 (Mothwing is not, so far); 22:00 posts 0 of 9 (Hollow 255 the closest). 20:00 starts tonight with Simon.
- **What the breakouts share:** each is about a relationship a viewer has: Summer (a nan who was right), Frank (a father who can't lie to his daughter), Fond (a couple's last 'I love you'), Hush (a proposal across a valley). The two with the most likes per 100 are the two love stories (Hush 1.8, Fond 0.5). The planets about a thing or a place rule with no relationship (Lantern, Mothwing, Sedge) hold strangers but don't spread. Batches 5 and 6 already lead with relationships; the next batch should lead with couples as well as families.
- **Change:** the owner's to-do now asks to pin the three biggest Reels (Hush, Summer, Fond) instead of the old picks, since 3,300 strangers have seen them and only 2 followed; a profile that opens on those three is the cheapest conversion fix left. Hush part two posts at 14:00 today; if it lifts follows (measure set 30 Oct), part twos for Fond and Summer follow.

## 2026-10-31 daily review (12:15 UTC): the slot effect holds; Halloween moves to 14:00
- **Numbers (strangers):** Hush (E, place, 14:16 on 30 Oct) at 22 h: 1,136 reached, 28% skip, 67% watched, 1.55 views each, 20 likes (1.8 per 100, our best), 2 saves. Fond final at 45 h: 1,039, 25% skip, 5 likes, 1 save. Lantern (E, place, 22:09) at 38 h: 148, 41%. Hollow (E, place, 22:09 on 30 Oct) at 14 h: 164, 27%. Followers 4 (+2 since 29 Oct, both during the Fond and Hush runs). 7 days: 4,391 reached, 16 profile visits.
- **Against the targets:** skip under 50% and watched over 40%: met by every E. Reach rising week on week: met for the first time (median reach of this week's posts about 250 against 114 last week, carried by Fond and Hush). Sends or saves 1 per 100: still missed (Hush 0.2). Follower growth: 2 in 2 days.
- **The slot finding is now firmer:** 14:00 UTC posts: 4 of 8 past 300 strangers (Summer, Frank, Fond, Hush). 22:00 UTC posts: 0 of 8 (Lantern 148 and Hollow 164 are the newest). One-sided Fisher p is about 0.04. The 20:00 slot starts tomorrow and is the test of whether it's the hour or the late evening.
- **Change:** Mothwing (the Halloween planet, fixed 31 Oct 22:00) moves to 14:00 today, so the last Halloween post gets the slot every breakout came from; tonight has no post. Its end card still teases Hush part two, which posts at 14:00 tomorrow.
- **Next:** if Hush part two lifts follows (the measure set on 30 Oct), write part twos for Fond and Summer, the other two breakouts.

## 2026-10-30 daily review (12:25 UTC): every breakout was posted at 14:00
- **Numbers (strangers):** Fond (E, place, 14:39) at 22 h: 1,034 reached, 25% skip (the lowest yet), 73% watched, 1.45 views each, 5 likes, 1 save; it took off between 05 and 10 UTC (401 to 1,029). Frank (B, name, 14:16) final at 46 h: 366, 30% skip, 75% watched, 1.59 views each, 0 likes, 0 sends. Sedge (E, place, 22:11) at 38 h: 128, 30%. Lantern (E, place, converted, 22:09) at 14 h: 148, 41%. Daisy final 40%, Charlie final 41%. **Followers 3** (the first new follower since 19 Oct, during Fond's run). 7 days: 3,365 reached, 18 profile visits.
- **Finding: the slot, not the version, separates the breakouts.** Every spoken short since 23 Oct by slot: 14:00 UTC: Max 127, Bella 114, Summer 1,103, Whisk 111, Daisy 108, Frank 366, Fond 1,034 (3 of 7 past 300). 22:00 UTC: Thessaly 116, Cinderwake 106, Fibb 120, Sefe 182, Charlie 113, Sedge 128, Lantern 148 (0 of 7 past 182). The kinds cross both slots (E place: Fond broke out at 14:00, Sefe, Sedge and Lantern didn't at 22:00; name: Summer and Frank at 14:00, Charlie not at 22:00), so this isn't the name/place effect. 3 of 7 against 0 of 7 is suggestive (one-sided p about 0.1), not proof. A reading: the voice and the planets are British (Mum, Nan, sausage rolls), and 22:00 UTC is 10 pm in the UK and early evening in the US; 14:00 is the UK afternoon and the US morning.
- **Change:** the second daily slot moves from 22:00 to 20:00 UTC from 1 Nov (8 pm UK, 3-4 pm US East), and the posting guard drops from 6 h to 5 h so a 14:xx post doesn't push the 20:00 one to 21:07. Halloween keeps 22:00 (Hollow tonight, Mothwing tomorrow). The tight-cut test still alternates its slot, so it stays balanced. 27 queued Reels moved.
- **How we'll know:** breakouts (past 300 strangers at 48 h) and median reach for 20:00 posts against 14:00 posts over the next 10 days of each. If 20:00 still never breaks out, try both posts in the daytime (for example 10:00 and 16:00).

## 2026-10-29 daily review (12:40 UTC): the payoff comes after most strangers have gone
- **Numbers (strangers):** Daisy (E, name) final at 46 h: 108 reached, 40% skip, 54% watched, 0 likes, 0 sends. Sefe (E, place) at 48 h: 182, 33%. Charlie (C, name) at 38 h: 113, 41%, 1 share. Frank (B, name) at 22 h: 183 and climbing (his morning pool arrived 05-12 UTC), skip down to 36%, 65% watched, 1.58 views each. Sedge (E, place) at 14 h: 115, 29%. Followers 2.
- **Against the targets:** skip under 50%: met by every E and every name planet. Watched over 40%: met by E (median 54%). Reach rising week on week: missed (median 116 last week, 114 this week; only Summer has left the test pool). Sends or saves 1 per 100: missed everywhere (about 3 in 2,250 strangers). Likes: about 0.5 per 100, against a typical 3-5. Follower growth: missed (0 follows from 11 profile visits in 7 days).
- **The next stop didn't move profile visits.** Account insights by Pacific day: 20-25 Oct (before the next stop) 20 visits from 4,120 reached, 4.9 per 1,000; 26-28 Oct (with it) 6 from 1,263, 4.8 per 1,000. The "1 per 1,000" baseline in the backlog came from one 24 h reading and was wrong. It stays (no sign of harm), but it isn't the follow lever. Visits that don't convert point at the profile (owner tasks).
- **Finding: strangers leave before the payoff.** Voiced timings of the 12 posted spoken shorts (scratchpad/short_preview.py): the last beat (the turn) starts at 7.3-8.9 s and the end line lands at about 11-13 s; since the next stop, Reels run 16.5-20 s voiced. Strangers' average watch is 5.5-10.8 s (median about 8.5 s), and it doesn't grow with length. So the median stranger leaves around the turn and never reaches the end line, the laugh or ache that likes and sends would come from. That fits the numbers: E and the name planets fix the first second (skip 29-40%), but likes and sends stay near 0 on every version.
- **Change:** a timing rule in docs/HOUSE_RULES.md (the payoff before the median stranger leaves): the turn on screen and in the voice by about 5.5 s, the end line by about 9 s, two beats at most, a title of 7 words or fewer, voiced total 13 s or less with the next stop. Batch 6 (No. 067-078, all E) is written to it now, in the writers' room. Its Reels go into the queue one a day from 3 Nov, opposite a Reel from the current queue on the same day, so tight against standard is compared in the same week. The queue behind moves back.
- **How we'll know:** at 48 h, tight E against standard E (place against place, name against name): watched % (expected up mechanically), likes per 100 and sends or saves per 100 pooled over 6 Reels each, and reach. If pooled likes plus sends per 100 at least doubles with skip no worse, every later batch is tight and the standard queue gets a tightening pass.

## 2026-10-29 (02:10 UTC): the account funnel, first look
- **Numbers (account insights, last 28 days):** 2,815 accounts reached, 25 engaged, 21 profile visits, 0 link taps, 0 follows (followers still 2). In the last 24 h: 276 reached, 1 profile visit.
- **Reading:** about 0.75% of the people a Reel reaches open the profile. That is low but within the normal range for a small account. None of the 21 followed. With 21 visits, a 10% follow rate would give about 2, so 0 is weak evidence on its own. The grid (montage of the last 12) is a consistent run of illustrated cards with a headline each, so the grid isn't the obvious leak. The bio still says "One a day", the name field has no search words, and nothing is pinned. Those are owner tasks (docs/OWNER_TODO.md); the API can't edit the profile.
- **Changed:** `stats` now logs the last 7 days of reach, profile visits and accounts engaged with the follower count, so every review sees the funnel and not just the follower total. (First tried 24 h, but Instagram counts account insights by its own Pacific day, so just after its midnight that window read 0. Last 7 days at 07:10 UTC 29 Oct: 2,210 reached, 11 profile visits, 0 follows.)
- **How we'll know:** if visits rise with reach and follows stay at 0 for another 20 or more visits after the bio and pins change, the profile is the leak. If visits stay under 1% of reach, the Reels don't make people curious about the account, and the fix belongs in the Reels (the end card's "next stop" promise is the lever there).

## 2026-10-28 daily review (12:20 UTC): rule met, the place planets become atlas cuts
- **Numbers (strangers):** Daisy (E, name, 14:19) at 22 h: 108 reached, 38% skip, 55% of 19 s watched, 1.39 views each. Charlie (C, name, 22:09) at 14 h: 110 reached, 40% skip, 55% watched, 1.40 views each, and the account's first share. Sefe (E, place) at 38 h: 182, 33%. Whisk (B, place) at 46 h: 111, 59%. Followers 2.
- **The table now:**
  - B: name Max 40 | place Cinderwake 55, Fibb 64, Whisk 59
  - C: name Bella 34, Charlie 40 | place Thessaly 53
  - E: name Summer 32, Daisy 38 | place Sefe 33
  Every name planet, in any version and at either hour, held strangers at 32-40%. Every place planet in B or C lost 53-64%. The one place planet cut as E held at 33%. Charlie, the name planet posted at night, held at 40%, so the hour isn't it (Whisk already showed that).
- **Decision (rule set 27 Oct):** Daisy came in at 38%, under 40%, so the 12 queued place-planet B/C shorts became E: Lantern, Hollow, Mothwing, Kess, Orrin, Tessel, Lode, Selk, Bramble, Luma, Lull, Brumm. Each gets its entry's own dedication ("A planet for people who leave the porch light on.") above the title, with the sub kept where it carries the premise. The name-planet B/C shorts keep their versions, since they already hold strangers, and so does batch 4's crossed design.
- **Engine fix found on the way:** five of the dedications wrap to two lines and ran into the title. A wrapping dedication now grows upwards (atlas/reel.py). The previews are clean, and no Reel already rendered has a wrapping dedication.
- **Rendering:** the 12 are held and rendering in posting order (Lantern first, 29 Oct 22:00). Each is released after its frame and voice check.
- **Still open:** sends. Charlie's single share is the first in about 2,400 strangers.

## 2026-10-27 daily review (12:30 UTC): it isn't the hour; the atlas cut holds strangers on any planet
- **Numbers (strangers, `python -m atlas score`):** Sefe (E, place, posted 22:12) at 14 h: 168 reached, 31% skip, 44% of a 20 s Reel watched, 1.22 views each, 1 like, 0 sends. Whisk (B, place, 14:12) at 22 h: 110, 59%. Fibb (B, place, 22:02) at 38 h: 120, 64%. Summer at 46 h: 1,103, 32%, 1 save. Followers 2. Still no share on any Reel.
- **The slot hypothesis fails:** Whisk is a place planet posted in the afternoon and skipped 59%, like the place planets posted at night (53-64%). The hour isn't what separated yesterday's two groups.
- **What the table shows (new in `score`: version x kind):**
  - B: name Max 40 | place Cinderwake 55, Fibb 64, Whisk 59
  - C: name Bella 34 | place Thessaly 53
  - E: name Summer 32 | place Sefe 31
  In B and C, name planets hold strangers far better than place planets (34-40% against 53-64%). The atlas cut (E) holds both kinds at about 31%: Sefe is the first place planet under 50%.
- **What E changes:** in the engine, E is B with a dedication line above the title ("A planet for people who keep every compliment.", not read aloud), usually no sub, and tender atlas-style writing. So the lever is one of those three: the dedication line names a person in the first second (which is what the name planets do), the shorter hook, or the writing. Two Reels can't separate them.
- **Change today:** `score` now shows each Reel's planet kind and a version x kind table, so this comparison updates itself every run.
- **Decision for tomorrow's review (28 Oct), set now so it isn't fitted to the data later:** Daisy (E, name, 14:00 today) and Charlie (C, name, 22:00 today) report their first pools overnight. If Daisy skips 40% or less, the atlas cut has held three for three, and the queued place-planet B/C shorts become E: kicker = the entry's own "A planet for..." hook, title kept, sub cut where the dedication now does its job, starting with Lantern (29 Oct 22:00) and Kess (1 Nov). Name-planet B/C shorts stay as they are, since they already hold strangers and keep the B/C arms alive. If Daisy skips over 50%, E's two results were luck: keep the queue and wait for the 8 Nov verdict.
- **Untouched problem:** sends. 2,000 strangers, 0 shares, 3 saves. If the atlas cut keeps more people watching, the next lever is the reason to send (the person in the dedication is the person to send it to). Revisit after the E decision.

## 2026-10-26 daily review (12:35 UTC): afternoon posts hold strangers better, or name planets do
- **Numbers (strangers, `python -m atlas score`):** Bella (C) at 46 h: 114 reached, 34% skip, watched to the end (one looper), 2 likes, 0 shares or saves, so it fails only the send line. Willow (D, silent) 116, 74% skip. Summer (E) 1,103 reached, 32% skip, 58% watched, 8 likes, 1 save. Fibb (B, the first Reel with the next-stop end card) 118 at 14 h, 64% skip. Followers 2. No Reel has a share; 3 saves in total.
- **Against the targets:** skip 60% or less: Summer, Bella, Max, Thessaly, Cinderwake (Fibb misses). 40% watched: Summer, Bella, Max, Cinderwake. 1 send per 100: nobody. Follows: none from 1,100 reached.
- **Finding:** among the spoken shorts, every one posted in the afternoon held strangers better than every one posted at night. Summer 32%, Bella 34%, Max 40% (posted 14:10, 14:09, 18:09) against Thessaly 53%, Cinderwake 55%, Fibb 64% (all about 22:05). The pools also arrive at different hours: a 22:00 post meets its strangers at 00-05 UTC (the Americas' evening); a 14:00 post meets them at 05-09 UTC the next morning (Europe's morning, Asia's afternoon). Summer was the exception: its pool came at 16-20 UTC the same day and grew to 1,100.
- **Checked and ruled out:** the opening. Frames at 0, 0.4, 0.9 and 1.6 s of all nine posted shorts (scratchpad/review26/) share one grammar: a two-line hook, an onset change at 0.4 s, figures on a horizon. Nothing in the first second separates the low-skip group from the high-skip one, apart from the voice (the two silent D cuts skip 74%).
- **The confound:** the slot split is also a planet split. The three afternoon Reels are name planets (Max, Bella, Summer), and the three night Reels are place planets (Thessaly, Cinderwake, Fibb). Three against three with no overlap happens by chance about 1 time in 20, for either explanation. The API can't separate them by audience: it returns no audience-by-country data for an account this small (tried `reached_audience_demographics`: empty).
- **What breaks it:** the queue already crosses them. Whisk (place, B, 14:00 today), Sefe (place, E, 22:00 today), Daisy (name, E, 14:00 27 Oct) and Charlie (name, C, 22:00 27 Oct) give a 2x2 by the morning of 29 Oct. The E verdict must use it: Summer (name, afternoon) against Sefe (place, night) differs in three ways at once. Judge Sefe against Fibb and Cinderwake (same slot and kind), and Daisy against Bella and Max.
- **Changes today:**
  1. `score` now shows each Reel's posting hour and the spoken shorts' medians by slot.
  2. The second slot ran out after Hush (30 Oct), so from 31 Oct the queue had dropped to one a day until 18 Nov. The 18 November shorts now post two a day (14:00 and 22:00 UTC) from 1 to 9 Nov. Their order is unchanged, so every "Next stop" end card is still right (nextstop/apply.py: no changes).
  3. The queue now ends on 9 Nov: new planets go to the writers' room now (BACKLOG).
- **Then:** if the slot explains it (the place planets skip less in the afternoon and the name planets more at night), move the night slot earlier. If the planet kind explains it, the new planets lean to name planets.

## 2026-10-25 20:15 UTC: the first Reel past the test pool, and nobody follows
- **Summer (E, the first narrated atlas cut), 6 h:** 974 strangers, 1,440 views, 32% skip, 58% watched, 7 likes, 0 shares, 0 saves.
  - It is the first Reel past the 100-150 ceiling, and it got there by 4 h, from a 14:00 post.
  - The silent atlas cut Willow (same style) stopped at 113 with 75% skip. The voice is the difference.
- **The new bottleneck, the funnel:** last 24 h, 983 accounts reached, 1 profile visit, 8 accounts engaged, 0 follows (followers still 1). Viewers watch but have no reason to come back: no visible series promise, no next-episode hook, no character on screen they'd want more of.
- **Action:** a research workflow (wp10f470w) on turning Reel reach into follows (official Meta guidance, measured case studies, a skeptical critique of our end card, caption and grid). It reports an evidence-ranked plan for tomorrow's daily review. Measure: follows and profile visits per 1,000 reached.

## 2026-10-25 daily review (12:15 UTC)
- **Numbers (strangers only):**
  - Pebb (A, silent) at 48 h: 148 reached, 58% skip, 26% watched, 0.7 sends per 100. It fails.
  - Sooner (D, silent) at 48 h: 23 reached, 74% skip. It fails.
  - Cinderwake (B), 38 h: 105 reached, 55% skip, 49% watched, 0 likes.
  - Bella (C), 22 h: 108 reached, 34% skip (the best yet), 2 likes (1.9 per 100), 1.5 views each.
  - Willow (D), 14 h: 112 reached, 75% skip, 16% watched.
  - Followers: 1.
- **Against the targets:**
  - Skip under 50%: only Max (40%) and Bella (34%), both voiced.
  - 40% watched: only the voiced shorts.
  - 1 share or save per 100: none.
  - Followers: none.
- **The pattern, now over 9 Reels:**
  - Voiced: skip 34-55%, watched 39-49%.
  - Silent: skip 58-75%, watched 10-37% (Pebb, Sooner, Willow, Veyra, Ovo).
  - No silent Reel has beaten any voiced one on skip.
  - The A/B/C test was meant to run to about 6 Reels a version (8 Nov), but the silent arm has lost every comparison so far, and RESEARCH.md ranks speech in the first 3 s as the strongest lever.
- **Change:** the silent short arm (A) ends early. The 9 queued A shorts (Fibb tonight, Frank, Mothwing, Milo, Tessel, Will, Bramble, Grace, Brumm) become B, read by the narrator, and re-render in posting order. The test continues between voiced styles: B (narrator), C (second person, "You've just landed..."), E (the atlas cut, narrated, from 08:20 today).
  - Name requests stay silent (A), so the voice never mispronounces a requester's name; they are scored as "request", outside the test.
- **Measurement fix:** Bella's average watch reads 43 s on a 14 s Reel, which means one viewer left it looping (about 2 h of total watch time). The scoreboard now caps watched at 100% and flags it with *, so one looper can't pass the watch line for everyone.
- **Still the open problem:** sends. 2 saves and 0 shares from about 990 stranger reaches. The end-card send line has been live since Bella and Willow; read it on the next six.

## 2026-10-25 08:20 UTC: the silent atlas cut loses three-quarters of strangers in the first second
- **Numbers (strangers):**
  - Willow (D), 10 h, past its morning showing: 111 reached, 75% skip, 17% watched, 0 likes.
  - Sooner (D), 42 h: 23 reached, 74% skip; it never got a wider showing.
  - The shorts on their first showings: 35-58% skip.
  - Bella (C, second-person voice), 18 h: 105 reached, 35% skip, 1 like, about 1.5 views each. Its average watch reads 44 s on a 14 s Reel, almost certainly one viewer leaving it to loop, so not counted yet.
- **Pattern by sound:** every voiced short held strangers better than every silent Reel.
  - Voiced (B, C): skip 35-55%, watched 39-55%.
  - Silent short (A, Pebb): 58% skip, 26% watched.
  - Silent atlas cut (D): 74-75% skip, 17-37% watched.
  - RESEARCH.md already ranks speech in the first 3 s as the strongest measured retention lever.
- **Decision:** don't spend another slot on a silent atlas cut, and don't drop the atlas style on the strength of its silence alone. The six queued atlas cuts become **version E**: the same pictures and words, read by the narrator (the cartographer reading the journal, which is what the style is).
  - Summer (14:00 today) is re-rendered and checked (voice WER 3%); Sefe, Daisy, Sedge, Fond and Hush render next.
  - Scored as short-E.
- **How we'll know:** if E also loses about three-quarters in the first second over Summer and Sefe, the second slot goes to shorts from 28 Oct. If E holds near the voiced shorts, the atlas style stays, voiced.

## 2026-10-24 daily review (12:30 UTC)
- **Numbers (strangers only):**
  - Thessaly (C) at 48 h: 116 reached, 53% skip, 39% watched, 1.7 likes per 100, 0 sends. It fails the watch line by a point and the send line.
  - Pebb (A), 38 h: 148 reached, 58% skip, 26% watched, 1 save (0.7 per 100).
  - Cinderwake (B), 14 h: 102 reached, 55% skip, 49% watched, 0 likes, 0 sends. Its main showing came at 2-6 h, overnight, then stopped near 100.
  - Sooner (the first D), 22 h: 22 reached, 74% skip. It never got the morning showing the shorts get; it looks like it failed its first small test. That is one Reel. Willow (D) posts tonight.
  - Account, last 6 days: 639 reached, 9 profile visits, 0 follows. Followers: 1.
- **Against the targets:** skip under 50% missed by every Reel; 40% watched met only by the voiced B shorts (Max 46%, Cinderwake 49%); sends or saves: 2 saves and 0 shares from about 740 stranger reaches over all Reels (0.27 per 100, target 1); follower growth none.
- **Patterns:** the ceiling holds (every short stops at 100-150 strangers). The voice keeps people watching (B 46-49%, C 39%, A 26%).
- **Diagnosis, the send line:** no short says who to send it to. RESEARCH.md finding 1 names the identity line ("A planet for people who...", "Every Bella gets this planet") as the send mechanic. It is not on screen in any A/B/C short (their titles are premise jokes), and only small on D's first frame. The caption opens with it, but few people read captions.
- **Change:** the end card now closes on a short dedication under the planet's name and last line: "For people who save the good plates for best.", "Every Bella gets this planet." Written by hand for all 33 queued shorts (short.end_kicker, at most about 10 words) and added to the request template ("Every <Name> gets this planet."). The first second doesn't change, so the skip rate shouldn't move; the end card gets 0.5-1 s longer so the line can be read. Bella (14:00 today) is re-rendered and checked; the other 32 render in posting order (about 9 min each, 5 h).
  - Not done, and why: a "send this to..." line in the caption (Meta demotes share-bait on Facebook, and few read captions); the identity line on frame 0 (more to read in the first second, where the skip is decided).
- **How we'll know:** sends and saves per 100 on the next six shorts against 0.27 per 100 so far. A first share would already be news.
- **D:** decide on Sooner, Willow and Summer together (27 Oct), not on Sooner alone, since one Reel that never got shown says little about the format.

## 2026-10-23 20:10 UTC: the showings arrive at a time of day, not an age
- **Symptom:** Sooner (023, D, posted 14:15 UTC) has 8 strangers at 6 h. The 22:00 posts had 31-56 by then.
- **Reach over time, by clock time (`stats_history.jsonl`):**
  - Max (posted 18:09): 14 by 06:09, 126 by 10:09.
  - Thessaly (posted 22:10): 31 by 04:10, 117 by 06:10.
  - Pebb (posted 22:09): 56 by 04:09, 141 by 06:09.
  - Maren (posted 21:15) is the exception: it rose gradually for 24 h.
- **Reading:** each short's main jump (about 100 strangers) lands between about 04:00 and 10:00 UTC, whenever it was posted. The posting time changes how long a Reel waits for that jump, not how far it goes (116-145 each time). So the 14:00 slot is probably not the problem.
  - A guess, not checked: 04:00-10:00 UTC is late morning to afternoon in South and Southeast Asia, so the first test pool may be weighted there. Instagram only shows audience location from 100 followers.
- **Check:** Sooner should jump tomorrow between 04:00 and 10:00 UTC.
  - If it is still under 20 at 12:00 UTC on 24 Oct, the 14:00 slot or the D cut is the cause. The two formats swap hours each day, so later Ds at 22:00 will separate the two.
  - Cinderwake (22:00 tonight) lands in the same morning window, which will also show whether two Reels on the same morning split one pool.
- **Change:** none. The schedule already balances the hours across formats.

## 2026-10-23 daily review (12:17 UTC)
- **Pebb (short-A, the first with its punchline drawn on screen), 14 h:**
  - 145 strangers reached, the most of any Reel at that age.
  - Its first 56 viewers were the best audience yet: 24% skip, about 2.3 views each (replays), and 1 save.
  - The wider audience behaved like every other Reel's: 57% skip, 26% watched, 0 likes. Overall it has 0.7 sends per 100.
- **Pattern 1, the ceiling:** every Reel stops at about 100-145 strangers (Ovo 100, Max 127, Thessaly 116, Pebb 145). That looks like Instagram's first test pool, and nothing has earned a wider showing yet. That needs stronger watch and send signals inside the pool.
- **Pattern 2, voice and watch time:** the voiced shorts hold viewers longer than the silent one: B (Max) 46%, C (Thessaly) 39%, A (Pebb) 26%.
  - That is one Reel each, so it's a hypothesis.
  - If it holds, the silent atlas cut (D) starts at a disadvantage on watch time; its first read is Sooner's at 48 h.
- **Change (measurement):** the scoreboard now shows loops (views per stranger), because replays count toward watch time and Pebb's first audience replayed it. Pebb is at 1.12 overall; every Reel so far is between 1.03 and 1.33.
- **Next:**
  - Sooner (the first D) posts at 14:00 today and Cinderwake (B, revised) at 22:00.
  - Pebb's 48 h read is tomorrow at 22:09.
  - Sooner's 48 h read (25 Oct 14:00) decides whether to write more D planets.

## 2026-10-22 daily review (12:12 UTC)
- **Against the targets (strangers only):**
  - Max (short-B, 42 h): 127 reached, 40% skip, 46% watched, 0 likes, 0 shares or saves. It meets the skip and watch lines but fails the send line.
  - Thessaly (short-C, 14 h): 116 reached, 53% skip, 39% watched, 2 likes (1.7 per 100). Those are the first likes on any short.
  - Followers: still 1.
- **Slot test:** Thessaly (22:00 UTC) had 113 strangers at 6 h; Max (18:09 UTC) had 0 at 6 h and 14 at 12 h.
  - This is one pair, so it's not proof, but it is the biggest gap we've measured.
  - The 22:00 slot stays. The new 14:00 slot alternates between the two formats, so it can't bias the format test.
- **Changes since yesterday (each logged above):**
  - All 28 queued shorts are revised so their joke is visible on screen. Twenty-seven are re-rendered and checked; four are left in the queue.
  - A fourth version, D (the atlas cut), is added. All 8 are released for 23-30 Oct.
  - Posting goes to 2 a day from 23 Oct.
  - New props: a dog, armchairs, sleep Zs.
  - The render queue now survives the idle container, and requests fit a two-slot day.
- **Next reads:**
  - Pebb at 22:00 tonight: the first short with a visible punchline. Compare its likes and sends per 100 with Max (0) and Thessaly (1.7).
  - Sooner at 14:00 tomorrow: the first D. Its 48 h read is 25 Oct; it decides how many new D planets to write for 31 Oct onward.
  - A second props pass for Will and Luma (the dogs their lines mention) before they post on 9 and 13 Nov.

## 2026-10-21 23:30 UTC: the joke is only in the text
- **Symptom:** strangers stay but never act. Max: 127 reached, 40% skip, 46% watched, and 0 likes, 0 shares, 0 saves. Thessaly has just posted.
- **Looking at the frames, not the numbers:** in Max, Thessaly and Pebb (next) the picture barely changes after the onset, and the punchline is a sentence over the same picture.
  - Thessaly: "Then, this afternoon, it rains down." The frame shows the same three people with umbrellas on their feet, with no rain landing on them.
  - Pebb: the "ball" that orbits reads as a moon. Nothing shows who chewed it. The end says "Now she throws two." over one ball.
  - Viewers on a silent feed reward what they can see; a joke you have to read earns a nod, not a like or a send.
- **Change:** beats and the end card can now carry their own onset, so the punchline lands on screen as an event with a sound hit (`onset` per beat, `end_onset`; existing shorts render byte-identical).
  - Workflow wi4pqkela revises the 28 queued shorts so each frame shows its line and the end card shows the joke. It changes the picture first; voiced B/C versions keep their words so the voice test stays clean.
  - Each revision gets a sound-off stranger judge and a fix pass. Then any missing props get built, and the shorts are re-rendered, checked and swapped in, Pebb first.
- **How we'll know:** likes and sends per 100 strangers on the revised shorts against Max and Thessaly (both 0 so far). The A/B/C versions stay interleaved, so the format test is unaffected.

## 2026-10-21 daily review (12:15 UTC)
- **Against the targets (strangers only):**
  - Max, the first short (18 h): 125 reached, 41% skip, 46% watched. It meets the skip and watch lines; the old long cut (Maren) is at 61% and 17%. The format change works where it was meant to: people stay.
  - Luna, the long cut (48 h): 3 reached, a fail.
  - Veyra and Ovo (48 h): fails, as recorded.
  - Followers: still 1.
- **What isn't moving:** nobody acts. Max has 0 likes, 0 shares and 0 saves from 125 strangers. Sends at 0 of 125 is within chance (we'd expect about 1). Likes at 0 is unusual: small accounts usually see 2-5 per 100.
- **Change today (measurement):** the scoreboard now shows likes per 100 strangers (one of Instagram's three top signals per docs/RESEARCH.md, and the one we weren't tracking) and reach at 6 h (for the 22:00 slot test). Nothing creative changes on the strength of one short: the A/B/C test needs about 6 of each version before it means anything.
- **Next:** Thessaly (version C, second-person POV with voice) posts at 22:00 tonight. Max's 48 h read is tomorrow at about 18:10. If likes stay near 0 across the first five shorts while watch holds, the end card is the suspect: the 2 s card gives the turn but no moment to react to. The fix to try then is a final beat that lands the joke on screen.

## 2026-10-21 06:15 UTC: Max at 12 h, and the slot moves to 22:00 UTC
- **Max at 12 h:** reach 14 (strangers about 11), skip 44%, about 44% of the Reel watched. Retention is the best of any Reel so far (Maren: skip 59%, 18% watched), but its reach is about a quarter of Maren's at the same age.
- **When the showings came:** Max gained nothing from 18:09 to 23:00 UTC, then all 14 between 23:00 and 06:00 UTC. Maren (posted 21:15) was being shown within 2 h and gained 58% of its reach between 22:00 and 06:00 UTC. Luna (12:24) never started. The only hourly-tracked Reels both find their strangers in the US evening.
- **Change:** the daily slot moves from 18:00 to 22:00 UTC from today (Thessaly tonight). Halloween already posts at 22:00, so every short is now at one hour; the request queue uses the same slot (SLOT_HOUR) and Halloween rows are flagged fixed_date. Also fixed: Elsewhere (000) was still waiting for Hush part two, which is held, so it would never have posted; it now stands alone.
- **08:09 UTC (14 h):** Max jumped from 20 to 42 reached in an hour (European morning), with skip down to 32% and about half the Reel watched. A second wave of showings, and the best retention yet: the short cut is doing its job once it is shown. The slot question is about how fast the first showings start, not whether they come.
- **09:08 UTC (15 h):** Max is at 120 reached and 151 views, our biggest Reel so far, with 41% skip and about 46% watched: it meets the skip and watch lines. Most of it came 07:00-09:00 UTC, so showings arrive in waves at any hour and the case for the slot move is weak. Keeping 22:00 anyway, because one fixed hour for every remaining short (Halloween included) keeps the format test clean; it is a constant now, not a claimed improvement. Shares and saves are still 0, the line that's left.
- **How we'll know:** compare reach in the first 6 h and at 12 h for Thessaly, Pebb and Cinderwake against Max (0 at 3 h, 14 at 12 h). If 22:00 doesn't beat 18:00 on first-6 h reach across those three, try 01:00 UTC.

## 2026-10-20 21:10 UTC: watch, Max has no showings after 3 h
- **What:** Max (013, short-B, posted 18:09 UTC) has reach 0 and views 0 at 1, 2 and 3 h. The media is fine (REELS, shared to feed, thumbnail present). Maren had 3 at 1.9 h and 12 at 3.2 h.
- **Pattern so far (n=5 Reels):** the two Reels posted in the European/US daytime both stalled: Luna (12:24 UTC) has been stuck at 2-3, and Max (18:09 UTC) is at 0. The three posted 21:00-03:00 UTC (Veyra 00:07, Ovo 03:00, Maren 21:15) all reached 37-100 strangers. By chance alone that split has odds of about 1 in 10, so it's a hypothesis, not a finding. Other candidates: an account-level limit (Account Status is still unchecked; it's the owner's top item) or slow first showings that catch up.
- **22:08 UTC (4 h):** reach and views still 0, but average watch time now reads 27 s, so someone has watched it and reach is lagging behind watch time in the API. That points to slow reporting more than no showings. Keep watching.
- **Next:** read Max at 6 h and 12 h. If it is still under 10 at 12 h, treat the slot as the likely cause and test a 23:00 UTC slot for the next three shorts (Thessaly, Pebb, Cinderwake), then compare first-12 h reach. Ask the owner once, in the morning, to check Account Status.

## 2026-10-20 daily review (12:15 UTC)
- **Numbers (strangers only, `python -m atlas score`):** Maren, 34 s, 15 h: reach 68 and still rising about 4-5 an hour; skip 61%; watch 6.4 s (19% of the Reel); 0 shares or saves. Its first test audiences skipped 29-43%, and the wider pools from hour 6 on about 60% (the usual cold-start shape). Luna is stuck at reach 3 at 24 h. Veyra 62% skip, 1.5 s; Ovo 73%, 4.3 s. Followers: 1.
- **Against the targets:** skip under 50% missed (61%); 40% watched missed (19%); 1 send or save per 100 missed (0); follower growth none. The one positive: Maren is getting steady stranger distribution, so a full account hold is ruled out (Luna was probably a weak first test).
- **What it means:** strangers give the long cut about 6 s and leave before its payoff (25 s+). This is the evidence behind the switch to the short, hook-first format, whose first Reel (Max, version B) posts tonight at 18:00 UTC.
- **Change today:** measurement. The test is judged on each Reel at 48 h, but posts older than 12 h were only snapshotted every 6 h, so a 48 h read could be 3 h off. The hourly run now pulls every post up to 50 h old (`stats --recent 50`): one more API call per live post, well inside the budget.
- **Next read:** Max at 48 h (22 Oct, 18:00 UTC); the first three versions (Max B, Thessaly C, Pebb A) by 24 Oct.

## 2026-10-20: research back; the format and the cadence change
- **Symptom (corrected):** Veyra and Ovo were 16 s Reels, not 20-37 s. Ovo reach 100, 73% skip, 3.9 s average watch (about 24% of its length). Veyra's 11.3 s watch includes our own early plays (it read 75 s at reach 2), so strangers watched about 2-7 s. Luna (34 s): reach 2, frozen from 8.9 h to 10.7 h, posted about 4 h before the API block.
- **Findings (docs/RESEARCH.md, docs/PLAN.md):** the first 2-3 s decide distribution (Meta's Reels card predicts "watch less than 3 s"); sends per reach drive non-follower reach; speech in the first 3 s is the strongest measured retention lever; motion onset, not ongoing motion, grabs attention; nothing supports 3+ posts a day; Meta's spam policy names high-frequency, repetitive posting.
- **Hypotheses ranked:** (1) a recommendation hold on the account (Luna got no stranger showing at all); (2) a near-still first second with a wide shot and tiny joke; (3) payoffs at 20-30 s when strangers leave at about 4 s; (4) no voice or character, and the reason to send is the smallest text; (5) every Reel looks alike.
- **Changes:** posting rate 8 a day -> paused, then 1 a day; the 39 queued long Reels held; the owner asked to check Account Status; a short, hook-first format with a 0.4 s onset event; the narrator's voice (atlas/voice.py) as test version B; a labelled A/B/C format test.
- **Update 20 Oct 00:30 UTC:** Maren (34 s, posted 21:15) went from reach 3 at 1.9 h to reach 12 at 3.2 h, skip 29%. So the account is getting stranger test showings again, which weakens the account-hold hypothesis (Luna may just have drawn a poor first test). Account Status is still worth checking. The format plan is unchanged: the retention problem stands on its own.
- **How we'll know:** Luna and Maren at 48 h (21 Oct) say whether the account is held. Then, per version over about 5 Reels at 48 h: skip 60% or less, at least 40% of the Reel watched by strangers, at least 1 share or save per 100 reached. If no version passes after about 30 Reels, rethink the concept (for example, a recurring character series), not the posting rate.

## 2026-10-19: low reach and high early skip
- **Symptom:** Ovo reach 100 with a 73% skip rate and 3.9 s average watch on a 16 s Reel (corrected 20 Oct; it was logged as 20 s). Veyra 58% skip. Luna and Maren reach 2-3 after several hours. 1 follower.
- **Hypotheses:**
  1. Frame 1 doesn't stop the scroll: a static landscape with no motion and a text block to read.
  2. Text-only with ambient sound is weak against voiceover and music in the feed.
  3. The account is held back after the 19 Oct API block, or as a new API-only account.
  4. Posting volume and timing.
- **Action:** research across four angles, plus a critique of our actual Reels and a ranked plan (the reels-research workflow, 2026-10-19). Building waits until the plan is in. Findings will go in docs/RESEARCH.md.
- **Missed:** this should have been opened as soon as Ovo's 73% skip appeared, not after the owner asked.
