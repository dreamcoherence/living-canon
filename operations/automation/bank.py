#!/usr/bin/env python3
"""
Content bank tool for Dream Coherence. Stdlib only.

The bank is content/bank/bank.jsonl, one JSON object per line. Schema and rules:
content/bank/README.md. Design: operations/CONTENT_AUTOMATION.md.

Usage (run from repo root):
  python3 operations/automation/bank.py validate
  python3 operations/automation/bank.py pick --channel x --n 21 [--days 60]
  python3 operations/automation/bank.py mark-posted --channel x --date 2026-12-22 ID [ID ...]
  python3 operations/automation/bank.py stats

Exit codes: 0 ok, 2 validation errors.
"""
import argparse
import datetime as dt
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BANK = os.path.join(ROOT, "content", "bank", "bank.jsonl")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from dc_lint import lint_text  # noqa: E402

STATUSES = {"candidate", "approved", "retired"}
SPEAKERS = {"founder", "guest", "canon"}
CHANNELS = {"x", "threads", "instagram", "tiktok", "youtube"}
LIMITS = {"x": 280, "threads": 500}
REQUIRED = ["id", "text", "source", "speaker", "status", "auto_ok", "channels", "posted"]


def load():
    items = []
    with open(BANK, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if line:
                items.append((n, json.loads(line)))
    return items


def save(items):
    with open(BANK, "w", encoding="utf-8") as f:
        for _, it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")


def validate(items):
    errors, seen = [], set()
    for n, it in items:
        where = f"line {n} ({it.get('id', '?')})"
        for k in REQUIRED:
            if k not in it:
                errors.append(f"{where}: missing '{k}'")
        if it.get("id") in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(it.get("id"))
        if it.get("status") not in STATUSES:
            errors.append(f"{where}: bad status {it.get('status')!r}")
        if it.get("speaker") not in SPEAKERS:
            errors.append(f"{where}: bad speaker {it.get('speaker')!r}")
        bad = set(it.get("channels", [])) - CHANNELS
        if bad:
            errors.append(f"{where}: unknown channels {sorted(bad)}")
        # Recognition Seed Law: only the founder's verbatim words or Locked canon lines may auto-post.
        if it.get("auto_ok") and it.get("speaker") not in {"founder", "canon"}:
            errors.append(f"{where}: auto_ok is only allowed for speaker founder or canon")
        if it.get("auto_ok") and it.get("speaker") == "founder" and not it.get("timestamp"):
            errors.append(f"{where}: founder auto_ok lines need a source timestamp (verbatim proof)")
        v, _ = lint_text(it.get("text", ""), mode="social")
        for _, note in v:
            errors.append(f"{where}: lint: {note}")
    return errors


def last_posted(it, channel):
    dates = [p["date"] for p in it.get("posted", []) if p.get("channel") == channel]
    return max(dates) if dates else None


def pick(items, channel, n, days):
    cutoff = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    limit = LIMITS.get(channel)
    pool = []
    for _, it in items:
        if it["status"] != "approved" or not it["auto_ok"] or channel not in it["channels"]:
            continue
        if limit and len(it["text"]) > limit:
            continue
        lp = last_posted(it, channel)
        if lp and lp > cutoff:
            continue
        pool.append((lp or "", it))
    # Never-posted first, then oldest-posted; founder lines before canon reserve.
    pool.sort(key=lambda p: (p[0] != "", p[1]["speaker"] == "canon", p[0]))
    return [it for _, it in pool[:n]]


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    sub.add_parser("stats")
    p = sub.add_parser("pick")
    p.add_argument("--channel", required=True, choices=sorted(CHANNELS))
    p.add_argument("--n", type=int, default=21)
    p.add_argument("--days", type=int, default=60)
    m = sub.add_parser("mark-posted")
    m.add_argument("--channel", required=True, choices=sorted(CHANNELS))
    m.add_argument("--date", default=dt.date.today().isoformat())
    m.add_argument("ids", nargs="+")
    a = ap.parse_args()

    items = load()
    if a.cmd == "validate":
        errs = validate(items)
        for e in errs:
            print("ERROR", e)
        print(f"{len(items)} items, {len(errs)} errors")
        sys.exit(2 if errs else 0)
    if a.cmd == "stats":
        from collections import Counter
        c = Counter((it["speaker"], it["status"], it["auto_ok"]) for _, it in items)
        for k, v in sorted(c.items()):
            print(k, v)
        return
    if a.cmd == "pick":
        for it in pick(items, a.channel, a.n, a.days):
            print(json.dumps({"id": it["id"], "text": it["text"]}, ensure_ascii=False))
        return
    if a.cmd == "mark-posted":
        ids = set(a.ids)
        for _, it in items:
            if it["id"] in ids:
                it["posted"].append({"channel": a.channel, "date": a.date})
        save(items)


if __name__ == "__main__":
    main()
