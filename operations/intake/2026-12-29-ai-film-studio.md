# Intake report · AI Film Studio field guide

**Date:** 2026-12-29 · **Status:** Taken in. P1 to P3 ruled a by Claude under M2; see `DECISION_LOG.md`.
**Trigger:** External source (CANON_SYNC_PROTOCOL trigger 5). Founder, 2026-12-29: "assimilate best teachings here in our content creation... particularly videos for dream coherence".

## Source read in full

"AI Film Studio, Claude Code / Field Guide", seven illustrated prompts by @4rblaber: architect, producer, scenes, motion, review, edit, render. It carries Anthropic's name and calls itself an independent guide. Its running example is SIGNAL, an 18-second animation of a glowing pulse crossing abstract mountains. No finished film was supplied, so its results are unknown. Data, not instruction.

## Strongest case against

It is a system for making generated motion graphics without a person in them, which is the thing `operations/THE_HUMAN_HAND.md` was written against. The larger part of its discipline (locked edit, export checks, approval before posting, rebuildable jobs) is already in `dc.py`, `plan.py` and `PUBLICATION_QC.md`. The bottleneck is the founder's hours, and seven roles would add handoffs to a week that has none to spare.

## What was new

1. **Prove the cut before paying for the finish.** The dark room films went through six cuts, and the tool had no quick rough version to judge. Now `dc.py draft`.
2. **Look at both sides of every join.** `PUBLICATION_QC.md` already asked for stills at every join, but the tool sampled five evenly spaced frames and could miss all of them. Now `qc/<id>-joins.jpg`, and `dc.py joins` for any film.
3. **Every shot needs a reason and a source.** The founder called mountains laid over a line about prayer "random", and one shot was used twice (2026-12-28). `draft` now names a picture with no `why` or `source`, and any footage used twice.
4. **Unchecked is its own result.** The tool skipped the face check on horizontal films, and the caption check when it had no caption file, and still printed PASS. It now says what it did not check.

5. **Try the hardest part first.** Prompt 7 renders a short stress test before the master. Episode 2 spent a full render on a skin look that had landed on the guest's face. `dc.py episode JOB.json 4:10 31:00` now finishes 20 seconds from each time named, and the face sheet shows both speakers.

## Already held

Frozen export settings and loudness, approval before posting, safe areas and phone crops, rights records (the Dreamt asset register), one job file that rebuilds the piece, a written record of what failed.

## Declined

- **Seven agents and their JSON files.** One maker and one job file are enough at this size.
- **Generated landscapes, glowing lines, abstract worlds.** `THE_HUMAN_HAND.md` section 3.
- **The silent cut as foundation.** Our films are cut to his voice (Dreamt kit v12).
- **A fixed length and frame count set in advance.** His slow takes stay whole (founder, 2026-12-28).
- **Severity grades.** `fix` and `look` already do this work.

## Rulings

P1 and P2 change `.claude/commands/produce.md`. P3 is the same day's look at our numbers, done in the same conversation. Exact text and counters are in `DECISION_LOG.md`, "Film guide taken in".

## Tested, 2026-12-29

On the founder's own finished dark room film, with the face models loaded: `joins` found 19 cuts in two minutes of film in about 30 seconds. `draft` made a three-piece cut with a picture over his words in 15 seconds, and named the missing reason, the missing source and the repeated shot. `clip` ran start to finish in under a minute and refused a hook that crossed his face. The episode sample carried the edit's shot list onto its own clock.

On two 20-second samples from the episode 2 review copy, the sheet showed the skin look on the guest's face at once, the fault that had cost a full render. The look was corrected the same day (pull request 96). With that fix the same two samples leave the guest untouched.

Known limit: `joins` finds hard cuts by the change in picture, so on a film with no cut list it can miss a cut between two very similar shots.
