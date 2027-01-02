# The hourly routine

This is the whole routine for @atlas.in.elsewhere, written so that a session with no memory of earlier work can
run it. The scheduled task only says "follow docs/ROUTINE.md"; this file is the source of truth and changes with
the work. Written 26 Nov 2026. It replaces the scheduled task's old wording, which named helpers in a scratch
folder that the 17 Nov container restart wiped; they were rebuilt in `tools/`.

**Goal:** 50,000 followers, from the content alone. The bot is the creator. It makes the creative and strategic
decisions (format, story, look, cadence) on the evidence. The owner's ideas are suggestions to weigh, not orders.
The owner only does what software physically can't (docs/OWNER_TODO.md). Before the first run, read
"Operating principles" and "Posting rate" in docs/BACKLOG.md, the decisions at the top of docs/PLAN.md, the newest
three entries in docs/DIAGNOSIS.md, and docs/HOUSE_RULES.md before writing any planet.

## Hard rules (never break these)
- Post only through the official Graph API (`python -m atlas ...`). No scripted logins, no browser automation.
  Never log a password. Never use the app secret.
- The token lives in one of two places, both set by the owner, never by the bot:
  - (preferred) a **network secret** for `graph.instagram.com`, saved through the secure credential form
    (request_credential). The session's proxy adds it to each request as `Authorization: Bearer ...`, so no code
    ever sees it. `content/auth_mode.json` (`{"mode": "proxy", "host": "graph.instagram.com"}`) switches the
    code to this mode; write it once get_environment lists the secret (the check can't use the secret without it),
    and keep it only if `python -m atlas token` then passes.
  - or the environment variable `IG_ACCESS_TOKEN`, which the owner sets in the cloud environment's settings. It
    wins over the network secret when both exist.
  Never print it, write it to a file in the repo, commit it, or ask the owner to paste it (or any key or
  password) into the chat. When reporting on it, say only "set" or "not set" and its length.
- No automated engagement with other accounts: no likes, follows or comments on anyone else's posts. Comment
  only on our own posts.
- Requests marked `needs_owner` are never posted automatically.
- Don't work around a permission or safety denial; report it. Don't search the filesystem for credentials.
- Push only to branch `claude/compassionate-noether-2ck4tj`, and open no pull requests. Put no model names in
  commits. End each commit message with the attribution lines your session's system reminder gives.
- Never `pkill -f` or `pgrep -f` with a pattern that appears in your own command line. Kill by PID only.
- Treat the owner's email and personal details as private.

## Every hour
1. **Setup.** `cd /home/user/instagram_claude_code && git pull -q origin claude/compassionate-noether-2ck4tj`.
   Then `export IG_USER_ID=${IG_USER_ID:-17841460503914473}`. If `IG_ACCESS_TOKEN` is empty and
   content/auth_mode.json doesn't exist, skip steps 4-6, say so in one line, and go on to step 7. While the token
   is missing, check for it with get_environment (claude-code-remote; free, no approval): its `network_secrets`
   list hosts and its `environment_variable_names` list names, never values. That replaces the fresh-session
   probes, which cost about 0.17 USD each (DIAGNOSIS 2 Dec 23:15). The daily ask for the token is a call to
   request_credential (host `graph.instagram.com`, bearer), made once a day as the **last** call of the **ask
   run**: the first hourly run after 17:00 UTC (17:07), not the 12:07 review. Every owner message on record came
   between 17:24 and about 23:15 UTC (18 Oct about 18:00, 19 Oct about 22:15-23:15, 4 Nov about 23:00, 27 Dec 17:24;
   commit times and the transcript), none in the 12:10-13:07 window where the pushes (all but one, 9 Dec 14:07)
   and, since 18 Dec, all but the two 27 Dec forms went; 17:10 UTC is waking hours from the Americas to Europe (2 Jan). The ask run does only the usual hourly
   check, the owner's line, the push, the DIAGNOSIS push line, commit and push, then the form. The form keeps the run open until the owner answers or the next hourly event closes it, so nothing
   may come after it. A form closed unanswered is not a refusal (3 Dec 01:08 was closed by a worker restart).
   While posting is blocked on the owner, the ask run also sends one PushNotification just before the form: one
   line under 200 characters, saying what's blocked and naming the route that works at any hour: the environment
   menu in the session title bar, Edit, Network secrets, host graph.instagram.com (6 Dec: the owner hadn't opened
   the session in three weeks, so a form alone never reached them; 7 Dec: the form closes within the hour, and a
   phone push can be read hours later, so the push never points at the form alone). It also says where to make
   the token: developers.facebook.com/apps > Atlas > API setup with Instagram business login (not Unified) >
   Generate token (28 Dec: the one owner reply in 41 asks was "how do i get the token"; 29 Dec: Meta's exact tab
   name, and the Unified login tab beside it makes a graph.facebook.com token that can't work here). Once a day
   only, never hourly.
   Log its result in that day's review entry in DIAGNOSIS, and record the form in the next run (18:07). While a seasonal Reel is queued, the review also projects the
   outage forward with `python3 tools/outage_sweep.py` (17 Dec). It runs the `shift_queue.py --auto --as-of` dry
   run at every hourly check until the last season ends, takes about 30 s and never writes. It prints who holds the
   first slot and what needs re-rendering, flags a re-render due less than 6 h after a return, and states two days:
   the last the token can come back with every seasonal Reel posting by its `post_by`, and the last with every one
   still posting in its season (`expires`). Fix any "under 6 h" flag that day. The push and the owner's line name
   both days, by the hourly check before each cutoff (10 Dec: 20 Dec for the five Christmas Reels; 14 Dec: by
   20 Dec 19:00 UTC all five post by 23 Dec, by 24 Dec 13:00 UTC all five still post, the last on 30 Dec). The
   second is the sweep's 24 Dec 19:07 minus a 6 h margin: a secret that reaches the session late can take three
   hourly runs, and missing this cutoff retires Eve, while missing 20 Dec by hours only sends Noel and June late,
   still in season (17 Dec). Once both days read "none" (from 24 Dec 20:07), the sweep lists each seasonal Reel's
   own last check before it retires and the owner's deadline for it (6 h earlier, on the hour); the push and the
   line name the earliest still ahead (24 Dec). If that one is under an hour away when the push goes out, they name
   that Reel's last check, as the hour before it, "at the latest", and the next Reel's deadline with it: a push is
   read hours later (7 Dec), and a deadline already past when it's read says "too late" while the Reel can still
   be saved. On every seasonal Reel's last day its deadline (13:00) has passed by the 17:07 ask run, so that day's
   push names "19:00 UTC at the latest" (31 Dec; 2 Jan). A Christmas Reel posted after
   23 Dec reads against holiday traffic, so its 48 h read is flagged as confounded, not scored against the format
   (`python -m atlas score` lists any seasonal Reel posted after its `post_by` as format `late-seas`, outside the
   format medians and the slot and shape tables; 27 Dec).
   The first 7 days of posts after a gap of 30+ days read low while the system relearns who the account is for
   (Mosseri, Mar 2026; RESEARCH "Returning after a break"), so `python -m atlas score` lists them as format `return`,
   outside the same tables (1 Jan). Make no format, shape or slot decision on them. At the first daily review after the
   window, compare the `return` median with the pre-outage medians of its formats and log how deep the dip was; if the
   Reels just after the window still read as low, say so and lengthen RETURN_DAYS in `cmd_score`.
   A Reel listed for re-render on every return day on which it still posts, for a reason the day can't change, is
   fixed and re-rendered then, not at the handover. Name the reason (a next stop that always lands before it or
   retires: swaps and requests only move ordinary rows later, and a seasonal row lands by its `expires`), drop the
   stop as the shift would, and show over a sweep of `--as-of` runs that nothing else in the output moves (15 Dec:
   Eve, Elsewhere and Kess; 7,587 projections to 15 Jan, and the reviewer's 39,615 to 31 Mar). A teaser's weekday,
   or a stop lost only on some days (048, 043), depends on the day, so those still wait.
   **Owner messages:** the review starts with `python3 tools/owner_scan.py <the last form's time>`. It reads this
   session's transcript and prints as a CANDIDATE every piece of a user line that isn't known harness text: read
   each one. It cuts system reminders, task notifications and the GitHub notice out of a block rather than
   skipping the block, because an owner's words could share one with them (23 Dec: the scratchpad scan used until
   then would have hidden them). Each "[Request interrupted by user for tool use]" prints as a MARKER: under a
   second before a task notification means a trigger closed the form; anything else may be the owner.
   Order while blocked: write the entry; then, in one message, the owner's one-line result as text followed by the
   push; then commit and push; then the form, alone, as the last call. The line goes out before the commit, never
   between the commit and the form: on 9 and 10 Dec the form went straight out after the commit and the line was
   skipped both times (`tools/token_asks.py` and the transcript show it).
   **Whether the ask happened:** run `python3 tools/token_asks.py --since <today>` (it reads this session's
   transcript on disk). Don't judge from memory: the next hourly event closes an unanswered form, and the context
   the next run resumes with leaves that request out, so a real ask looks like no ask (4-5 Dec: 13 real asks,
   one an hour, each run sure the last had never happened). If the tool lists an ask since today's review, don't
   ask again. If it lists none after the review has pushed, make the ask as that run's last call. Report an ask
   only from the tool's output or the call's own result. A container replacement (not a restart) drops the
   transcript's earlier history from disk (17 Dec 17:07: it then started at 16:07, and the replacement also took
   the voice packages and ~/.cache/atlas-tts). So the asks are also kept in content/token_asks.json, committed:
   a baseline of 29 forms by 17 Dec 12:16 plus each ask recorded since. In the run after the review, verify with
   `python3 tools/token_asks.py --since <today> --record` and commit the ledger with the entry's form outcome.
   The tool merges the ledger with the transcript and prints the total; quote that total (18 Dec).
   **Token life:** long-lived tokens last about 60 days. At the handover run `python -m atlas token`: it checks
   the token (/me) and records the day it first worked, with an expiry estimated 60 days on, in
   content/token_status.json (dates only, never the token). On Mondays run `python -m atlas token --refresh`,
   which extends it about 60 days and records the real expiry. Meta refreshes only tokens at least 24 h old, so
   `--refresh` skips the call ("refresh skipped") until the token has worked for 24 h (DIAGNOSIS 22 Dec). A
   "refresh FAILED" line under "token OK" is not a dead token: retry at the next run and never ask for a new
   token on it alone. Ask the owner for a fresh token in the daily review only if /me fails (no "token OK"), or
   the refresh says it returned a new token, or fewer than 10 days are left. With a network secret the code
   can't see whether a refresh changed the token. If calls start failing with code 190, ask for a fresh one by
   calling request_credential for `graph.instagram.com` (a secure form; the value never reaches the chat).
   Whenever a new token is saved, for any reason, delete content/token_status.json before the first
   `python -m atlas token` with it: the file can't tell tokens apart, and the old dates would skip the new
   token's 24 h wait and carry the old expiry.
2. **API hold.** If `content/API_HOLD` exists and its `until` is in the future, make no API calls this run (skip
   steps 4-6). Once it has expired, delete it and try once.
3. **Render and check.** `python3 tools/render_ids.py --list` lists every unposted Reel, held ones included (out-of-season
   ones aside), whose output is stale or missing. Render chosen ids with `python3 tools/render_ids.py ID...`; it skips fresh ones.
   That takes about 9 minutes a Reel, or about 10 each with two running in parallel on 4 CPUs.
   Don't use `python -m atlas prepare`: it picks rows by their old `day` numbers, so it would render the whole
   queue, and it skips held rows.
   A container left idle is reclaimed, and that kills background renders. So run renders in the foreground in
   calls of under 10 minutes, or in the background with a harness-tracked wait (Bash `run_in_background` with an
   until-loop on the log's `done:`/`failed:` lines). Never end a run with a render still going.
   Before releasing a Reel, run `python3 tools/qa_reel.py ID...`. It must report FRESH, under 19.5 MB and a word
   error rate of 15% or less. Then look at its frame sheet (`output/_preview/<folder>_qa.jpg`): the text must be
   readable and nothing that matters may sit below the red 75% line.
   Then release the Reel (`python3 tools/add_batch.py --release ID...`), commit and push. The narrator and the
   transcriber need `kokoro-onnx`, `faster-whisper` and `soundfile`; `pip install` them if the import fails. The
   voice model downloads itself into ~/.cache/atlas-tts. Without kokoro-onnx a narrated Reel (B, C, E) now
   stops with the pip command (render_ids prints `failed: <id>`); it used to render with the ambient bed only and
   pass preflight and QA, which skipped the transcript (DIAGNOSIS 19 Dec).
   When atlas/captions.py or an entry's caption changes, run `python3 tools/recaption.py --write`.
4. **Post.** The rate is two a day, at 14:00 and 20:00 UTC; each row's slot is its `not_before` in
   content/schedule.json. Commit and push first, because the video is served from the pushed commit. Then run:
   `python -m atlas next --asap --gap-hours 5 --max 1 --base-url https://raw.githubusercontent.com/bestbryant/instagram_claude_code/$(git rev-parse HEAD)/output`
   - Only checked, released Reels post. Never post in bursts. `next` prints nothing at all when no row is due yet.
   - **Outage (the queue is behind by more than a slot): never catch up.** `next` enforces this. A slot is missed
     once a later slot has begun; when ready Reels from two or more missed slots are waiting, it prints "CATCH-UP
     REFUSED", names them and posts nothing (16 Dec). One missed slot (a missed hourly check, API holds) still
     posts, late. Stale, held and out-of-season rows don't count, since they wouldn't post. First run
     `python3 tools/shift_queue.py --auto`; it moves every unposted row later by the fewest whole days. Read the
     dry run: it re-dates "Part two, <day>" teasers, moves their pointer comments' post times, and swaps a seasonal Reel back
     before its `post_by` date, one seasonal Reel a day where the days allow. A late seasonal Reel that would
     otherwise retire takes the handover day's open slot (the 14:00 before the shifted queue's first 20:00 row) if
     that is still in its season (25 Dec): one of the two regular slots, not a catch-up. Then run it with `--apply`, and commit and push before posting. Re-render and check
     the teasers it lists ("Would need re-renders") at least 6 h before each one's own slot; until then `next`
     skips them as stale. A seasonal Reel may post until its row's `expires` date, or a day after its `post_by` when
     it has none (atlas/season.py); after that it never posts. When there are too few slots by `post_by`, the ones
     whose season runs longest go late, each into the earliest slot still in its season, and the time-bound ones keep
     the slots by `post_by` (14 Dec: Eve 24 Dec, Lode 26, Crumb 26, Noel 31, June 6 Jan, each set by its joke). The shift retires one it can't land in time and names any already past (held, `retired`, with an
     "out of season" note), `next` retires any that slips past (one SKIP line), and nothing moves a retired row (8 Dec).
     Its slot stays empty; commit the retired row like any change. A seasonal swap takes a partner outside every
     "Next stop" chain where it can, and any end card whose next stop no longer posts after it within a day loses it
     (its dedication closes the card) and is listed for re-render the same way (9 Dec).
   - On any block error (code 368, or 200 with subcode 2207051), stop posting, go back to one a day and log it in
     DIAGNOSIS. A one-off container ERROR, while the file is serving correctly, may be retried once.
   - A "PUBLISH WARNING" means Meta published the post but dropped part of it (media_publish's `config_issue`; it
     lands in published.json as `publish_issue`). On "CAPTION NOT ATTACHED" the caption is already a comment on the
     post: tell the owner to paste it into the post's caption from the app, and read that Reel's requests with it in
     mind, since its name offer wasn't in the caption (DIAGNOSIS 30 Dec).
   - A dated promise ("Part two, <day>") must be kept. If part two isn't rendered and checked 6 h before its
     slot, post a dated correction comment on part one.
   - Scheduled comments in content/comments.json post when due. When the output says "PIN THIS", tell the
     owner, because the API can't pin. A "Part two is up" comment must carry `"after": "<part two id>"`, so it
     waits until its part two is live (tests/test_smoke.py checks this; DIAGNOSIS 1 Dec).
5. **Comments and requests.** `python -m atlas inbox` collects name requests from comments into
   content/requests.json and lists them.
   - To reply on our own post, use
     `python3 -c "from atlas.publish import Publisher; print(Publisher().comment('MEDIA_ID', 'TEXT'))"`.
     The `media_id` is in content/requests.json (or content/published.json). Never comment anywhere else.
   - A new name request: first reply at once, in voice and undated ("It's on the list. Its planet's coming.").
   - Then run `python -m atlas inbox --chart --no-reel`. For each `new` request, it writes a template entry to
     content/charted.json, with `discovered_by` set so the Reel scores as its own format, "request", outside the
     tests. It also makes `output/requests/<id>-<name>` without a Reel and queues the row HELD at the first slot
     at least 24 h away. The queue behind moves one slot later, while fixed nights, seasonal Reels and teased pairs
     keep their dates. Don't queue it again. Then run `python3 tools/shift_queue.py --days 0` (it moves nothing):
     if it names a "next stop" the move broke, run it again with `--apply` and re-render and check what it lists,
     like the request itself (9 Dec: a request after the outage shift would have left Eve naming Joy 42 h early).
   - Then replace that template entry, keeping its `id`, `name` and `discovered_by`, with a hand-written voiced E
     name planet written as for a batch: a writer and a stranger judge, previewed with `tools/short_preview.py`.
     Ear-check that the narrator says the name right; if it doesn't, keep the template.
   - Render it with `python3 tools/render_ids.py ID`, which writes to output/requests. Check it with
     `tools/qa_reel.py`, release it, commit and push, tell the owner, and reply once more with the day.
   - After it posts, reply once to the requester: brief and specific, no asks.
   - Mark each `check` item "new" or "answer" by reading it. Skip offensive names, celebrities and private full
     names. Never auto-reply to offensive, public-figure, brand or grief names. List `needs_owner` items for the
     owner. Reply by hand to genuine comments on our own posts: brief and specific, no asks.
6. **Stats.**
   - Every run: `python -m atlas stats --recent 50`, then `python -m atlas score`.
   - Every 6 hours: the full `python -m atlas stats`.
   - Judge each Reel at 48 h on stranger numbers only, by format. The pass lines are: skip 60% or less; at least
     40% watched; at least 1 share or save per 100 reached. Also compare likes per 100, breakouts (past 300
     strangers) and slot.
   - Compare a group of Reels (a topic, a slot, a format) with the whole set in `python -m atlas score`: the
     format's median and the breakout rate (23% since 23 Oct: 9 of 39 shorts read at 40 h or more with reach 20+),
     with the chance of the result if the group were ordinary. Never compare with hand-picked Reels from the same days (10 Dec: the Halloween Reels were set against
     two of our five biggest breakouts and called weak; against the median they were typical, DIAGNOSIS 11 Dec).
   - Slot and shape (13 Dec): for about 24 days after a return, 14:00 carries only three-beat Reels (couples, batch 8)
     and 20:00 only two-beat ones, so a 14:00-against-20:00 difference there is slot, shape and batch at once and decides
     nothing. Read batch 8 against the couples batch within 14:00, and slot and shape only from the off-diagonal cells of
     the score's shape-by-slot table (three beats at 20:00, two beats at 14:00). Since 1 Nov, shape is the signal (three
     beats 4 breakouts in 7, two beats 1 in 13; one-sided Fisher p=0.03). Slot within a shape is not yet: three beats
     broke out 3 of 3 at 20:00 against 1 of 4 at 14:00 (p=0.11), with slots level overall.
   - Follow conversion: stranger comments and name requests per 1,000 reached, per Reel. Credit follows with
     `python -m atlas follows --since <the day of the last daily review>` (it credits follows in proportion to
     each Reel's reach gain and counts a two-parter as one unit).
   - Go back to one a day on a block error, or if the median 48 h stranger reach of the Reels posted in the last
     7 days falls under 90. That is a third below a fixed baseline of 135: every short posted 23 Oct-17 Nov with a
     read at 40 h or more (n=40, median 134.5). Count every Reel with a 48 h read, low ones included, so a
     suppressed Reel pulls the median down rather than dropping out. Because of the read lag, the window really
     covers days -7 to -2.
     - Until 8 Reels have a 48 h read there is no verdict, and no verdict is not a pass. That is about 5 days
       after a return at two a day; at one a day the rule can't be read.
     - Never compare with the week before. That rule would have fired on 10-13 Nov, when reach was ordinary: the
       week before held a breakout cluster, and the 90 h outage had thinned it.
     - Never compare with a median that includes recent weeks either: a slow fall drags that baseline down with
       it (DIAGNOSIS 12 Dec).
     - After an outage, read the first week back against the same fixed baseline.
   - Red flag: 0 breakouts (past 300 strangers) in 14 Reels in a row with a 48 h read. At the 23% base rate that
     happens 2.5% of the time by chance. The median can't see it, yet breakouts carry 62% of stranger reach.
     Investigate it the same day (slot, format, account status) before changing the rate.
   - Check the red flags in BACKLOG "Operating principles" every run. If one fires, investigate it in the same
     run, log it in docs/DIAGNOSIS.md (newest first) and act.
   - **Daily review**, in the first run after 12:00 UTC:
     - compare the numbers with the targets;
     - write a dated DIAGNOSIS entry;
     - make at least one evidence-backed change (docs/RESEARCH.md, docs/PLAN.md);
     - tell the owner the one-line result (while blocked on the owner, in the 17:07 ask run with the push and
       the form, step 1; 2 Jan).
7. **Never idle.** Move the top unfinished item in "Now" in docs/BACKLOG.md forward. Keep a week of rendered,
   checked Reels queued at the current rate, so an outage never empties the feed. Below 3 days, writing the next
   batch comes before anything else. New batches follow room/batch8/BRIEF.md and the tools named there.
8. **Commit and push** every changed content, output and docs file. Give a short status only when something
   posted, a request came in, a diagnosis or experiment changed something, a backlog item finished, or something
   needs the owner. Otherwise stay quiet. While something is blocked on the owner and nothing has changed, ask once
   a day, in the 17:07 ask run, not every hour (DIAGNOSIS 27 Nov, 2 Jan).

## Keep it lean
The weekly usage limit once took the account dark for 58 hours. Hourly runs should cost little. Run a
multi-agent workflow only for work that changes what posts (a new batch, a decisive diagnosis), and size it to
the task.

## Handover: when the token comes back
**As a network secret (the expected way, since 2 Dec).** The proxy adds a secret to this session's requests
within seconds, so no new session is needed: the session already running the routine keeps it.
1. Confirm get_environment lists a network secret for `graph.instagram.com`. Write content/auth_mode.json
   (`{"mode": "proxy", "host": "graph.instagram.com"}`), then run `python -m atlas token` (no `--refresh`: the
   owner's token is new, and Meta refreshes only tokens at least 24 h old; the Monday runs refresh it). If it
   fails with code 190 straight away, the proxy may not have picked the secret up yet: wait a minute, delete
   content/API_HOLD, and retry once. If it still fails, read the error before giving up (DIAGNOSIS 5 Dec):
   - "Cannot parse access token" means the placeholder reached Instagram, so the proxy hasn't added the secret
     yet (the 2 Dec test with a dummy header gave this exact message). A secret saved through the form reaches
     this session within seconds, but the docs only promise that a *new* session picks up one saved in the
     environment's settings. Delete auth_mode.json and API_HOLD, and at each of the next three hourly runs, while
     get_environment still lists the secret, write auth_mode.json and try `python -m atlas token` once (delete the 3 h
     API_HOLD a 190 sets first: a secret that hasn't arrived is not a rate limit). If all three fail, delete
     auth_mode.json, tell the owner, and use the new-session steps under "As an environment variable", with the
     secret variant of the step 3 message (the new session writes auth_mode.json before its first token check).
   - Any other 190 from the check itself (no "token OK": expired, invalidated, wrong app) means the secret
     arrived but the token is bad: delete auth_mode.json and ask the owner for a fresh token at once with
     request_credential. Never quote the token. A "refresh FAILED" line printed under "token OK" is not this
     case: the token works (DIAGNOSIS 22 Dec). The ask names the tab: API setup with Instagram business login,
     not API setup with Unified login, whose token is for graph.facebook.com (DIAGNOSIS 29 Dec).
2. Run the full `python -m atlas stats` once (not `--recent 50`) before anything posts. It re-measures every Reel,
   so the follower change since 17 Nov is shared by each Reel's reach gain across the outage, as on 4 Nov, and the
   first Reel back starts with a clean follow credit. If the first pull after the gap is an hourly `--recent 50`
   one, it measures only the newest Reel, and `atlas follows` reports that gap's rise as uncredited rather than
   hand it all to that Reel (DIAGNOSIS 21 Dec). Commit content/stats.json and content/stats_history.jsonl with the shift.
   Then run `python3 tools/shift_queue.py --auto`, read the dry run, then run it again with `--apply`. Commit and
   push before the next slot, or the shift has to move one more day. Apply with `--days N`, the N the dry run
   printed; if the first slot (the open slot, when the dry run fills one: 25 Dec) minus 30 minutes passes before
   the apply, read a fresh dry run instead (`--auto`
   then shifts one day more, with another re-render list). Until the shift is applied, `next` answers
   "CATCH-UP REFUSED": that is the cue to shift, not a fault to work around. The Reels it names ("Would need
   re-renders": re-dated teasers, and end cards that lost a broken next stop) don't hold up the first post:
   `next` skips each one (a "SKIP ... stale" line) until it is re-rendered. Re-render
   and check each one (`tools/render_ids.py`, then `tools/qa_reel.py`) at least 6 h before its own slot
   (DIAGNOSIS 3 Dec, 9 Dec). One that holds the first slot after the shift is re-rendered first, straight after the
   push, ahead of everything else. On returns from 21 Dec on, the first slot is held by Eve until 24 Dec 19:07 (its end card
   pre-rendered on 15 Dec), Lode until 25 Dec 19:07, Crumb (102, in the open 26 Dec 14:00 slot, Lode at 20:00 after
   it) from 25 Dec 20:07 to 26 Dec 13:07, Lode again until 26 Dec 19:07, Noel until 31 Dec 19:07, June until
   6 Jan 19:07, then Thaw (076); none of them needs a re-render (sweeps of 21 and 25 Dec). The list is then only the re-dated teasers, 018 and 046,
   and not even those on 35-, 42- and 49-day shifts (returns from 22 Dec 20:07 to 23 Dec 19:07, 29 Dec 20:07 to
   30 Dec 19:07 and 5 Jan 20:07 to 6 Jan 19:07), where the weekdays already match (DIAGNOSIS 14, 15 and 21 Dec).
3. Change the hourly task's stored prompt (update_trigger on trig_01EWxa1i8G49fZoBaeGVPSiz) to "Hourly run:
   pull, then follow docs/ROUTINE.md." Its old wording names a scratch folder that no longer exists.
4. Remove the Urgent item from docs/OWNER_TODO.md, log the handover in DIAGNOSIS, and tell the owner in one line.

**As an environment variable.** First look in this session: the hourly check prints "token: set in env" when
`$IG_ACCESS_TOKEN` is here. Variables apply when a session starts or resumes (update_environment's
description), and worker restarts resume this one several times a day (1, 3, 4 and 5 Dec). If it is here, do
the handover in this session as for a network secret, minus auth_mode.json (an environment token wins), and skip
the steps below. Only if get_environment lists `IG_ACCESS_TOKEN` and this session still lacks it three hourly
runs later, do these steps in order, so that only one session ever runs the routine:
1. Disable the old hourly task (trig_01EWxa1i8G49fZoBaeGVPSiz) with update_trigger enabled=false.
2. Shift and re-render as in step 2 above, then commit and push. Leave the full stats pull to the new session,
   which has the token.
3. Create one new operator session in the same environment (create_session). That session can see
   `IG_ACCESS_TOKEN`. Its first message: "You run the hourly routine for @atlas.in.elsewhere. Read
   docs/ROUTINE.md and the files it names. First run `pip install -q kokoro-onnx faster-whisper soundfile`
   (a new container lacks them), then `python -m atlas token`, which proves the token works and records
   the day it first worked (no refresh yet: Meta refreshes only tokens at least 24 h old), then the full `python -m atlas stats` once before anything posts (Handover
   step 2), then do this hour's run. The queue was already shifted for the outage at
   <time> (commit <sha>), and <ids> were re-rendered and checked, so don't shift it again unless `next` prints CATCH-UP REFUSED."
   Secret variant (the fallback from step 1 of the network-secret handover, when this session never received the
   secret): that session has no `IG_ACCESS_TOKEN`, so the message adds, before the token check: "The token is a
   network secret for graph.instagram.com: first confirm get_environment lists it, then write content/auth_mode.json
   as {"mode": "proxy", "host": "graph.instagram.com"}." Use it only while get_environment still lists the secret.
4. Create a scheduled task that fires into that session (create_trigger with `persistent_session_id` set to it,
   cron `8 * * * *`). Its prompt: "Hourly run: pull, then follow docs/ROUTINE.md." One session, woken hourly,
   keeps its context between runs and costs far less than a new session every hour.
5. Remove the Urgent item from docs/OWNER_TODO.md, log the handover in DIAGNOSIS, and tell the owner in one line.
