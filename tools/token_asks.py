#!/usr/bin/env python3
"""List the token requests (request_credential calls) this session has made, with their results.

Why: a request left open at the end of a run is closed by the next hourly event, and the context the
next run resumes with leaves that branch out. So a run can't tell from memory whether the last ask
happened (5 Dec: three "corrections" wrongly said five real requests never happened). The session
transcript on disk keeps every call, so this reads it.

Prints time, host and how each request ended. It never prints secret values: the secure form never
returns one.

    python3 tools/token_asks.py                 # every request
    python3 tools/token_asks.py --since 2026-12-06
"""
import argparse
import glob
import json
import os

DEFAULT_GLOB = os.path.expanduser("~/.claude/projects/-home-user-instagram-claude-code/*.jsonl")


def outcome(text):
    if "Tool call not completed" in text and "unanswered" in text:
        return "closed unanswered (not a refusal)"
    if "denied" in text.lower() or "declined" in text.lower() or "rejected" in text.lower():
        return "declined"
    if "saved" in text.lower():
        return "saved"
    return text[:120].replace("\n", " ")


def asks(paths):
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
    rows = []
    for use_id, (stamp, host) in calls.items():
        res = results.get(use_id)
        rows.append((stamp, host, outcome(res) if res is not None else "no result yet (still open, or the run ended)"))
    return sorted(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--since", default="", help="only requests on or after this ISO date/time (UTC)")
    ap.add_argument("--glob", default=DEFAULT_GLOB, help="transcript files to read")
    args = ap.parse_args()
    rows = [r for r in asks(sorted(glob.glob(args.glob))) if r[0] >= args.since]
    if not rows:
        print("no token requests" + (f" since {args.since}" if args.since else ""))
    for stamp, host, how in rows:
        print(f"{stamp[:16].replace('T', ' ')} UTC  {host}  {how}")


if __name__ == "__main__":
    main()
