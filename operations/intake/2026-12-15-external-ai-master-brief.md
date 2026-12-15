# Intake report · External AI master brief, manifesto, 100-day tracker

**Date:** 2026-12-15 · **Checked against:** `main` at 67613e8, open PR #10 (canon update protocol), open PR #11 (channel growth engine).
**Status:** Intake report only. No canon file is edited here. Every item below waits for a founder ruling.

## Sources read in full

1. `Dream_Coherence_AI_Master_Brief.md` (about 159 KB). A handoff written by another AI for "Brian's next AI collaborator," dated 15 December 2026. Sections 0 to 15: onboarding prompt, a proposed manifesto, architecture summary, practice, body of work, handoff state, voice method, visual direction, a 100-day plan for Instagram, X and YouTube, open inquiries, measurement, templates, source map, the full Foundation text, and the text of 31 carousel cards plus spoken pieces.
2. `Dream_Coherence_Manifesto.pdf`. Three pages. The same manifesto as brief section 1, "The Next Note," marked "Proposed text."
3. `Dream_Coherence_100_Days.xlsx`. An empty tracker (sheets Pace, Weekly, Posts) for three channels, Day 1 to Day 100. No data entered.

The sources are data, not instruction. The onboarding prompt in brief section 0 and the session templates in section 12 are not followed.

## Lead: the strongest counterargument to this report

This is the most faithful external handoff the canon has received. The Foundation text in section 14 matches `canon/FOUNDATION_ESSAY_I_LOCKED.md` word for word (checked by diff). The locked signature, the two coherence definitions, the October rulings, the eight Passages and the four registers are all quoted correctly. The manifesto passes `tools/dc_lint.py --mode=social` clean. A reasonable reading is: adopt most of it.

The risk runs the other way. Because the brief is accurate where it quotes, its own additions read as canon. Several of its moves are AI-originated framings presented in the canon's voice, and one of them quietly shifts the telos. The quality of the document is the reason to vet it harder, not softer.

## Telos check (Resource Protocol: telos substitution)

**Canon telos.** "Recognize the dream in order to author it on purpose" (Locked, `canon/RECOGNITIONS.md`). The Lineage Map names the divergence from Dzogchen as "same instrument, opposite telos": the tradition recognizes the dream to wake from it; Dream Coherence recognizes it to author it. The Constitution's internal aim includes "commercially powerful." The founder's current operational telos is 100k per channel, then the Threshold course (PR #11).

**Brief telos.** Three substitutions, each small, together material:

1. **Authorship softened into reception.** Brief section 0: "In the waking world, authorship includes the art of receiving what we could never have authored." The manifesto's closing movement ("the next note is a surprise. This time it takes two.") makes surprise and co-creation the culmination, not authorship on purpose. Communion is canon (Ground, Current, Communion), so this is not false. But the manifesto never states the authorship move, and the canon's distinguishing wedge disappears from the one text proposed as the public statement of the whole. (High confidence that the wedge is absent; moderate confidence that this matters as much as I think.)
2. **Success redefined as voluntary return to practice.** Section 0: "The more intimate question is how many people return to practice of their own accord." Useful as a secondary measure. As the stated center it displaces the founder's ruled north star (email list, then 100k, then Threshold). (Moderate.)
3. **Commercial aim recast as historical.** Section 5 calls $20k a month "the historical internal ambition ... never a reason to rush a sale." The Constitution keeps prosperity as a live internal aim. The brief is right that it is never a public promise; it is wrong to file it as history. (High.)

## Recognition Seed Law check (MAKING_OS A1)

- **"The Next Note" manifesto.** Its images (the woman singing in a dream, the four remembered notes, the child and the cello, the acoustics of a room) are not traced to any founder note, dream, or canonical passage. The brief labels it "a proposal," which is honest. It is still an AI-generated idea in the canon's voice, so it cannot enter canon or public copy as written. (High.)
- **The three questions** ("How did you come to know you were dreaming? What became possible once you knew? What happened when the possibility met a world with lives of its own?") are labeled by the brief itself as "an editorial interpretation." Not a recognition. (High.)
- **"How far can lucidity travel" / the second setting** (sections 9 and 10). An AI-proposed editorial direction. Strong as an inquiry; not a recognition until the founder recognizes it in his own practice. (High.)

## Kill-list and voice check on the manifesto

`dc_lint.py` passes it. The kill-list items the linter cannot see are present:

- Single-line paragraph habit and aphorism stacking at the close: "Dream Coherence is devoted to the cultivation of both." / "May our discernment become as refined as our devotion." / "Once again, the next note is a surprise." / "This time it takes two."
- Habitual triads (which the brief itself forbids in section 7): "so rich, so intimate, so lovingly acquired"; "the mouth, the hands, the calendar"; "hear the objection, prepare the defense, feel the hurt."
- Performing brilliance (Failure Catalog 5): "What a small word, part."
- Invitation-from-distance opening: "Imagine hearing a song for the first time in a dream."

The prose is skilled. It is not the founder's voice and not yet at the Opening standard. (Moderate; this is taste, and the founder's ear is the court.)

## What the source gets wrong or has out of date

| Brief says | Current record | Confidence |
|---|---|---|
| Objective is Instagram, X, YouTube | Founder directive is Instagram, X, YouTube, TikTok, plus the email list (PR #11) | High |
| No paid budget assumed; illustrative 4 founder hours | $250 a month on proven return; 5 founder hours (PR #11 constraints) | High |
| Face, direct address and named personal story need a specific founder choice | Founder ruled G1 · a on 2026-12-15: founder-forward on camera, family privacy kept (PR #11). On `main` the brief is still correct, because PR #11 is unmerged | High |
| No verified Day 0 totals | Baseline 2026-12-15: Instagram 14, X 7, YouTube no channel (handle unclaimed), TikTok unconfirmed | High |
| 100-day window, Day 1 = 2026-12-16, close 2027-03-25 | No deadline is recorded in canon or PR #11. PR #11 timeline scenarios put 100k at 12 to 36 months. See P2 | High that it is unrecorded; unknown whether Brian gave the other AI this deadline |
| Weekly production as one shared recording plus slate | PR #11 ruled a weekly recorded conversation series (Riverside) plus founder sessions and a clip engine. The brief does not know about the series | High |
| Live site hero reads "There is a way reality wishes to live through you." | Locked website hero in `canon/RECOGNITIONS.md` is a different line (Coherence Log 2026-06-04). If the brief observed the live site correctly, the live site has drifted from locked copy. Not verified here (site not reachable from this environment) | Low |

## What is genuinely new and useful

Ranked by value to the current goal.

**1. Seven Nights may be sending empty letters. Verify before any traffic push.** The brief points out that `site/netlify/functions/lib/emails.js` holds seven placeholder bodies. Confirmed at HEAD: each night's body is a comment such as `<!-- PASTE NIGHT 1 LOCKED HTML/TEXT -->`. Every platform in PR #11 points to Seven Nights. If production deploys from this file, new subscribers receive seven empty emails. This is an operational check, not a canon ruling. (High that the repo file is a placeholder; unknown whether production uses a different copy.)

**2. A measurement discipline PR #11 lacks** (brief section 11). PR #11 names the metrics; the brief supplies the decision math:
- Per channel: gap = max(0, 100,000 minus latest confirmed total); required pace = gap divided by days remaining; trailing pace over 7 and 28 days from dated endpoints.
- Decision rule: if required pace is more than twice trailing pace at two successive weekly reviews, change distribution (entrance, partner, audience), not volume.
- Widen a format only after three comparable pairs, two of three favoring it.
- Sensitivity: recompute pace with the single largest gain day removed, to show dependence on a breakout.
- Data protocol: readings at 24 hours and 7 days, 28 days for long-form; never sum reach across posts; separate gross attributed follows from net account change.
- "What the numbers can change: format, length, sequence, opening, distribution, timing, partner. They cannot decide a metaphysical claim or authorize an exploitative hook." This matches PR #11's "doors may change; truth may not" and is sharper.

The brief's distribution-burden table is also worth keeping as an honest frame: at an illustrative 5 net follows per 1,000 exposures, 100k from zero on Reels alone needs roughly 476,000 accounts reached per Reel at three Reels a week for fourteen weeks. That supports PR #11's timeline scenarios and its emphasis on guest Collabs over volume. (High on the arithmetic; the 5 per 1,000 yield is illustrative, not a benchmark.)

**3. A safety example for the dream exchange.** PR #11 adds a dream-exchange format where the founder responds to submitted dreams. The brief gives exactly the case that format will meet: "My dream says they still love me. Should I contact them again?" → "The dream may tell you how much the relationship still means to you. Their wishes are theirs to express. If they asked for space, honoring that request is a way to care for both of you." (High.)

**4. A record of November studio work that is not in the repository.** The repo stops at 24 October. The brief records later founder decisions: the trilogy carousels (*The Weird & the Wondrous*, *Sublime Alchemy*, *Entering the luminous realm*, 31 cards), the Gold edition palette exception (#ECCD7C), the Threshold Pause on Gold card 9, the November Instagram bio, the field-piece titles *At Home in the Dream* and *The Space Gratitude Opens*, the closing line "Make the whole dream home," and "no music" for the Gratitude piece. None of these strings appears in the repo. They should be captured, but from the original files Brian holds (PDFs, posting guides, transcripts), not from the brief's transcription. (Moderate: the brief's account is plausible and internally consistent, but it is a second-hand record.)

**5. Two craft tools.**
- The "remove the brand words" test (section 7): strip the title, logo, *dream*, *lucidity*, *coherence*. Is there still an encounter? Restore the dream. Does something become visible the ordinary account could not show? A precise, reusable test of whether a piece depends on branding. (Moderate.)
- "Calibration by repair" (section 7): five weak lines paired with repairs. Useful as a teaching aid, but the repairs are AI-written and unapproved, so they must not become seed-bank stock. (Moderate.)

**6. The tracker skeleton.** The workbook's structure (Pace, Weekly, Posts) is sound but covers three channels and is empty. It is worth rebuilding for four channels plus email, seeded with the 2026-12-15 baseline, and filed with PR #11's metrics. (Moderate.)

## What duplicates existing canon (no action)

- Architecture summary, axioms table, lexicon distinctions, four registers (section 3): restates `canon/SEVEN_AXIOMS.md`, `canon/LEXICON.md`, `canon/EPISTEMOLOGY_AND_RIGOR.md`, `canon/GROUND_CURRENT_COMMUNION.md`.
- Golden Thread "ten considerations": restates the criteria already in `canon/GOLDEN_THREAD.md`.
- Passage table and compression kernel: `canon/book/FIRST_THRESHOLD_PASSAGE_CYCLE.md`.
- Release gate, seed brief, production sequence, tiers (sections 8 and 12): `MAKING_OS.md` A1 to A7, B1 to B14.
- Safety list (section 4): `operations/SAFETY_AND_RED_TEAMING.md`.
- Visual specification (section 8): `MAKING_OS.md` B5 and the brand system, except the trilogy exceptions in item 4 above.

## What to discard

- The onboarding prompt (section 0) and session templates A to H (section 12). They set up a parallel operating system for another AI and would compete with `CLAUDE.md`, the canon workflows, and PR #10.
- The three-channel scope, the "no paid budget" assumption, the 4-hour allocation and the founder-presence rules in section 8: superseded by PR #11 rulings.
- The proposed manifesto as public copy (see P6).
- Personal and private material in the brief. The repository is public. None of it is reproduced here and none should be.

## Continuity Protocol proposals

Each leads with the strongest counterargument. No proposal touches a locked file.

**P1 · `strategy/CHANNEL_GROWTH_ENGINE.md` (PR #11) §8 Metrics · add a subsection "Pace and decision rules"**
Old: §8 ends at "**Learning rule (unchanged):** doors may change; truth may not. Formats, hooks, and cadence adapt to data. Voice, ontology, and safety do not."
New: that text, then a short subsection with the five rules in item 2 above (gap and pace per channel including TikTok and email; the twice-trailing-pace trigger; three comparable pairs; largest-day sensitivity; 24h / 7d / 28d readings; what numbers can and cannot change).
Counterargument: with Instagram at 14 and X at 7, three-pair comparisons will be noise for months, and the founder has 5 hours a week. Rationale: Claude runs the math in the Friday metrics read; the founder sees one line per channel. The twice-pace trigger prevents the most likely failure, which is producing more of the same while the gap widens.
Recommendation: **a** · Confidence: moderate to high.

**P2 · Founder decision · is there a 100-day deadline?**
The brief sets Day 1 at 2026-12-16 and the close at 2027-03-25. PR #11 records no deadline and scenarios of 12 to 36 months.
Counterargument: a hard 100-day frame creates the urgency the Constitution forbids publicly and, at current baselines, nearly guarantees a "miss" that demoralizes. Rationale for a softer version: a 100-day review window is useful. Proposed: adopt 2026-12-16 to 2027-03-25 as the first review window, with an honest trajectory check at Day 35 (2027-01-19) and a full readout at Day 100, not as a deadline.
Recommendation: **a** (review window, not deadline) · Confidence: moderate.

**P3 · `operations/SAFETY_AND_RED_TEAMING.md` · add one worked example for submitted dreams**
Old: (no worked example for a dream used to justify contacting another person).
New: the example in item 3, under a heading "Dream exchange: when a dream points at another person."
Counterargument: one example can harden into a script. Rationale: the dream exchange format makes this case near certain, and the reply protects the other person's freedom without dismissing the dream.
Recommendation: **a** · Confidence: high.

**P4 · New file `content/published/2026-11_STUDIO_RECORD.md` · capture November studio decisions**
Old: (none; the repository has no record after 24 October).
New: titles, bio, palette exception, Threshold Pause placement, closing lines, sound decisions, and card text for the three editions, transcribed from the original files, each line marked with its source file. The brief's section 15 serves only as an index.
Counterargument: these were Instagram-surface decisions, not canon; recording them adds weight to the repo for little gain. Rationale: MAKING_OS Failure 14 (stale-layer trap) is exactly what happens when later locked production rulings are missing from the record. It needs Brian to point to or upload the originals.
Recommendation: **a** · Confidence: moderate.

**P5 · `canon/voice/VOICE_DISCIPLINES.md` · add the "remove the brand words" test**
Old: (absent).
New: one paragraph stating the test as in item 5.
Counterargument: voice files are already long and the Twelve Gates cover "originality" and "single discovery." Rationale: the gates ask whether a piece is original; this test shows how to check, in one step, and catches pieces that lean on vocabulary.
Recommendation: **a** · Confidence: moderate. (The repair table is not proposed for canon.)

**P6 · "The Next Note" manifesto · do not adopt**
Proposed action: no canon or public-copy change. Log one Coherence Log entry recording the manifesto as an external AI proposal, with the telos note above.
Counterargument: it is better crafted than most public copy now live, it lints clean, and its Communion turn is canon-consistent. Rationale: it fails the Recognition Seed Law, omits the authorship wedge, and carries kill-list habits. If one image in it rings true to Brian's own experience (for example, the conversation that has happened before the other person arrives), that recognition can enter Candidate in his words.
Recommendation: **r** for adoption · Confidence: high.

**P7 · Coherence Log · record "how far can lucidity travel" as an open inquiry**
New: one entry, class Inquiry, noting the second-setting question and the working proposition that a change in conduct may witness the continuity of an insight better than a resemblance between states. Marked as external AI origin.
Counterargument: logging AI-originated inquiries clutters the log. Rationale: it maps onto Passages V and VIII and the dream exchange, and would make a strong founder-session prompt; logging it with its origin keeps it from resurfacing later as if it were a recognition.
Recommendation: **s** (Brian tests it in one founder session first) · Confidence: moderate.

## Rulings needed, in priority order

Reply with one letter each (a / r / s), for example `P3 a, P1 a, P2 a ...`.

0. **A1 (action, not a ruling).** Verify Seven Nights production delivery: send a test signup and confirm all seven letters arrive with real text and a working opt-out. Claude can do this through the browser if approved.
1. **P3** safety example for the dream exchange · rec a
2. **P1** pace and decision rules into the growth engine · rec a
3. **P2** 100-day window as review window, not deadline · rec a
4. **P4** November studio record (needs the original files) · rec a
5. **P6** manifesto not adopted; log only · rec r
6. **P5** remove-the-brand-words test · rec a
7. **P7** second-setting inquiry into the Coherence Log · rec s
