Capture what this working session produced back into the Dream Coherence canon. Session or topic: $ARGUMENTS

Follow `operations/CANON_SYNC_PROTOCOL.md`, Session capture.

1. `git checkout main && git pull`. Create or reuse branch `capture/YYYY-MM-DD-<topic>`.
2. List everything the session produced, then sort each item into one bin: founder ruling, unruled insight, founder seed or recognition, state or plan change, proposed edit to Locked or Governed canon. Items Claude or another AI originated go only to the insight bin, never the seed bin.
3. Founder rulings: append to `DECISION_LOG.md` with the founder's letters and the full P# text, dated today. Do not apply them here; name `/canon-apply` as the next step.
4. Unruled insights: append to `COHERENCE_LOG.md` Active entries under a heading for this session, in the file's entry form (date, class, what surfaced, where it might apply).
5. Founder seeds: append to the Candidate tier of `canon/RECOGNITIONS.md` with source and date. Never to the Locked tier.
6. State changes: update `CURRENT_STATE.md`, `LAUNCH_CHECKLIST.md`, or the relevant Living file from its HEAD version.
   Corrections he made to a piece: his words go in the taste record (`operations/THE_HUMAN_HAND.md` section 6 or `operations/CRAFT_AND_CALIBRATION.md` section 7). If it will come up again, add or change a row in `operations/automation/rules.json`.
7. Proposed canon edits: do not apply. List them in the pull request body as P# entries ready for one-letter rulings, with the strongest counterargument first and a confidence tag.
8. Run `bash tools/canon_audit.sh`. A BLOCK caused by this change stops the commit.
9. Commit, push, open the pull request, and give me its link with the rulings needed in priority order. If nothing needs capturing, say "no canon change" and stop.
