#!/usr/bin/env python3
"""Turn a finished job into a posting sheet that already obeys the standing rules.

  plan.py JOB.json --start 2026-12-30 [--per-day 2] [--skip 2027-01-01 ...] [--queue QUEUE.json] [--release] [--daily]

Writes SCHEDULE.md (what the founder approves) and schedule.json (the exact
arguments for Riverside's social_upload_create) into the job's "out" folder.
--daily is the rhythm for conversation clips since 2026-12-31: two clips a day. The first
goes to X at 9 AM and to Shorts and Reels at noon, the second to X at 11 AM and to Shorts
and Reels at 6 PM. With --release the clips start the day after.
Nothing is posted from here. QUEUE.json is the saved output of Riverside's
social_list_uploads for the same weeks, so new posts never land on taken slots.

Rules and their sources: operations/PUBLICATION_QC.md (window, cadence, tags,
copy) and strategy/CHANNEL_PLAYBOOKS.md section 6.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from dc_lint import lint_text  # noqa: E402
import ship  # noqa: E402

ET = ZoneInfo("America/New_York")
SLOTS = [dt.time(11, 30), dt.time(13, 30), dt.time(15, 25)]     # founder window, 11:30 AM to 3:30 PM ET
DAILY = {dt.time(12, 0): dt.time(9, 0), dt.time(18, 0): dt.time(11, 0)}   # --daily: Shorts and Reels hour -> X hour (TM2, 2026-12-31)
FIXED_HOLIDAYS = {(12, 24), (12, 25), (1, 1), (7, 4)}
STUDIO = "6b21a20fb146ee2a5725ab77"
# Dream Coherence accounts only. The founder's personal Instagram is also connected in Riverside and is never a target.
ACCOUNTS = {"YouTube": "117353223592410300782", "X": "2063738418501165056", "Instagram": "29448269664840110",
            "TikTok": "-000LOJ_IfHDKJ0tIlhwQ5embKqL2a9HDewD"}
CHANNEL = "UCshj8aRQ6WJnYAHIK7QLEzw"
HANDLE = {"YouTube": "@dreamcoherence (Short)", "X": "@dreamcoherence", "Instagram": "@dreamcoherence (Reel)",
          "TikTok": "@dream.coherence"}


# One quiet line, strategy/BRAND_PRESENCE.md section 2. "follow": "" in a job or clip leaves it out; other words replace it.
FOLLOW = "Dream with us."

NO_YES = "no guest permission logged; set guest.approved to the date of their written yes"


def approved(g):
    return bool(re.match(r"\d{4}-\d\d-\d\d$", str(g.get("approved", ""))))


def holiday(d):
    first = dt.date(d.year, 11, 1)
    thanksgiving = first + dt.timedelta((3 - first.weekday()) % 7 + 21)
    return (d.month, d.day) in FIXED_HOLIDAYS or d == thanksgiving


def alternate(clips):
    """Host, guest, host, guest; order inside each voice is kept."""
    a = [c for c in clips if c.get("speaker", "host") == "host"]
    b = [c for c in clips if c.get("speaker", "host") != "host"]
    if len(b) > len(a) or (len(b) == len(a) and clips[0] in b):
        a, b = b, a
    out = []
    while a or b:
        out += a[:1] + b[:1]
        a, b = a[1:], b[1:]
    return out


def posts_for(job, c):
    guest = c.get("speaker", "host") != "host"
    g, cap = job.get("guest", {}), c["caption"].strip()
    title = c["title"] + (f" · {g['name']}" if guest else "")
    tags = ["#" + t.lstrip("#") for t in c.get("tags", [])]
    line = c.get("follow", job.get("follow", FOLLOW)).strip()
    tagged = [f"{line} @dreamcoherence"] if line and "@dreamcoherence" not in line else [line] if line else []
    out = []
    if "YouTube" in c["platforms"]:
        out.append(("YouTube", {"youtubeData": dict(channelId=CHANNEL, title=title, description="\n\n".join([cap] + tagged), privacyStatus="public",
                                                    youtubePlatform="YOUTUBE_SHORTS")}, "\n".join([title, cap] + tagged)))
    if "X" in c["platforms"]:
        tail = ([f"with {g['x']}"] if guest and g.get("x") else []) + ([job["episode_url"]] if job.get("episode_url") else [])
        t = "\n\n".join([cap] + ([line] if line else [])) + ("\n\n" + "\n".join(tail) if tail else "")
        out.append(("X", {"xData": {"text": t}}, t))
    if "Instagram" in c["platforms"]:
        t = "\n\n".join([cap] + ([f"with {g['instagram']}"] if guest and g.get("instagram") else [])
                        + tagged + [" ".join(tags[:1] + ["#dreamcoherence"])])
        out.append(("Instagram", {"instagramData": {"caption": t, "shareToFeed": True}}, t))
    if "TikTok" in c["platforms"]:
        who = f" with {g.get('tiktok') or g['name']}" if guest else ""
        t = f"{cap}{who} " + " ".join(dict.fromkeys(tags[:3] + ["#dreamcoherence"]))
        data = dict(title=t, privacyLevel="PUBLIC_TO_EVERYONE")
        if c.get("cover_ms") is not None:
            data["videoCoverTimestampMs"] = c["cover_ms"]
        out.append(("TikTok", {"tiktokData": data}, t))
    return out


def unchecked(job, item, words):
    """Every post needs a record that passes ship.py, holding the words that will be posted."""
    p = item.get("ship") or job.get("ship")
    if not p:
        return ["no ship record; run ship.py new, then ship.py check, and name the file in the job as \"ship\""]
    path = os.path.join(job["_dir"], p)
    if not os.path.exists(path):
        return [f"ship record not found: {p}"]
    bad = [f"ship: {b}" for b in ship.problems(path)]
    known = {str(v).strip() for v in json.load(open(path)).get("copy", {}).values()}
    return bad + [f"these words are not in the ship record: {w[:60]}" for w in words if w and w.strip() not in known]


def episode_problems(job):
    """The full episode and its announcement wait for the same yes as the clips (runbook 5a)."""
    e, g, bad = job.get("episode", {}), job.get("guest", {}), []
    if g and not approved(g):
        bad.append(NO_YES)
    for k in ("title", "description", "announce"):
        if not str(e.get(k, "")).strip():
            bad.append(f"episode.{k} is empty")
    bad += unchecked(job, e, [e.get("title", ""), e.get("announce", "")])
    if len(e.get("title", "")) > 100:
        bad.append("episode title is over YouTube's 100 characters")
    if g and not g.get("x"):
        bad.append("announcement without the guest's X handle")
    res = lint_text(" ".join([e.get("title", ""), e.get("announce", "")]))
    return bad + [f"lint: {x}" for x in (res[0] if isinstance(res, tuple) else res)]


def problems(job, c):
    bad, g, cap = [], job.get("guest", {}), c.get("caption", "")
    guest = c.get("speaker", "host") != "host"
    if not cap:
        bad.append("no caption")
    bad += unchecked(job, c, [c["title"], cap])
    if len(cap) > 125:
        bad.append(f"caption is {len(cap)} characters, limit 125")
    if len(c["title"].split()) > 7:
        bad.append("title is over six words")
    everything = " ".join([cap, c["title"], c.get("hook", "")])
    if re.search(r"seven nights(?! (without|in the dark|alone))|link in bio|full (conversation|episode)|subscribe",
                 everything, re.I):
        bad.append("promotion in clip copy (rulings of 2026-12-17 and S2)")
    if guest and not (g.get("x") and g.get("instagram")):
        bad.append("guest clip without the guest's X and Instagram handles")
    if g and not approved(g):     # clips of the host alone too (runbook 5a)
        bad.append(NO_YES)
    if not guest and g.get("x") and g["x"].lower() in cap.lower():
        bad.append("guest tag on a clip of the host alone")
    res = lint_text(everything)
    bad += [f"lint: {x}" for x in (res[0] if isinstance(res, tuple) else res)]
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("job")
    ap.add_argument("--start", required=True)
    ap.add_argument("--per-day", type=int, default=2, choices=[1, 2, 3])
    ap.add_argument("--skip", nargs="*", default=[])
    ap.add_argument("--queue")
    ap.add_argument("--release", action="store_true", help="put the full episode and its announcement first")
    ap.add_argument("--daily", action="store_true", help="two clips a day at the hours of TM2")
    a = ap.parse_args()
    job = json.load(open(a.job))
    job["_dir"] = os.path.dirname(os.path.abspath(a.job))
    out = os.path.join(os.path.dirname(os.path.abspath(a.job)), job.get("out", "."))
    clips = alternate([dict(c, platforms=c.get("platforms", ["YouTube", "X"])) for c in job["clips"]])
    bad = {c["id"]: p for c in clips if (p := problems(job, c))}
    skip = {dt.date.fromisoformat(d) for d in a.skip}
    taken, reels = set(), set()
    clip_slots = list(DAILY) if a.daily else SLOTS
    if a.queue:
        q = json.load(open(a.queue))
        for u in q.get("uploads", q.get("items", q)) if isinstance(q, dict) else q:
            when = u.get("targetDate") or u.get("scheduledAt")
            if when and u.get("status") != "FAILED":
                t = dt.datetime.fromisoformat(when.replace("Z", "+00:00")).astimezone(ET)
                taken |= {(t.date(), s) for s in {*SLOTS, *clip_slots} if abs((t - dt.datetime.combine(t.date(), s, ET)).total_seconds()) < 3600}
                if u.get("platform") == "INSTAGRAM":        # one Reel a day
                    reels.add(t.date())
    day, left, slots = dt.date.fromisoformat(a.start), list(clips), []
    release, ep_bad = None, []
    if a.release:       # full episode at 11:30, then clips from the 1:30 slot
        while holiday(day) or day in skip or (day, SLOTS[0]) in taken:
            day += dt.timedelta(1)
        release, ep_bad = dt.datetime.combine(day, SLOTS[0], ET), episode_problems(job)
        taken.add((day, SLOTS[0]))
    if a.release and a.daily:
        day += dt.timedelta(1)
    while left:
        if not holiday(day) and day not in skip:
            for s in [s for s in clip_slots if (day, s) not in taken][:a.per_day]:
                # next clip in order, unless it needs a Reel and today already has one (--daily allows two)
                c = next((c for c in left[:2] if a.daily or "Instagram" not in c["platforms"] or day not in reels), None)
                if c:
                    left.remove(c)
                    slots.append((dt.datetime.combine(day, s, ET), c))
                    if "Instagram" in c["platforms"]:
                        reels.add(day)
        day += dt.timedelta(1)
    md = [f"# Posting sheet: {job.get('name', job.get('prefix', ''))}", "", "Nothing posts until Brian says go. Times are US Eastern.", ""]
    calls = []
    if release:
        e, g = job.get("episode", {}), job.get("guest", {})
        ann = "\n\n".join([e.get("announce", "").strip(), f"with {g.get('x', '')}\n[YouTube link, once live]"])
        md += [f"## {release:%a %b} {release.day}, {release:%I:%M %p} · Full episode", "", "**YouTube** @dreamcoherence, public",
               *(f"> {l}" for l in [e.get("title", ""), *e.get("description", "").split("\n")]), "",
               "**X** @dreamcoherence, posted by Claude once the episode reads COMPLETED", *(f"> {l}" for l in ann.split("\n")), ""]
        md += [x for p in ep_bad for x in (f"FIX: {p}", "")]
        calls.append(dict(clip="full", call=dict(
            platform="YouTube", studioId=STUDIO, platformAccountId=ACCOUNTS["YouTube"], scheduledAt=release.isoformat(),
            sessionId=e.get("session", "UPLOAD FIRST"), thumbnailMediaId=e.get("cover_media", "UPLOAD FIRST"),
            youtubeData=dict(channelId=CHANNEL, title=e.get("title", ""), description=e.get("description", ""),
                             privacyStatus="public", youtubePlatform="YOUTUBE"))))
    for t, c in slots:
        md += [f"## {t:%a %b} {t.day}, {t:%I:%M %p} · {c['title']}".replace(", 0", ", "), ""]
        for plat, data, text in posts_for(job, c):
            at = dt.datetime.combine(t.date(), DAILY[t.time()], ET) if a.daily and plat == "X" else t
            md += [f"**{plat}** {HANDLE[plat]}, public" + (f", {at:%I:%M %p}" if a.daily else ""), *(f"> {l}" for l in text.split("\n")), ""]
            call = dict(platform=plat, studioId=STUDIO, platformAccountId=ACCOUNTS[plat], scheduledAt=at.isoformat(),
                        sessionId=c.get("session", "UPLOAD FIRST"), **data)
            if plat in ("YouTube", "Instagram"):
                call["thumbnailMediaId"] = c.get("cover_media", "UPLOAD FIRST")
            calls.append(dict(clip=c["id"], call=call))
        for p in bad.get(c["id"], []):
            md += [f"FIX: {p}", ""]
    os.makedirs(out, exist_ok=True)
    open(f"{out}/SCHEDULE.md", "w").write("\n".join(md))
    json.dump(calls, open(f"{out}/schedule.json", "w"), indent=1, ensure_ascii=False)
    print("\n".join(md))
    if ep_bad:
        sys.exit("the full episode needs a fix before the sheet goes to Brian")
    if bad:
        sys.exit(f"{len(bad)} clip(s) need a fix before the sheet goes to Brian")


if __name__ == "__main__":
    main()
