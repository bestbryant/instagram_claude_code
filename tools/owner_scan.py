#!/usr/bin/env python3
"""Find the owner's messages in this session's transcript since a given time (the daily review's owner scan).

Why: while the token is missing the session runs on hourly triggers, and almost every "user" line in the transcript
is harness text: GitHub notices, task notifications, worker-restart notices, compaction summaries. An owner message
("I saved the token", "stop") is the one line that changes everything, so the scan must never hide one.

An owner's words can reach the transcript in the same text block as harness text: a system reminder appended to
the turn, or a notice put in front of it. The scratchpad scan used until 23 Dec skipped a whole block if the GitHub
notice or a task notification appeared anywhere in it, or if it began with a system reminder, so an owner message
in any of those shapes was counted as harness text (DIAGNOSIS 23 Dec). This scan cuts out the known harness parts
and reports whatever is left as a CANDIDATE. Only whole blocks the harness writes on its own (a meta entry, a
compaction summary) are classed by their opening.

"[Request interrupted by user for tool use]" is written both when the owner stops a turn and when the next trigger
closes an open form (22 Dec), so it is never hidden: it prints as a MARKER with the time to the next task
notification. A trigger closing a form writes the marker just before its own notification (18-22 Dec: 5 to 9 ms
each time), so a gap under a second means the trigger closed it; anything else may be the owner.

    python3 tools/owner_scan.py 2026-12-22T12:25                     # this session's transcript
    python3 tools/owner_scan.py 2026-12-22T12:25 --transcript t.jsonl

It prints counts and the first 300 characters of each candidate. It reads the transcript only, never writes.
"""
import argparse
import glob
import json
import os
import re
from datetime import datetime

DEFAULT_GLOB = os.path.expanduser("~/.claude/projects/-home-user-instagram-claude-code/*.jsonl")
NOTICE = re.compile(r"The built-in GitHub MCP server has been retired\..*?so write precise queries\.", re.S)
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
TASK_NOTE = re.compile(r"<task-notification>.*?</task-notification>", re.S)
MARKER = "[Request interrupted by user for tool use]"
WHOLE_BLOCK = [   # harness blocks that arrive on their own, recognised by how they open
    ("This session is being continued from a previous conversation that ran out of context.", "compaction summary"),
]
META = [
    ("This session's worker process was restarted.", "worker restart"),
    ("# Workflow authoring reference", "workflow reference"),
    ("<command-message>", "skill load"),
]


def blocks(entry):
    c = entry.get("message", {}).get("content")
    if isinstance(c, str):
        return [c]
    if isinstance(c, list):
        return [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
    return []


def classify(text, meta):
    """(kind, leftover, has_note): leftover is the text that isn't known harness text; has_note says whether the
    block carried a task notification (the hourly trigger arrives as one)."""
    has_note = "<task-notification>" in text
    if meta:                       # an entry the harness marked as its own (isMeta): never typed by the owner
        if NOTICE.search(text) or text.startswith("The built-in GitHub MCP server has been retired"):
            return "github notice", "", has_note
        return next((k for p, k in META if text.startswith(p)), "meta"), "", has_note
    notices = NOTICE.findall(text)
    rest = NOTICE.sub("", TASK_NOTE.sub("", REMINDER.sub("", text))).strip()
    if not rest:
        kind = "github notice" if notices else "task notification" if has_note else "reminder only"
        return kind, "", has_note
    for prefix, kind in WHOLE_BLOCK:
        if text.startswith(prefix):
            return kind, "", has_note
    if rest == MARKER:
        return "MARKER", "", has_note
    return "CANDIDATE", rest, has_note


def ts_of(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def scan(path, since):
    first, kinds, cands, marks, notes, triggers = None, {}, [], [], [], 0
    for line in open(path):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        ts = e.get("timestamp", "")
        if first is None and ts:
            first = ts
        if e.get("type") != "user":
            continue
        for b in e.get("message", {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                s = json.dumps(b.get("content", ""))
                if "Hourly Atlas of Elsewhere run" in s and ts >= since:
                    triggers += s.count("This task fired at")
        for text in blocks(e):
            kind, rest, has_note = classify(text, e.get("isMeta"))
            if has_note and ts:
                notes.append(ts)
            if ts < since:
                continue
            kinds[kind] = kinds.get(kind, 0) + 1
            if kind == "CANDIDATE":
                cands.append((ts, rest[:300]))
            elif kind == "MARKER":
                marks.append(ts)
    markers = []
    for ts in marks:               # the next task notification at or after the marker (the trigger that closed it)
        nxt = min((n for n in notes if n >= ts), default=None)
        markers.append((ts, (ts_of(nxt) - ts_of(ts)).total_seconds() if nxt and ts else None))
    return first, kinds, cands, markers, triggers


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("since", help="ISO time (UTC), e.g. 2026-12-22T12:25")
    ap.add_argument("--transcript", help="a transcript .jsonl (default: this session's newest)")
    a = ap.parse_args()
    path = a.transcript or max(glob.glob(DEFAULT_GLOB), key=os.path.getmtime)
    first, kinds, cands, markers, triggers = scan(path, a.since)
    print("transcript starts", first)
    print("since", a.since, "kinds", kinds)
    print("trigger bodies read via ReadNotifications:", triggers)
    for ts, gap in markers:
        if gap is not None and gap < 1:
            why = f"{gap * 1000:.0f} ms before a task notification: the trigger closed a form, not the owner"
        elif gap is not None:
            why = f"{gap:.0f} s before the next task notification: not a trigger closing a form; read it, may be the owner"
        else:
            why = "no task notification after it: read it, may be the owner"
        print("MARKER", ts, f"({why})")
    for ts, t in cands:
        print("CANDIDATE", ts, repr(t))
    print(f"owner candidates: {len(cands)}")


if __name__ == "__main__":
    main()
