#!/usr/bin/env python3
"""List the token requests (request_credential calls) this session has made, with their results.

Why: a request left open at the end of a run is closed by the next hourly event, and the context the
next run resumes with leaves that branch out. So a run can't tell from memory whether the last ask
happened (5 Dec: three "corrections" wrongly said five real requests never happened). The session
transcript on disk keeps every call, so this reads it.

The transcript only lives as long as the container: the 17 Dec 17:07 replacement left one that starts
at 16:07, and this tool then said "no token requests" after 29 real ones. So the asks are also kept in
content/token_asks.json, which is committed. It holds a baseline (the count DIAGNOSIS recorded before
the ledger existed) and every ask recorded since. Rows from the ledger and the transcript are merged by
call id, and the total is the baseline plus the asks after it.

Prints time, host and how each request ended. It never prints secret values: the secure form never
returns one, and the ledger holds only time, host and outcome.

    python3 tools/token_asks.py                          # every request, and the total
    python3 tools/token_asks.py --since 2026-12-18       # since a day
    python3 tools/token_asks.py --since 2026-12-18 --record   # also save new asks to the ledger
"""
import argparse
import glob
import json
import os

DEFAULT_GLOB = os.path.expanduser("~/.claude/projects/-home-user-instagram-claude-code/*.jsonl")
DEFAULT_LEDGER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                              "content", "token_asks.json")
OPEN = "no result yet (still open, or the run ended)"


def outcome(text):
    if "Tool call not completed" in text and "unanswered" in text:
        return "closed unanswered (not a refusal)"
    if "denied" in text.lower() or "declined" in text.lower() or "rejected" in text.lower():
        return "declined"
    if "saved" in text.lower():
        return "saved"
    return text[:120].replace("\n", " ")


def transcript_asks(paths):
    """{call id: {time, host, outcome}} for every request_credential call in the transcripts."""
    calls, results = {}, {}
    for path in paths:
        with open(path) as fh:
            for line in fh:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                content = (entry.get("message") or {}).get("content")
                if not isinstance(content, list):
                    continue
                for block in content:
                    if not isinstance(block, dict):
                        continue
                    if block.get("type") == "tool_use" and block.get("name", "").endswith("request_credential"):
                        calls[block["id"]] = (entry.get("timestamp", "?"), (block.get("input") or {}).get("host", "?"))
                    elif block.get("type") == "tool_result" and block.get("tool_use_id"):
                        text = block.get("content")
                        if isinstance(text, list):
                            text = " ".join(x.get("text", "") for x in text if isinstance(x, dict))
                        results[block["tool_use_id"]] = str(text or "")
    out = {}
    for use_id, (stamp, host) in calls.items():
        res = results.get(use_id)
        out[use_id] = {"time": stamp, "host": host, "outcome": outcome(res) if res is not None else OPEN}
    return out


def asks(paths):
    """Transcript asks as sorted (time, host, outcome) rows (kept for callers of the old interface)."""
    return sorted((a["time"], a["host"], a["outcome"]) for a in transcript_asks(paths).values())


def load_ledger(path):
    if not os.path.exists(path):
        return {"baseline": {"count": 0, "through": ""}, "asks": []}
    with open(path) as fh:
        return json.load(fh)


def merge(ledger, found):
    """Ledger asks updated with what the transcript knows; the transcript wins unless it has no result."""
    merged = {a["id"]: {k: a[k] for k in ("time", "host", "outcome")} for a in ledger.get("asks", [])}
    for use_id, ask in found.items():
        old = merged.get(use_id)
        if old is None or ask["outcome"] != OPEN or old["outcome"] == OPEN:
            merged[use_id] = dict(ask)
    return merged


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--since", default="", help="only list requests on or after this ISO date/time (UTC)")
    ap.add_argument("--glob", default=DEFAULT_GLOB, help="transcript files to read")
    ap.add_argument("--ledger", default=DEFAULT_LEDGER, help="committed record of asks (content/token_asks.json)")
    ap.add_argument("--record", action="store_true", help="save asks after the baseline to the ledger")
    args = ap.parse_args()

    ledger = load_ledger(args.ledger)
    base = ledger.get("baseline", {})
    through = base.get("through", "")
    merged = merge(ledger, transcript_asks(sorted(glob.glob(args.glob))))
    after = {k: v for k, v in merged.items() if v["time"] > through}

    rows = sorted((v["time"], v["host"], v["outcome"]) for v in merged.values() if v["time"] >= args.since)
    if not rows:
        print("no token requests" + (f" since {args.since}" if args.since else "") + " in the transcript or the ledger")
    for stamp, host, how in rows:
        print(f"{stamp[:16].replace('T', ' ')} UTC  {host}  {how}")

    refused = sum(1 for v in after.values() if v["outcome"] == "declined")
    total = base.get("count", 0) + len(after)
    if through:
        print(f"total: {total} forms ({base.get('count', 0)} up to {through[:16].replace('T', ' ')} UTC per "
              f"{base.get('source', 'the baseline')}, {len(after)} since); declined since then: {refused}")
    else:
        print(f"total: {total} forms; declined: {refused}")

    if args.record:
        ledger["asks"] = [dict(id=k, **v) for k, v in sorted(after.items(), key=lambda kv: kv[1]["time"])]
        with open(args.ledger, "w") as fh:
            json.dump(ledger, fh, indent=1)
            fh.write("\n")
        print(f"recorded {len(after)} ask(s) in {os.path.relpath(args.ledger)}")


if __name__ == "__main__":
    main()
