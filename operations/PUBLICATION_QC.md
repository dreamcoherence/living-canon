# Publication QC: the triple check

Status: standard operating procedure (founder ruling, 2026-12-17).
Tier: Living (`operations/`).
Applies to: every video, clip, cover, thumbnail, caption file, and post before it is shown to the founder or published.

## The ruling

> "This should be standard operating procedure that there is a triple check to determine every aspect: sound, lighting, additional elements (transcripts / titles / etc) are all perfectly situated and embedded and fitting our goal of world class publication." (founder, 2026-12-17)

**One record for every piece (since 2026-12-31).** Before the founder sees anything, `operations/automation/ship.py` asks each standing ruling in `operations/automation/rules.json` about it, and refuses until all are answered and met. The same record is checked again before publishing. See the last section.

Earlier standing rules this procedure carries (founder, 2026-12-16):

- Nothing is shown or published until it passes QC.
- On-screen text is subtle and clear, white with no background box, never over a face, aligned to the whole frame.
- No name labels or clock on screen.
- Skin cleanup and lighting are dialed without distortion.
- Cut buffers, false starts, and removable phrases.

## How the three passes work

Since 2026-12-27 `dc.py` measures loudness, peak, sample rate, size, frame count, caption width, and text over a face on every render, and refuses to pass a file that fails. It also lists silences, frozen or black picture, and suspect captions to look at. Everything else below still needs eyes and ears.

Each piece passes three separate checks. Each check is done on the rendered export, never on the editor preview. A failure at any pass sends the piece back to the edit, and all three passes run again on the new export.

### Pass 1: Sound

- [ ] Integrated loudness within 1 LU of the target: -14 LUFS for YouTube, Shorts, Reels and X; -16 LUFS for the podcast feed.
- [ ] True peak below -1 dBTP.
- [ ] Sample rate is 48 kHz.
- [ ] Listen to the first 10 seconds, the last 10 seconds, and every cut join in a clip (in long form, a sample of at least 10 joins). Check for clipped consonants, double words, and breaths cut mid-way.
- [ ] Read the transcript word by word before export. Cut by hand, by the light touch of `EPISODE_RUNBOOK.md` section 2 (founder, 2026-12-29): blunders, repeats and fluff go, the natural flow stays. No automatic filler removal.
- [ ] A clip may be a little tighter than the episode, since it has less time. Even there an um that carries a thought stays, and nobody's voice is cut into.
- [ ] Wind and room noise are reduced only up to the point before the voice changes. There is no music unless the founder rules otherwise.

### Pass 2: Picture

- [ ] Resolution matches the master: 1080×1920 for vertical, 1920×1080 or 3840×2160 for long form. The frame count matches the source edit.
- [ ] Color and light: neutral skin, true surfaces, measured contrast. Check against the source at the same frame.
- [ ] Skin cleanup is checked at face crop, before and after. It should be visibly cleaner, with beard, eyes, glasses, hair, and background untouched. Nothing waxy.
- [ ] No name labels in the middle of a piece, timestamps, clock, editor overlay, or another tool's watermark. Our own name is different: a quiet @dreamcoherence or dreamcoherence.com belongs at the opening and at the end (founder, 2026-12-31).
- [ ] Stills at the first frame, the middle, the last frame, and every segment join. For the joins, open `qc/<id>-joins.jpg`, or run `dc.py joins FILE.mp4` on a film cut elsewhere. Look across each pair for light, colour, size of the figure and direction of movement.
- [ ] Read the `not checked` lines. Each one is done by eye or ear, or named to the founder. It is never reported as passed.
- [ ] Long form: the title sting and the end card both render. Everything shorter: Dream Coherence can be read at the opening and at the end. A name at the head of a credits list is not enough.

### Pass 3: Words and placement

- [ ] Captions follow the edited voice word for word. Read the whole caption track against the audio, including the line-by-line text exported from the editor.
- [ ] Captions fix capitals at each sentence start, proper names, and terms of art. They carry no stray punctuation and no mid-sentence capitals.
- [ ] Every clip opens on a clean sentence. It never starts mid-thought or on a fragment like "where I came to was".
- [ ] Every clip ends on a finished sentence.
- [ ] Vertical safe zone: all on-screen text sits inside the band clear of platform interface.
  - Top: hooks sit inside the Instagram 4:5 feed crop (y 285 to 1635 of 1920) and the 3:4 grid crop (y 240 to 1680). Hook top at y 330 for one line, y 300 for two. Nothing that must be read sits above y 300. (Founder, 2026-12-20: "the hooks are important"; the episode 1 hooks at y 40 were visible only in full screen.)
  - Hooks clear every face: check the face box over the hook's seconds. A hook may cross hair, never the forehead or eyes.
  - Bottom: no text below 1500 px of 1920, where the caption, username and buttons sit on Instagram and YouTube.
  - Right: captions stay left of 940 px of 1080, the icon column.
- [ ] No text over a face. Check a still every 5 seconds through the clip.
- [ ] Crop check: the `qc/` sheet for every clip. The hook reads whole in the 4:5 and 3:4 panels.
- [ ] Titles, descriptions, and hooks match the clip's actual words. They make no claim the clip does not support.
- [ ] Copy passes `tools/dc_lint.py`: no em dashes, no killed phrases, and the lexicon is respected. Public copy says "live the dream awake" and "lucid"; it does not say "waking up" or "awakening".
- [ ] Facts that someone says on camera and that the copy repeats are checked. Example: a page count, a quote's attribution, a date.

### After the three passes: the last look

A file can pass every measurement above and still look machine-made. Before the founder sees it, it goes through `operations/THE_HUMAN_HAND.md` section 5. (Founder, 2026-12-27.)

## Visual standard for video touch points

This section is drawn from the Visual Canon studio manual (16 December 2026, `assets/visual-canon/`). The manual is a studio synthesis, not canon; the lines below are what the episode work adopts from it.

| Touch point | Standard |
|---|---|
| Hook (first seconds of a clip) | Fraunces Italic, Moon `#F0EFE8` with a thin Night outline, centered, one line where it fits within 1000 px, else two. Top at y 330 (one line) or 300 (two). Burned at finishing by `dc.py`, never a Riverside overlay. Shown during the opening, then cleared. |
| Captions | Set by hand, not by the editor's auto style: corrected text, sentence capitals, typographic quotes and apostrophes. EB Garamond SemiBold 60 px on a 1080×1920 frame, white, with a soft Night `#0A0E1A` halo (2.6 px outline, lightly blurred) and a soft shadow, no box. The halo keeps the words readable over patterned clothing without a background. Two lines at most, wrapped by measured width (790 px max), breaking after punctuation where it can and never leaving a small word at a line end. Bottom line sits at about y 1474, above the 1500 px line and below the chins. Burned in at render from a checked subtitle file. |
| Sting and end card | Night field, the mark from `assets/DC_mark_master.svg` in Soft Gold `#D8B978`, and an Inter label in tracked capitals. |
| Mark | Always the master path. The metallic spiral image (`assets/visual-canon/DC_avatar_metallic.png`) is the avatar treatment only. Never trace it, rotate it, add glow, or put a wordmark inside it. |
| Vertical cover (Reel cover, Short thumbnail) | 1080×1920. The speaker still fills the top, fading into a Night field from y 1170. Below it: a tracked Inter label in Soft Gold reading DREAM COHERENCE CONVERSATIONS, and the clip title in Fraunces Italic Moon, three to five words. No mark: at feed size it reads as a dot. All text sits inside the centre 1080×1350, so the 4:5 and 3:4 grid crops keep it. |
| Long-form thumbnail | 1280×720. Both speakers, faces clear. A Night gradient across the lower third, a tracked label with the episode number, and the title in Fraunces Italic Moon in five words or fewer. |
| Photography | Real light, real texture, neutral skin. No synthetic bloom, galaxies, neon, mandalas, or luxury signals. |

Library rule: covers keep one grid, one palette, and one type system, so the profile reads as a single body of work. Each piece is made distinct by its own frame and its own title.

## Faces: skin, light, and cover frames (founder rulings, 2026-12-17)

- "No fakery no distortion": both speakers must look their best and still look like themselves.
- The founder's standard for his own skin is "clear, non-shiny, blemish-free, luminous tan skin, with nothing unnatural." The approved treatment is C+ (episode 1), refined on 2026-12-29 as `bronze`: warmer, with lenses, eyes and lips untouched. A guest's face is never treated (founder, 2026-12-29). C+ is frequency separation that evens tone and eases shine into the skin's own colour. Its parameters are in `operations/automation/video/README.md`.
- Rejected: a de-shine that darkens highlights (it reads grey). Any look a viewer could notice as a filter is also out.
- Before any change to skin treatment, show a three-way still comparison (A/B/C) at face crop, plus a 20-second sample. Do not process a whole episode on an unapproved look.
- Cover and thumbnail frames: a relaxed smile, relaxed brows (no forehead lines or raised-brow veins), both eyes open, level, and looking at the lens or close to it, and the head roughly square to camera.
  - Score candidate frames with face blendshapes, then choose by eye from the top five.
  - When a clip has no good frame, take one from the full episode near the clip's moment.
  - Never use the same frame on two covers.

## Post copy (founder rulings, 2026-12-17 and 2026-12-18)

The bar the founder chose: "Hold life like a bird: firmly enough to carry it, gently enough that it stays." It works because it has one concrete image, one turn, and something the reader can practise, all in under 80 characters.

- **One caption per clip, on every platform.** X adds the episode link, which counts as 23 characters, so keep the caption at 125 characters or less. Instagram adds two hashtags. The YouTube Short title is separate, and Matthew's Short titles end with " · Matthew Pirkowski".
- **Content only.** No promos or links in clip copy: no Seven Nights, no "link in bio", no "watch the full conversation", and no credit or series tag lines. One simple invitation to follow @dreamcoherence is welcome where it fits, never forced (founder, 2026-12-31). The series line appears once, in the full-episode description.
- **Stand-alone transmission.** The line must land for someone who never plays the clip, and still point at what the clip says. Start from the speaker's own words in the clip (the transcript), then compress. Don't summarize the clip, and don't overfit to it.
- **Cut every word that only pads.** Rejected patterns:
  - abstraction and fluff ("the art is", "always", "from there");
  - forced slang ("gonna wanna");
  - disjointed two-idea lines;
  - credit lines bolted on at the end;
  - a question that only gestures ("what does that ask of us");
  - premises the episode argues against (calling AI "minds" when the episode's point is that AI inverts natural intelligence).
- **Process that worked.**
  1. Show five distinct options per line, with one marked as the pick and an honest confidence level.
  2. When the founder writes his own rough line, keep his words and tighten them. Don't replace them.
  3. Re-read the clip transcript before each new round. Rounds made without it were the ones rejected.
- **Guest tag (founder, 2026-12-18; narrowed 2026-12-19).** Every post of a clip in which the guest speaks carries the guest's handle. On X: line, blank line, "with @Handle", link. On Instagram: line, blank line, "with @handle", blank line, hashtags. Clips of the host alone carry no tag ("for the posts of just me you don't have to tag pirkowski", founder, 2026-12-19). This is the one exception to the no-credit-lines rule.
- **Announcement posts** for a full episode may carry the link and tag the guest's handle (Matthew: `@MattPirkowski` on X). The line still follows the bar above.
- **Manifestation language (NG1 to NG7, 2026-12-19).** "Manifest" is allowed in its full sense, and Goddard's lines are allowed when quoted and credited to him (`strategy/CONTENT_ENGINE.md` section 1, rule 6; `canon/RIGOR_MAP.md` entry 12). Check every such line for a guarantee, blame for suffering, or physics as proof, and cut any of the three. `dc_lint` only warns on "manifest", so this check is the gate.
- Shaped lines are drafts until the founder keeps them (`strategy/CONTENT_ENGINE.md`).

## Publishing mechanics (Riverside, as of 2026-12-19)

- **Window (founder, 2026-12-19):** every post goes out between 11:30 AM and 3:30 PM US Eastern ("7pm is too late"). Riverside posts up to five minutes after the set time, so the last slot is 3:25 PM. **Conversation clips moved, founder, 2026-12-31** ("make the clips to follow public monday through wednesday, assimilate them into the best timeline according to that window"): two clips a day for three days, Monday to Wednesday. The first goes to X at 9:00 AM and to Shorts and Reels at 12:00 PM, the second to X at 11:00 AM and to Shorts and Reels at 6:00 PM. This is the one case with two Reels in a day. A trial, read after two weeks (RW2 and TM2 in `DECISION_LOG.md`). Everything else keeps the window.
- **Cadence (founder, 2026-12-19):** one clip per slot with all of its platforms together; host and guest alternate; each clip gets its own space ("doesn't conflate one with another"); one Instagram Reel a day; nothing over major holidays. The full order of operations is `operations/EPISODE_RUNBOOK.md`.
- To move, publish early, or re-word a scheduled post, change it in place with `social_update_upload`; it keeps the cover. Riverside cannot send Instagram Collab invites.

- **Guest permission first (founder, 2026-12-27).** Nothing from a conversation is scheduled or posted until the guest's written yes to those exact files and captions is logged (`operations/EPISODE_RUNBOOK.md` section 5a).
- Show a final summary before every post: platform, account handle, exact copy, privacy, and time. Get the founder's explicit go. A post that has gone out cannot be edited or deleted through Riverside; the founder deletes on the platform.
- Riverside does these:
  - X takes caption-only posts, image posts, and video posts.
  - YouTube takes a custom thumbnail (JPEG or PNG, 2 MB or less).
  - Large finished files go in as recording uploads, up to 10 GB, sent in parallel parts.
- Riverside does not do these, so they happen in YouTube Studio: captions (SRT), playlists, end screens, category, and tags.
- A scheduled 7.5 GB YouTube upload went live about 5 to 10 minutes after its slot. Confirm status shows COMPLETED before announcing.
- Post only to @dreamcoherence. The founder's personal Instagram is connected too and is never a target.

## Record

Each published piece gets a line in the episode's production record. The line holds:

- the export id;
- the date of each pass;
- what failed and was fixed;
- the approval;
- the publication date, kept separate from the approval.

Approval, publication, and results are recorded as separate statuses.

## The record every piece carries

Why it exists: on 2026-12-30 a film was made with its own scripts and handed straight to posting. It went past `dc.py` and `plan.py`, so nobody was asked whether it carried our name at the opening, and it did not. The rule about the mark was written down in one file. A rule in a file is not a check.

1. `python3 operations/automation/ship.py new film studio/<piece>/ship.json <finished file>` writes one question for each ruling that applies, and makes a sheet of the first and last seconds. Kinds: film, episode, carousel, page, letter, document, talk, post. A day's text posts for X share one record: one file, and one entry in `copy` for each post (2026-12-31).
2. For each question set `met` to true or false and write what you saw, with the time, slide or line. Put the title, the caption and any other public words in `copy`. If a ruling is not met, fix the piece. Only his own words excuse it (`his_ok`).
3. `ship.py check <ship.json>` before he sees it. It remembers the exact files and words he is shown.
4. After his go, put his words and the date in `go`, and run `ship.py check <ship.json> --ship` immediately before publishing or scheduling. If a file or a caption changed since he saw it, it stops.
5. Whoever publishes asks for that pass, also when another thread hands the piece over. `plan.py` will not build a clean sheet without it.
6. When he corrects something that will come up again, change `rules.json` the same day, with his words and the file the rule lives in. The next piece of any kind is then asked about it. A note about one piece goes in the taste record only.

Its limit: the record proves that someone answered, not that they saw well. The eye and the ear still decide.
