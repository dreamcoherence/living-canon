# Episode runbook: one conversation a week, invited to published

Status: standard operating procedure (founder direction, 2026-12-19: "everything we've done with this episode we'll be recreating once a week ... from post production on the video itself to the framing and copy and publication").
Tier: Living (`operations/`).
Built from: episode 1 with Matthew Pirkowski (recorded 2026-12-16, full episode live 2026-12-18, last clip 2026-12-22).
Companion standards: `operations/PUBLICATION_QC.md` (the triple check, faces, copy, publishing rules), `operations/automation/video/README.md` (the finishing tool, its job file, and C+ parameters), `.claude/commands/produce.md` (the route for everything that is not an episode), `strategy/CONTENT_ENGINE.md` (the law of public lines).

This file is the order of operations. The QC file is the bar each step must clear. Where they differ, the QC file wins and this file is corrected.

## The aim

Every week, one conversation becomes a world-class full episode, a podcast episode, and 2 to 12 vertical clips, as many as the conversation earns (founder, 2026-12-27). The founder spends his time in the conversation and on three short approvals, not on rounds of correction. Episode 1 took about forty founder messages of correction; the target from episode 2 on is three touchpoints after the recording.

## Founder touchpoints after the recording (the only three)

| # | When | What he sees | What he gives |
|---|---|---|---|
| T1 | Day 2 | One review page: full-episode title, thumbnail, cold open line, the clips, up to 12 (each with its 720p preview, cover, Short title, and five caption options with a pick marked) | Picks or his own rough lines; any clip cut |
| T2 | Day 3 | The publishing sheet: every post with platform, account, exact copy, privacy, and time | "go". It is asked for only once the guest has said yes (section 5a) |
| T3 | Any time | Nothing, unless a standing rule has to change | A ruling, which goes into this file the same day |

Everything else is decidable and is decided by Claude. The skin look, cover style, caption style, and posting cadence are already ruled; they are not re-asked each week.

## Week shape

Day 0 is the recording. Weekdays below are relative.

| Day | Work | Output |
|---|---|---|
| 0 | Record in Riverside. Confirm both tracks and pick the right ones (episode 1 had two host tracks; one was the right one). | Recording id logged |
| 0 to 1 | Full-episode edit and the clip edits | Edits exported without captions |
| 1 | Finishing: skin, captions, loudness, covers, thumbnail. Triple check. | Finals in project files `studio/episode-NN/` |
| 2 | Copy drafted against the bar. Review page built. T1. The guest's private review goes out (section 5a). | Locked copy file |
| Guest's yes | Uploads, scheduling sheet, T2. Full episode goes live in the window. Day 3 at the earliest. | Schedule log |
| Next 6 days | Clips post on the cadence below, finishing before the next episode's full release | Live posts |
| Day after release | YouTube Studio extras, podcast feed episode, guest kit | Episode closed |

The guest's yes can take a week. Keep one finished episode ahead, so that a slow answer never leaves a week empty and nobody is hurried.

## Before the recording

Founder direction, 2026-12-27: "basically just need to book guest, do some light prep, have convo, and you do the rest." Names, addresses, outreach notes and prep are private. They stay out of this repository, in project files `studio/guests/` and private documents.

| Step | Claude | Founder |
|---|---|---|
| Choose | Keeps a researched shortlist: audience read on the person's own page, why now, the question only they can answer, the route in | Picks names |
| Invite | Makes a designed four-page PDF for this one person: their name on the cover, the founder's note and one question, what they leave with, the reply. The note is written only from what the founder says about them. Design and build script: project files `studio/guests/invitation-pdf/` | Gives a sentence or two on each person: how he knows them, what he most wants to ask. Approves and sends each one |
| Follow up | Drafts one note after ten days and one more two weeks later, then rests the name for six months | Sends |
| Book | On a yes, drafts the confirmation and the calendar invite: 90 minutes, one guest link, time in both time zones | Approves. An invite notifies the guest |
| Meet first | Offers a short call when the guest does not know the founder | Has the call if wanted |
| Guest notes | Drafts a few themes for the guest, about a week ahead. They may strike, change or add | Sends |
| Light prep | One private page, two days ahead: the heart of it, who they are, six questions, where to be careful, the close | Reads it in five minutes |
| Studio check | When the invite is made, and again the day before: open the invite's link in a browser that is not signed in to Riverside. It must read "Welcome to" the studio. "This studio is not live yet" means it is a host link, and the guest would be shut out. The invite carries one link only, with no Google Meet beside it | Nothing, unless something fails |

**What every guest is promised.** The words a guest reads are in the PDF invitation (kept with the guest files, outside this repository). The invitation page (`invitation.html` in `dreamcoherence/site`) must say the same before it is published.

1. 60 to 90 minutes of their time. 90 are booked, about 50 to 60 are conversation, and the start and close are spacious.
2. Nothing is posted without their permission. They see the episode and every clip first, and anything they would rather leave out comes out.
3. 2 to 6 clips of them, theirs to share on their own pages. We share them on ours too (founder, 2027-01-01). The conversation may yield more clips than that in all.
4. They are tagged in everything they appear in, and we point to whatever they choose.
5. The raw files, if they want them.
6. We say plainly that a repost would be appreciated (founder, 2027-01-01). It is asked once and never pressed.

**Craft of the invitation.** Lead with what the guest leaves with, then the time it takes, then the promises. Show real people from real episodes, with their permission, and add faces as guests are published. Name one thing they made and published (a poem, an essay, a post about their work), say why it belongs in this conversation, and ask the one question it opens. Start from their own pages, Instagram first. They should feel seen for their work. Leave out biography, dates, numbers, old interviews and anything personal, so it never feels like we have been watching them. A line that would fit anyone in their field is too flat (founder, 2027-01-01). It should sound like the founder talking to them, sweet and gracious, and say in plain words that he would love to have them on (founder, 2027-01-01). Never claim the founder has read, watched or felt something he has not said. Never pitch the advisory, the course or the list, in the invitation or at any later step. The handle is @dreamcoherence on Instagram, X and YouTube.

**Shape of the 90 minutes.** Arrive (about 15): hello, sound, light, a breath, what they would love to talk about. Talk (50 to 60). Close (about 15): what to point people to, handles, how they like their name, and the permission promise said aloud. The guest may be invited beforehand to bring a dream or an image that has stayed with them. It is optional, and it follows the same permission rule.

## Step by step

### 1. Recording (day 0)

- Riverside studio `b-hs-studio-7c7jq`. Each episode is its own project.
- After the call: list the recording's tracks and confirm which is the host and which the guest before any edit.
- Get the guest's X handle, Instagram handle, preferred name spelling, and what to point people to, the same day. Permission to publish comes later, once they have seen the edit (section 5a). Put them in the episode's record.

### 2. Full-episode edit

- Create the edit from the recording; set the two-speaker layout.
- **The light touch (founder, 2026-12-29).** The first guest felt episode 1 was over-cut and lost its natural flow. "We want natural flow as much as possible just removing any parts on my side that sound stupid essentially." So:
  - Cut the founder's blunders, his repeats, and fluff that does not help the conversation. When in doubt, it stays.
  - No automatic filler removal. Ums, pauses, false starts that recover, and warmth between the two stay. A tidier sentence is not a reason to cut.
  - The guest's words come out only for privacy, or when the founder's question that led to them comes out. Name every such cut to the founder, and to the guest before their yes.
  - Read each cut once more against the founder's sentence above before rendering. Episode 2's first pass had 34 trims and 68 ums. That was tidying. The second had 17 trims and no ums.
- Cut in the quiet between words. Listen to every join with `listen.py`'s ear on five seconds either side: a transcript's times are not good enough to cut by.
- Pull each speaker alone in 4K: copy the edit, delete the other person's clip, set the full-screen layout, export at 2160p. Light, colour and voice level are then set per person, and the camera changes are ours.
- Structure:
  - A cold open of one strong line from the conversation (episode 1: "hold it like a bird").
  - The sting: Night field, the master mark in Soft Gold, series label.
  - An intro card reading "with [Guest Name]".
  - The body.
  - The end card: crossfade into the spiral, wordmark, and "Live the dream awake". No silent black tail.
- Chapters: written from the edited transcript with timestamps checked against the final export, placed in the YouTube description.
- Hand-correct the SRT for YouTube against the final cut (names, terms of art, sentence capitals).

- **Mouths and words.** `dc.py qc` compares a finished file with the edit it came from. An edit assembled outside `dc.py` also has to be compared once with each speaker's own recording, because a late picture there passes every later check. Episode 2's hour runs one frame late (0.04 seconds, below what people notice) and was left as it was; two frames or more is fixed before anything is shown.
- **Whose line is it?** Before asking the founder about a sentence, check the per-speaker transcript and say who speaks it. Episode 2 credited one of his own lines to the guest. After a cut inside a sentence, transcribe the finished file around the join: a half sentence can survive an edit that looks right.

### 3. Clip selection and edits

- Bring the founder the clip ideas first: title, who speaks, length, what it speaks to, and the exact words. Cut after he chooses (founder, 2026-12-29).
- Pull about 24 candidate moments from the transcript; keep 2 to 12, only those that stand on their own, balanced between the speakers where the conversation allows. Two strong clips beat twelve that include padding.
- A clip is one complete thought: it opens on a clean sentence and ends on a finished one. 30 to 90 seconds.
- Placement by platform (founder, 2026-12-16):
  - YouTube Shorts and X: anything lucid and compelling, adjacent topics (AI, science) welcome when framed through lucidity.
  - Instagram: on-wedge only, curated more tightly. Episode 1 used 6 of 12.
- Vertical edits in Riverside with Riverside captions **off** and **no hook overlay**. Hand cuts only, by the light touch of section 2. Export at 1080×1920 without captions or hook.
- The hook is burned locally at finishing (section 4), never placed as a Riverside overlay. Episode 1's overlays sat at y 30 to 306, above the Instagram feed crop, so viewers saw the hook only in full screen.

### 4. Finishing (scripts in `operations/automation/video/`)

Rebuilt 2026-12-27 as one tool, `dc.py`, driven by one job file per episode. Run `dc.py setup` before the recording day, not on it.

1. `dc.py cards`: the opening sting with the guest's first name, the end card, the vertical end frame.
2. `dc.py clip`: the skin look on the host's face only, nothing on a guest's face (founder, 2026-12-29; `guest_smooth` stays 0), captions, hook, loudness, and the measured part of the QC, in one run. No new look is applied without the A/B/C comparison in the QC file.
3. `dc.py episode`: the same for the full episode, with the guest untouched, plus podcast audio at -16 LUFS.
4. `dc.py frames`, then `dc.py cover`: choose by eye from the ranked sheet (smile, relaxed brows, level eyes, square to camera). Never the same frame twice.
5. `dc.py thumb`: one main cover, and up to two test covers for YouTube's thumbnail test. Every cover shows both people, and a test cover is totally different from the main one in moment, layout and words; if none is, skip the test (founder, FC3, 2026-12-30). The main cover is the default and has to stand by itself, because search, the TV app and the channel page show only that one.
6. `listen.py` on the finished episode and every clip, against its captions. Each place it lists is checked by ear or fixed before the founder sees the file. He caught a clipped "blankets" on 2026-12-28: "you can't make those types of issues."
7. Look at every sheet in `qc/` and listen to the joins. The tool measures; it does not see or hear. Record each pass in the episode record.

Machine notes, learned the hard way:
- Processes started in the background die when a session turn ends. Run long renders inside one turn; `dc.py episode` works in one-minute pieces and picks up where it stopped, so run the same command again. Allow about the length of the episode.
- Before `dc.py episode`, run it with three or four times named (`dc.py episode JOB.json 4:10 31:00`): the guest alone, both on screen, the warmest light. Open the sheets, guest included. Episode 2 spent a full render on a look that had landed on the guest.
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

### 5a. The guest's permission (a gate, not a courtesy)

1. After T1, the guest gets a private review: the full episode, every clip with its caption and cover, and what we plan to point people to. Claude prepares it; the founder sends it.
   - **One Drive folder per guest**, holding the clips and covers (720p, under 7 MB each) and one document with the captions and the episode link. The founder turns on link sharing, because it is blocked from here.
   - **The full episode** is too large for that route. It goes to YouTube as **unlisted**, which only someone with the link can open. T1 asks the founder's go for this one upload. It is never used as the release: the approved episode is uploaded fresh, and the founder deletes the unlisted copy.
2. The guest answers yes, or names changes. What they want out comes out, without argument. A changed clip goes back to them.
3. Claude looks for the reply in the founder's mailbox each day until it comes. If the guest answers somewhere else, the founder says so in the thread. Their written yes covers the exact files and captions they saw, and is logged in the guest's record and as `guest.approved` in the job file, with its date. A later change to either needs a fresh yes.
4. **Until that yes is logged, nothing is scheduled, uploaded as public, or teased,** including clips of the founder alone from that conversation. Silence is not a yes. Nudge once after five days and once after ten, then ask the founder.
5. If a guest changes their mind after release, tell the founder the same day and stop everything still scheduled.

### 5b. The catalogue: one form for every episode (2026-12-29)

A stranger finds an episode by the guest's name or by its question. Someone who liked one finds the next by the series name and the number. So these never vary:

| Where | Form |
|---|---|
| Cover | DREAM COHERENCE CONVERSATIONS · NN, then the title in five words or fewer |
| YouTube title | Title \| Guest Name \| Dream Coherence Conversations. No number here: it costs room and nobody searches it |
| Podcast title | Title, with Guest Name. The show's name stays out, because the app prints it beside every episode. Season 1, episode NN, in their own fields |
| First two lines of the description | Who the guest is and what they have done, with the full name and the plain words people search (lucid dreaming, consciousness). These lines show in search results |
| Then | The question of the episode, the guest's own link, chapters in the speakers' words, the last conversation's link, the series line, three hashtags |
| Series line | Dream Coherence Conversations, episode NN. |
| Tags | Guest's name, dream coherence, dream coherence conversations, then five to eight subjects actually discussed |
| Playlist | "Dream Coherence Conversations", set as a podcast in YouTube Studio with square art. Full episodes only, never clips |
| Clip | Each Short's related video is set to its full episode in Studio |
| File names | `dcc-epNN-full`, `dcc-epNN-clip-NN`. The corrected SRT goes up with the video |

### 6. Scheduling and publication

`operations/automation/plan.py` applies everything in this section and writes both the sheet the founder approves and the exact Riverside calls. Do not place posts by hand. Each file and its words need a passing `ship.py` record first (`PUBLICATION_QC.md`, last section). For a conversation, run it with `--release`: the full episode takes 11:30, its X announcement is on the sheet, the clips start at 1:30, and all of it is refused until the guest's yes is logged.

**Rhythm since 2026-12-31 (founder, times by Claude, TM2):** the full episode goes up on the weekend, Sunday late morning, with its X post right after. Then two clips a day for three days, Monday to Wednesday. The first goes to X at 9:00 AM and to Shorts and Reels at 12:00 PM, the second to X at 11:00 AM and to Shorts and Reels at 6:00 PM. Put the strongest clip first, and give an evening hour to a clip that speaks of tonight or tomorrow. `plan.py --release --daily` writes it. The window, the slots and the two-a-day spread below apply to everything else, and come back for clips if the trial fails.

Cadence (founder rulings 2026-12-19):
- **Window:** every post goes out between 11:30 AM and 3:30 PM US Eastern (UTC-5). Riverside posts up to five minutes late, so the last slot is 3:25 PM.
- **One clip per slot**, with all of that clip's platforms in the same slot, so two clips never compete.
- **Alternate voices:** host, guest, host, guest.
- **At most three clips a day** (11:30, 1:30, 3:25), and one Instagram Reel a day.
- **Holidays:** keep posting clear of major holidays (episode 1 was pulled forward to finish before Christmas).
- Default weekly spread for a full set of 12 clips across the six days after the full release: two a day (11:30 and 2:30), with Reels on alternate days. Adjust to finish before the next episode's release.

Release day:
1. Full episode on YouTube in the window. Confirm status COMPLETED before anything else (a 7.5 GB upload went live 5 to 10 minutes after its slot).
2. X announcement right after it is live.
3. First clip the same day, at least two hours later.

Mechanics (Riverside MCP):
- `social_upload_create` with `sessionId` (uploaded final) and `thumbnailMediaId` (cover) for YouTube and Instagram. X takes no thumbnail.
- `social_update_upload` changes a scheduled post in place: `scheduledAt` to move it, `publishNow` to post it at once, `xData.text` or `instagramData.caption` to change copy. It keeps the cover. Use it rather than cancelling and re-creating.
- It can swap the video of a post made from an edit: send the new edit's id as `clipId` once its export has finished. A small change to a finished hour (a name on the closing card) needs no new upload: clone the edit, lay the changed seconds over it with `editing_insert_overlay`, set it to full size with `modify_scale` (it goes in at 90% and the card visibly shrinks), export, look at the join on the rendered file, swap.
- It cannot swap the video of a `sessionId` post. To replace a file: upload the new final as a recording, create the post again with the same copy, time, and cover, confirm it reads SCHEDULED, then cancel the old upload.
- `social_list_uploads` with the studio and production ids finds every post; read the `editable` and `cancellable` flags, not the status.
- A live post cannot be edited or deleted through Riverside. The founder deletes it on the platform.
- **Collab with the guest.** Riverside cannot send the invites, so the founder adds them by hand. Instagram: in the phone app, on each Reel the guest speaks in, Edit > Tag people > Invite collaborators. It can be done after the Reel is up, and the guest has to accept. YouTube: on the full episode, in Studio. A Collab is better than the guest uploading a copy, because a copy splits the views.
- Log every upload id in the episode's `SCHEDULE_LOG.md` in project files, and keep the public preview page in step.

### 7. After release (the next day)

- YouTube Studio (Riverside cannot do these): upload the corrected SRT, add to the "Dream Coherence Conversations" playlist, end screen to the previous episode, tags. **Thumbnail experiment** (founder, 2026-12-29: "let's start doing this"): add the other two covers under the title at upload and leave the test alone for at least seven days. Full episodes only, on a computer.
- Podcast: create the episode on the Riverside podcast (feed `f0b9e91d...`), -16 LUFS audio, same title and description. After the first episode, connect Spotify and Apple through `hosting_connect_platform`.
- Guest kit: Drive folder with the full episode link, 720p clips, covers, the show notes, and the raw files if the guest asked for them. The founder shares the link (link-sharing from here is blocked).
- Pull first-week numbers per clip (`social_list_uploads` with `includeViews`) into the episode record, so clip choice and copy learn from results.

## Lessons from episode 1 (what cost rounds)

| Cost | Cause | Rule now |
|---|---|---|
| Six rounds on captions | Drafts written in Claude's register, away from the transcript | Section 5: start from the speaker's own sentence |
| A rejected look | De-shine darkened highlights | Shine eased into skin colour; A/B/C before any new look |
| Re-uploads of the full episode | Look changed after render | Approve the look on a 20-second sample first |
| Seven minutes of dead air | Smart filler mode | No automatic filler removal (section 2) |
| The guest felt it was over-cut | 351 filler cuts and more by hand | The light touch (section 2) |
| Posts rescheduled three times | Cadence and window not yet ruled | Section 6 is now the standing cadence |
| Wrong tags on solo clips | Guest tag applied to every clip | Tag the guest only on clips where the guest speaks |
| Episode 2: the first review copy had the skin look on the guest's face for an hour | The look guessed who was on screen, and a warm lamp fooled it. Nobody compared the guest's face before and after | The edit writes whose shot each one is (`SOURCE.host`), and the look obeys it. View four guest frames before and after, every time |
| Hooks cut off in the feed; seven clips re-rendered and re-scheduled | Hook overlay placed at the top of the 9:16 frame, outside the 4:5 feed crop | Hook burned at y 300 to 330, checked in the crops (section 4) |

When the founder corrects anything, the correction goes into this file or `PUBLICATION_QC.md` in the same session, with the ruling in `DECISION_LOG.md`.
