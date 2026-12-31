# Finishing: one tool from export to checked file

Tier: Living. Rebuilt 2026-12-27 from the episode 1 scripts, which only ran in the container they were written in. The standard is `operations/PUBLICATION_QC.md`. The order of work is `.claude/commands/produce.md`, and `operations/EPISODE_RUNBOOK.md` for conversations.

```
python3 dc.py setup                    # once per container, a few seconds: packages, face models, fonts
python3 dc.py draft JOB.json 03        # rough cut in seconds, before any finishing, with a sheet of every join
python3 dc.py joins FILE.mp4           # the same sheet for any film, cut anywhere
python3 dc.py clip JOB.json            # every clip, or name ids: clip JOB.json 03 07
python3 dc.py episode JOB.json 4:10 31:00   # first: 20 seconds from each time named, finished exactly as the episode will be
python3 dc.py episode JOB.json         # full episode at -14 LUFS, podcast audio at -16
python3 listen.py takes RAW.mp4        # a raw video of him alone: numbered sentences, safe cut points, repeats, an SRT
python3 listen.py FILE.mp4 FILE.srt    # hears the finished file; lists every word that differs from the captions
python3 dc.py frames JOB.json 03       # eight ranked cover frames, skin already applied
python3 dc.py cover JOB.json 03 out/frames/03_2.png 120
python3 dc.py thumb JOB.json frame.png
python3 dc.py cards JOB.json           # opening sting, end card, vertical end frame
python3 ../plan.py JOB.json --start 2026-12-30
```

## The job file

One JSON file per episode or batch, kept in project files at `studio/<job>/job.json`. Paths are relative to it.

```json
{
  "name": "Conversations 02", "number": 2, "prefix": "dcc-ep02", "out": "out", "guest_first": "First",
  "host": "lenses",
  "guest": {"name": "First Last", "x": "@handle", "instagram": "@handle", "tiktok": "@handle", "approved": "2027-01-04"},
  "episode": {"src": "full.mp4", "title": "...", "thumb_title": "...", "description": "...", "announce": "one line for X"},
  "episode_url": "https://youtu.be/...",
  "clips": [
    {"id": "01", "speaker": "host", "src": "01.mp4", "srt": "01.srt",
     "title": "Hold it like a bird", "cover_title": "Hold it|like a bird", "hook": "Hold it like a bird", "hook_seconds": 5,
     "caption": "...", "tags": ["presence"], "platforms": ["YouTube", "X", "Instagram"]}
  ]
}
```

- `host`: how to find the founder's face. `lenses` looks for his yellow glasses. Use `only` when he is alone on screen, `left` or `right` for his half of a two-speaker layout when he is not wearing them, `none` to skip. Can be set per clip.
- `guest_smooth`: leave it at 0, the default. No guest's face is treated (founder, 2026-12-29).
- `cut`: instead of `src` and `srt`, a list of pieces to join: `{"src": "raw.mp4", "srt": "raw.srt", "from": 9.4, "to": 13.6}`. Captions follow the cut. A cut that would split a caption stops the run and names it.
  Add `"light": 0.07` to a piece shot against the light: it lifts the mid-tones and leaves black, white and colour balance alone.
  `"tight": true` frames a piece about 10% closer. Use it on every other piece of one long take, so a join reads as a change of shot.
  `"over": {"src": "dawn.mp4", "from": 39.6, "at": 2, "length": 3}` lays another real picture over his words, starting 2 seconds into the piece. Only where the words call for it, and never the same shot twice.
  Give each one a `"why"` (the words of his it serves) and a `"source"` (whose picture, where from, on what terms). `draft` names any that lack them, and any shot used twice.
- `voice`: true gives a phone recording the voice of the dark room films. Leave it off for Riverside conversations.
- `skin`: how much of C+ to apply, 1 by default. Use 0.5 for a phone video in daylight, where the full amount flattens the sun on his face.
- `hook_y`: where the hook starts, when his head fills the top of the frame. About 1190 puts it on the chest, above the captions.
- `guest.approved`: the date of the guest's written yes (runbook, section 5a). `plan.py` refuses every clip of a conversation without it, his own included.
- `captions_final`: true keeps the caption breaks exactly as written in the SRT.
- `episode.description`, `episode.announce`: the YouTube description and the line that opens the X announcement. `plan.py --release` needs both; it adds the guest's handle itself.
- `session`, `cover_media` (clips and `episode`): Riverside ids, filled in after upload, before the final `plan.py` run.

## Same day, from one raw video

1. `listen.py takes RAW.mp4`. A number in brackets is a pause in seconds. "Again in 7" means he said it better, or at least again, in sentence 7. TIGHT means the cut point is not in silence: listen before cutting there.
2. Copy the pieces he should keep into `cut`. In a slow, spoken passage keep the take whole, with its silences.
3. `dc.py draft`. Watch it through once and look at the joins sheet. Change the order, the pictures and the cuts here, where a change costs seconds.
4. `dc.py clip`, then `listen.py` on the result. Tested 2026-12-29 on one of his phone videos.

## What it does

- **One final encode.** Skin is worked on in parallel pieces at near-lossless quality. Captions, hook and loudness go into a single x264 CRF 17 file. A stopped run picks up where it left off.
- **Captions** are re-timed into whole sentences where they fit, two lines at most, 790 px wide, never broken after a small word. `terms.json` fixes known mishearings. They still need a read against the audio.
- **Hook** at y 330, or two lines at y 300, inside the Instagram crops.
- **Checks** (`qc/<id>.json`, a contact sheet, and a before-and-after face sheet). Fails on: loudness, peak, sample rate, size, frame count, picture out of step with the sound (read from movement at three points), caption width, text on a face. Asks for a look at: silence, black or frozen picture, fast captions, repeated words, sentence starts and endings. A cut job also gets `qc/<id>-joins.jpg`: the frame before and after every join. Checks that did not run are listed as `not checked`, and a PASS does not cover them. It cannot hear a clipped consonant or judge a smile.
- **Try the hardest moments before the long run.** Name three or four times: the guest alone, both on screen, the warmest light, the fastest movement. Look at `sample/qc/` for each. It took about a minute for one 20-second sample on four cores (2026-12-29), against an hour or more for an episode.
- **A full episode is encoded once, in one-minute pieces,** then joined without touching the picture again. Any stop costs at most the pieces in progress. Measured 2026-12-29 on four minutes of episode 1 with four cores: it takes about as long as the episode plays. `listen.py` takes about five minutes an hour.
- **When the picture switches to the other speaker** the look lets go on that frame, so it never lands on a guest.
- **Colour.** The file is tagged and encoded as bt709. Episode 1's files carried no tag, so some players may show its colours slightly differently from new clips.

Riverside exports only. Raw phone files can have a variable frame rate or HDR, and the tool refuses those.

## C+ (founder approved 2026-12-17: "c looks good")

In `look.py`: `even` 0.85, `shine` 0.85 with its knee at the 58th percentile, `glint` 0.6, `hf_keep` 0.72, `sigma` 24. Compared with episode 1's code on the same frames the output differs by 0.03 levels of 255 on average and runs about eight times faster on four cores.

- With `host: only` a different look runs (the dark room films, 2026-12-28): `tone` brings each shot near one skin colour, `clean` takes out spots and redness and keeps beard, pores and lines, and both fade out when he turns away or the sun hits the lens. It learns each shot afresh at the cuts. The founder chose C+ for conversations; that path is unchanged.
- With `host: only` the look stays inside the outline of his face. Without that, on the first outdoor phone videos (2026-12-27), it tinted the clouds beside him.
- The founder's face only. A guest is left alone in the full episode.
- **`bronze`, for conversations since episode 2** (founder, 2026-12-29: "clear and shine-free... like bronze and beautiful and natural no distortions no hiccups"; "nothing needs to be done to... any guests face"). C+ with lighter evening and more texture kept, held inside the outline of his face, a small warm shift, and his lenses, eyes and lips exactly as recorded. It follows his landmarks on every frame. Measured on clip 09, his skin is steadier from frame to frame than in the recording. Use `skin` 0.9.
- **`SOURCE.host`** beside a source file says whose shot it is: one line per shot, `first_frame all|left|right|none`. Write it from the edit. With it nothing is guessed, and a guest cannot be touched. Without it, a face counts as his only if his lenses are yellower than his own forehead.
- **Rejected 2026-12-17:** a highlight compressor. It read as grey. Shine eases into the surrounding skin colour and is never darkened.

Episode 1's original scripts, including the hook repair, are in git history before 2026-12-27.
