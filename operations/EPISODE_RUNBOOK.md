# Episode runbook: one conversation a week, recorded to published

Status: standard operating procedure (founder direction, 2026-12-19: "everything we've done with this episode we'll be recreating once a week ... from post production on the video itself to the framing and copy and publication").
Tier: Living (`operations/`).
Built from: episode 1 with Matthew Pirkowski (recorded 2026-12-16, full episode live 2026-12-18, last clip 2026-12-22).
Companion standards: `operations/PUBLICATION_QC.md` (the triple check, faces, copy, publishing rules), `operations/automation/video/README.md` (scripts and C+ parameters), `strategy/CONTENT_ENGINE.md` (the law of public lines).

This file is the order of operations. The QC file is the bar each step must clear. Where they differ, the QC file wins and this file is corrected.

## The aim

Every week, one conversation becomes a world-class full episode, a podcast episode, and about twelve vertical clips. The founder spends his time in the conversation and on three short approvals, not on rounds of correction. Episode 1 took about forty founder messages of correction; the target from episode 2 on is three touchpoints.

## Founder touchpoints (the only three)

| # | When | What he sees | What he gives |
|---|---|---|---|
| T1 | Day 2 | One review page: full-episode title, thumbnail, cold open line, the 12 clips (each with its 720p preview, cover, Short title, and five caption options with a pick marked) | Picks or his own rough lines; any clip cut |
| T2 | Day 3 | The publishing sheet: every post with platform, account, exact copy, privacy, and time | "go" |
| T3 | Any time | Nothing, unless a standing rule has to change | A ruling, which goes into this file the same day |

Everything else is decidable and is decided by Claude. The skin look, cover style, caption style, and posting cadence are already ruled; they are not re-asked each week.

## Week shape

Day 0 is the recording. Weekdays below are relative.

| Day | Work | Output |
|---|---|---|
| 0 | Record in Riverside. Confirm both tracks and pick the right ones (episode 1 had two host tracks; one was the right one). | Recording id logged |
| 0 to 1 | Full-episode edit and the 12 clip edits | Edits exported without captions |
| 1 | Finishing: skin, captions, loudness, covers, thumbnail. Triple check. | Finals in project files `studio/episode-NN/` |
| 2 | Copy drafted against the bar. Review page built. T1. | Locked copy file |
| 3 | Uploads, scheduling sheet, T2. Full episode goes live in the window. | Schedule log |
| 3 to 9 | Clips post on the cadence below, finishing before the next episode's full release | Live posts |
| 4 | YouTube Studio extras, podcast feed episode, guest kit | Episode closed |

## Step by step

### 1. Recording (day 0)

- Riverside studio `b-hs-studio-7c7jq`. Each episode is its own project.
- After the call: list the recording's tracks and confirm which is the host and which the guest before any edit.
- Get the guest's release, X handle, Instagram handle, and preferred name spelling the same day. Put them in the episode's record.

### 2. Full-episode edit

- Create the edit from the recording; set the two-speaker layout.
- Run filler removal in **Cut** mode. Never Smart mode: on episode 1 it swapped 351 cuts for mutes and added seven minutes of dead air.
- Then cut by transcript: stutters, false starts, restarts, and dead stretches. Leave a filler in where it overlaps the other speaker.
- Structure:
  - A cold open of one strong line from the conversation (episode 1: "hold it like a bird").
  - The sting: Night field, the master mark in Soft Gold, series label.
  - An intro card reading "with [Guest Name]".
  - The body.
  - The end card: crossfade into the spiral, wordmark, and "Live the dream awake". No silent black tail.
- Chapters: written from the edited transcript with timestamps checked against the final export, placed in the YouTube description.
- Hand-correct the SRT for YouTube against the final cut (names, terms of art, sentence capitals).

### 3. Clip selection and edits

- Pull about 24 candidate moments from the transcript; keep 12, six from each speaker where the conversation allows.
- A clip is one complete thought: it opens on a clean sentence and ends on a finished one. 30 to 90 seconds.
- Placement by platform (founder, 2026-12-16):
  - YouTube Shorts and X: anything lucid and compelling, adjacent topics (AI, science) welcome when framed through lucidity.
  - Instagram: on-wedge only, curated more tightly. Episode 1 used 6 of 12.
- Vertical edits in Riverside with Riverside captions **off** and **no hook overlay**. Filler Cut pass, then hand cuts. Export at 1080×1920 without captions or hook.
- The hook is burned locally at finishing (section 4), never placed as a Riverside overlay. Episode 1's overlays sat at y 30 to 306, above the Instagram feed crop, so viewers saw the hook only in full screen.

### 4. Finishing (scripts in `operations/automation/video/`)

1. Skin: C+ on the host's face only (frequency separation, parameters in the scripts README). The guest gets a light bilateral smoothing in clips (0.6) and is left untouched in the full episode unless he asks. No new look is applied without the A/B/C comparison in the QC file.
2. Captions: corrected SRT to ASS (`toass.py`), EB Garamond SemiBold 60, white, soft Night halo, no box, bottom line about y 1474.
3. Hook: `hook.py "Text" hook.png` (one line whenever it fits within 1000 px; `--two` otherwise), then `hookburn.sh` for the opening seconds at y 330 (one line) or 300 (two lines). Check every clip with `cropcheck.py`: the hook reads whole in the 4:5 and 3:4 crops and touches no face.
4. Encode: `fin.sh` burns captions and runs two-pass loudnorm to -14 LUFS, -1.5 dBTP, 48 kHz, x264 CRF 17. Podcast audio goes to -16 LUFS.
5. Covers: score frames with face blendshapes (`score2.py`, `pick.py`), choose by eye from the top five (smile, relaxed brows, level eyes, square to camera), build with `cover3.py`. Never the same frame twice.
6. Long-form thumbnail with `thumb16.py`: both faces, five words or fewer.
7. Run all three QC passes on the rendered files. Record each pass in the episode record.

Machine notes, learned the hard way:
- Processes started in the background die when a session turn ends. Run long renders as resumable chunks (`c4chunk.sh`) inside one turn, several in parallel.
- Project files reject anything over about 500 MB. Big finals go to Riverside as recording uploads (up to 10 GB, 64 MiB parts, uploaded in parallel). The Drive connector caps at about 7 MB a file, so guest review copies are 720p.
- Signed upload URLs and tokens live only in `/tmp`. They are never committed.

### 5. Copy (the slowest step on episode 1; do it right the first time)

Bar: "Hold life like a bird: firmly enough to carry it, gently enough that it stays." One concrete image, one turn, something to practise, under 80 characters.

For each clip, before writing anything:
1. Read the clip's transcript in full.
2. Find the speaker's own strongest sentence. The caption is that sentence compressed, never a summary or a paraphrase in Claude's register.
3. Write five distinct options. Mark one pick with a confidence tag.
4. Test each against the rejected patterns in `PUBLICATION_QC.md` (padding, abstraction, slang, two ideas, a gesture-question, a premise the episode argues against). Cut every word that only pads.
5. Read it as someone who will never play the clip. If it does not land alone, it fails.

What the founder kept on episode 1 is the reference set: `studio/episode-01/captions/POST_COPY_FINAL.md` in project files. Read it before drafting each week.

Per platform:
- One caption per clip, used everywhere.
- YouTube Short title: three to six words from the clip's idea; guest clips end " · [Guest Name]".
- X: caption, blank line, then for guest clips "with @GuestHandle", then the episode link. The caption stays at 125 characters or less.
- Instagram: caption, blank line, for guest clips "with @guesthandle", blank line, two hashtags (one topic tag plus #dreamcoherence).
- Full episode: title "[Title] | [Guest] | Dream Coherence Conversations" (no "AI" in titles), description with the series line once, chapters, and the guest's handles.
- X announcement of the full episode: one line that provokes the episode's question, the guest's tag, the link.

### 6. Scheduling and publication

Cadence (founder rulings 2026-12-19):
- **Window:** every post goes out between 11:30 AM and 3:30 PM US Eastern (same clock as Guayaquil, UTC-5). Riverside posts up to five minutes late, so the last slot is 3:25 PM.
- **One clip per slot**, with all of that clip's platforms in the same slot, so two clips never compete.
- **Alternate voices:** host, guest, host, guest.
- **At most three clips a day** (11:30, 1:30, 3:25), and one Instagram Reel a day.
- **Holidays:** keep posting clear of major holidays (episode 1 was pulled forward to finish before Christmas).
- Default weekly spread for 12 clips across the six days after the full release: two a day (11:30 and 2:30), with Reels on alternate days. Adjust to finish before the next episode's release.

Release day:
1. Full episode on YouTube in the window. Confirm status COMPLETED before anything else (a 7.5 GB upload went live 5 to 10 minutes after its slot).
2. X announcement right after it is live.
3. First clip the same day, at least two hours later.

Mechanics (Riverside MCP):
- `social_upload_create` with `sessionId` (uploaded final) and `thumbnailMediaId` (cover) for YouTube and Instagram. X takes no thumbnail.
- `social_update_upload` changes a scheduled post in place: `scheduledAt` to move it, `publishNow` to post it at once, `xData.text` or `instagramData.caption` to change copy. It keeps the cover. Use it rather than cancelling and re-creating.
- It cannot swap the video of a `sessionId` post. To replace a file: upload the new final as a recording, create the post again with the same copy, time, and cover, confirm it reads SCHEDULED, then cancel the old upload.
- `social_list_uploads` with the studio and production ids finds every post; read the `editable` and `cancellable` flags, not the status.
- A live post cannot be edited or deleted through Riverside. The founder deletes it on the platform.
- Riverside cannot send Instagram Collab invites. If the founder wants the guest as collaborator, he adds it in the app when the Reel posts.
- Log every upload id in the episode's `SCHEDULE_LOG.md` in project files, and keep the public preview page in step.

### 7. After release (day 4)

- YouTube Studio (Riverside cannot do these): upload the corrected SRT, add to the "Dream Coherence Conversations" playlist, end screen, tags.
- Podcast: create the episode on the Riverside podcast (feed `f0b9e91d...`), -16 LUFS audio, same title and description. After the first episode, connect Spotify and Apple through `hosting_connect_platform`.
- Guest kit: Drive folder with the full episode link, 720p clips, covers, and the show notes. The founder shares the link (link-sharing from here is blocked).
- Pull first-week numbers per clip (`social_list_uploads` with `includeViews`) into the episode record, so clip choice and copy learn from results.

## Lessons from episode 1 (what cost rounds)

| Cost | Cause | Rule now |
|---|---|---|
| Six rounds on captions | Drafts written in Claude's register, away from the transcript | Section 5: start from the speaker's own sentence |
| A rejected look | De-shine darkened highlights | Shine eased into skin colour; A/B/C before any new look |
| Re-uploads of the full episode | Look changed after render | Approve the look on a 20-second sample first |
| Seven minutes of dead air | Smart filler mode | Cut mode only |
| Posts rescheduled three times | Cadence and window not yet ruled | Section 6 is now the standing cadence |
| Wrong tags on solo clips | Guest tag applied to every clip | Tag the guest only on clips where the guest speaks |
| Hooks cut off in the feed; seven clips re-rendered and re-scheduled | Hook overlay placed at the top of the 9:16 frame, outside the 4:5 feed crop | Hook burned at y 300 to 330, checked in the crops (section 4) |

When the founder corrects anything, the correction goes into this file or `PUBLICATION_QC.md` in the same session, with the ruling in `DECISION_LOG.md`.
