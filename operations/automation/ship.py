#!/usr/bin/env python3
"""The check every piece passes before the founder sees it, and again before it is published.

  ship.py new KIND OUT.json FILE [FILE ...]   a record with one question for each ruling that applies
  ship.py check OUT.json                      before he sees it: every question answered, words linted
  ship.py check OUT.json --ship               before it is published: his go is in it, and the files are the ones he saw
  ship.py rules                               the rulings and the files they live in

KIND: film, episode, carousel, page, letter, document, talk or post (a day's text posts, one file). The rulings are in
rules.json. Adding a row there changes what the next piece is asked, whoever makes it.

A set cut from one recording can share one record: name every file, and give copy a
title and caption for each. plan.py refuses a post whose record does not pass.

This cannot see or hear. It makes sure that someone looked, and wrote down what was there.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from dc_lint import lint_text  # noqa: E402

KINDS = ["film", "episode", "carousel", "page", "letter", "document", "talk", "post"]
PUBLISHED_WITH_COPY = {"film", "episode", "carousel", "post"}
PROMO = re.compile(r"seven nights(?! (without|in the dark|alone))|link in bio|subscribe", re.I)


def rules(kind=None):
    rs = json.load(open(os.path.join(HERE, "rules.json")))["rules"]
    return [r for r in rs if not r.get("retired") and (kind is None or kind in r["applies"])]


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def thin(answer):
    """A tick is not an answer."""
    a = str(answer).strip()
    return len(a) < 20 or len(a.split()) < 4


def copy_key(rec):
    return hashlib.sha256(json.dumps(rec.get("copy", {}), sort_keys=True).encode()).hexdigest()


def problems(path, ship=False):
    rec, base, bad = json.load(open(path)), os.path.dirname(os.path.abspath(path)), []
    kind = rec.get("kind")
    if kind not in KINDS:
        return [f"kind is {kind!r}; use one of {', '.join(KINDS)}"]
    for r in rules(kind):
        a = rec.get("answers", {}).get(r["id"], {})
        if thin(a.get("answer", "")) or a.get("met") not in (True, False):
            bad.append(f"{r['id']}: not answered. {r['rule']} {r['ask']}")
        elif a["met"] is False and not r.get("may_skip") and not str(a.get("his_ok", "")).strip():
            bad.append(f"{r['id']}: not met. {r['rule']} Fix it, or put his own words allowing it in his_ok")
        elif r.get("not_met_if") and re.search(r["not_met_if"], a["answer"], re.I) and not str(a.get("his_ok", "")).strip():
            bad.append(f"{r['id']}: marked met, but the answer excuses it. Replace the weak part, or put his own words in his_ok")
    files = [os.path.join(base, f) for f in rec.get("files", [])]
    if not files:
        bad.append("no files named")
    bad += [f"missing file: {f}" for f in files if not os.path.exists(f)]
    words = rec.get("copy", {})
    if kind in PUBLISHED_WITH_COPY and not words:
        bad.append("copy is missing")
    bad += [f"copy.{k} is empty" for k, v in words.items() if not str(v).strip()]
    text = "\n".join(str(v) for v in words.values())
    if "\u2014" in text:
        bad.append("em dash in the copy")
    if kind in PUBLISHED_WITH_COPY and PROMO.search(text):    # S2 covers posts; pages and letters may offer Seven Nights
        bad.append("promotion in the copy (S2 and the ruling of 2026-12-17). A quiet invitation to follow is allowed")
    res = lint_text(text)
    bad += [f"lint: {x}" for x in (res[0] if isinstance(res, tuple) else res)]
    if rec.get("conversation") and not re.match(r"\d{4}-\d\d-\d\d$", str(rec.get("guest_yes", ""))):
        bad.append("guest_yes: the date the guest said yes is not logged")
    if ship and not bad:
        go = rec.get("go", {})
        if not (re.match(r"\d{4}-\d\d-\d\d$", str(go.get("date", ""))) and str(go.get("words", "")).strip()):
            bad.append("go: his words and their date are missing")
        if not rec.get("shown"):
            bad.append("this record never passed the first check, so nothing says which version he saw")
        else:
            bad += [f"changed since he saw it: {os.path.basename(f)}" for f in files
                    if rec["shown"]["files"].get(os.path.basename(f)) != digest(f)]
            if rec["shown"]["copy"] != copy_key(rec) and not go.get("new_copy"):
                bad.append("the copy changed since he saw it. If the change is his own, put his words in go.new_copy")
    return bad


def ends(files, out):
    """One sheet with the first and last seconds of each film, so the opening and the end get looked at."""
    ff, made = shutil.which("ffmpeg"), []
    if not ff:
        return ["no ffmpeg here: open the first and last three seconds of each film yourself"]
    for f in files:
        if not f.lower().endswith((".mp4", ".mov")):
            continue
        for name, seek in (("opening", ["-ss", "0"]), ("end", ["-sseof", "-3"])):
            p = f"{os.path.splitext(out)[0]}-{os.path.splitext(os.path.basename(f))[0]}-{name}.jpg"
            subprocess.run([ff, "-v", "error", "-y", *seek, "-t", "3", "-i", f, "-vf", "fps=1,scale=360:-2,tile=3x1",
                            "-frames:v", "1", p], check=False)
            if os.path.exists(p):
                made.append(p)
    return made


def main():
    a = sys.argv[1:]
    if a[:1] == ["rules"]:
        for r in rules():
            print(f"{r['since']}  {r['id']:<20} {r['rule']}\n{'':33}{r['home']} · {', '.join(r['applies'])}")
    elif a[:1] == ["new"] and len(a) >= 4 and a[1] in KINDS:
        kind, out, files = a[1], a[2], a[3:]
        if os.path.exists(out):
            sys.exit(f"{out} exists. Edit it, or name another file")
        base = os.path.dirname(os.path.abspath(out))
        rec = dict(kind=kind, files=[os.path.relpath(os.path.abspath(f), base) for f in files],
                   copy={"post 1": ""} if kind == "post" else dict(title="", caption=""), conversation=False, guest_yes="",
                   answers={r["id"]: dict(rule=r["rule"], ask=r["ask"], met=None, answer="") for r in rules(kind)},
                   go=dict(date="", words=""))
        json.dump(rec, open(out, "w"), indent=1, ensure_ascii=False)
        print(f"{out}: {len(rec['answers'])} questions. For each: met true or false, and a sentence that says what you saw.")
        print("\n".join(ends(files, out)))
    elif a[:1] == ["check"] and len(a) >= 2:
        ship, path = "--ship" in a, a[1]
        bad = problems(path, ship)
        if bad:
            print("\n".join(f"STOP  {b}" for b in bad))
            sys.exit(f"{len(bad)} to settle before this {'is published' if ship else 'goes to him'}")
        rec = json.load(open(path))
        if not ship:        # remember exactly what he is being shown
            base = os.path.dirname(os.path.abspath(path))
            rec["shown"] = dict(files={os.path.basename(f): digest(os.path.join(base, f)) for f in rec["files"]},
                                copy=copy_key(rec))
            json.dump(rec, open(path, "w"), indent=1, ensure_ascii=False)
        print("READY TO PUBLISH" if ship else "READY FOR HIS EYE")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
