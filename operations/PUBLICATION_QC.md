# Publication QC: the triple check

Status: standard operating procedure (founder ruling, 2026-12-17).
Tier: Living (`operations/`).
Applies to: every video, clip, cover, thumbnail, caption file, and post before it is shown to the founder or published.

## The ruling

> "This should be standard operating procedure that there is a triple check to determine every aspect: sound, lighting, additional elements (transcripts / titles / etc) are all perfectly situated and embedded and fitting our goal of world class publication." (founder, 2026-12-17)

Earlier standing rules this procedure carries (founder, 2026-12-16):

- Nothing is shown or published until it passes QC.
- On-screen text is subtle and clear, white with no background box, never over a face, aligned to the whole frame.
- No name labels or clock on screen.
- Skin cleanup and lighting are dialed without distortion.
- Cut buffers, false starts, and removable phrases.

## How the three passes work

Each piece passes three separate checks. Each check is done on the rendered export, never on the editor preview. A failure at any pass sends the piece back to the edit, and all three passes run again on the new export.

### Pass 1: Sound

- [ ] Integrated loudness within 1 LU of the target: -14 LUFS for YouTube, Shorts, Reels and X; -16 LUFS for the podcast feed.
- [ ] True peak below -1 dBTP.
- [ ] Sample rate is 48 kHz.
- [ ] Listen to the first 10 seconds, the last 10 seconds, and every cut join in a clip (in long form, a sample of at least 10 joins). Check for clipped consonants, double words, and breaths cut mid-way.
- [ ] Read the clip's transcript word by word before export. Run the editor's filler removal in Cut mode (never a mode that swaps cuts for mutes), then cut by hand what it missed: leftover ums, stutters, false starts, and phrases that add nothing to the sentence.
- [ ] No ums, stutters, or false starts left that can be removed cleanly. Where a filler overlaps the other speaker, leave it in rather than cut into their voice.
- [ ] Wind and room noise are reduced only up to the point before the voice changes. There is no music unless the founder rules otherwise.

### Pass 2: Picture

- [ ] Resolution matches the master: 1080×1920 for vertical, 1920×1080 or 3840×2160 for long form. The frame count matches the source edit.
- [ ] Color and light: neutral skin, true surfaces, measured contrast. Check against the source at the same frame.
- [ ] Skin cleanup is checked at face crop, before and after. It should be visibly cleaner, with beard, eyes, glasses, hair, and background untouched. Nothing waxy.
- [ ] No name labels, timestamps, clock, watermark, or editor overlay anywhere.
- [ ] Stills at the first frame, the middle, the last frame, and every segment join.
- [ ] Long form only: the title sting and the end card both render.

### Pass 3: Words and placement

- [ ] Captions follow the edited voice word for word. Read the whole caption track against the audio, including the line-by-line text exported from the editor.
- [ ] Captions fix capitals at each sentence start, proper names, and terms of art. They carry no stray punctuation and no mid-sentence capitals.
- [ ] Every clip opens on a clean sentence. It never starts mid-thought or on a fragment like "where I came to was".
- [ ] Every clip ends on a finished sentence.
- [ ] Vertical safe zone: all on-screen text sits inside the band clear of platform interface.
  - Top: hooks start below the status bar, at about 40 px of 1920.
  - Bottom: no text below 1500 px of 1920, where the caption, username and buttons sit on Instagram and YouTube.
  - Right: captions stay left of 940 px of 1080, the icon column.
- [ ] No text over a face. Check a still every 5 seconds through the clip.
- [ ] Titles, descriptions, and hooks match the clip's actual words. They make no claim the clip does not support.
- [ ] Copy passes `tools/dc_lint.py`: no em dashes, no killed phrases, and the lexicon is respected. Public copy says "live the dream awake" and "lucid"; it does not say "waking up" or "awakening".
- [ ] Facts that someone says on camera and that the copy repeats are checked. Example: a page count, a quote's attribution, a date.

## Visual standard for video touch points

This section is drawn from the Visual Canon studio manual (16 December 2026, `assets/visual-canon/`). The manual is a studio synthesis, not canon; the lines below are what the episode work adopts from it.

| Touch point | Standard |
|---|---|
| Hook (first seconds of a clip) | Fraunces Italic, Moon `#F0EFE8` with a thin Night outline, centered, one or two lines. Shown during the opening, then cleared. |
| Captions | Set by hand, not by the editor's auto style: corrected text, sentence capitals, typographic quotes and apostrophes. EB Garamond SemiBold 60 px on a 1080×1920 frame, white, with a soft Night `#0A0E1A` halo (2.6 px outline, lightly blurred) and a soft shadow, no box. The halo keeps the words readable over patterned clothing without a background. Two lines at most, wrapped by measured width (790 px max), breaking after punctuation where it can and never leaving a small word at a line end. Bottom line sits at about y 1474, above the 1500 px line and below the chins. Burned in at render from a checked subtitle file. |
| Sting and end card | Night field, the mark from `assets/DC_mark_master.svg` in Soft Gold `#D8B978`, and an Inter label in tracked capitals. |
| Mark | Always the master path. The metallic spiral image (`assets/visual-canon/DC_avatar_metallic.png`) is the avatar treatment only. Never trace it, rotate it, add glow, or put a wordmark inside it. |
| Vertical cover (Reel cover, Short thumbnail) | 1080×1920. The speaker still fills the top, fading into a Night field from y 1170. Below it: a tracked Inter label in Soft Gold reading DREAM COHERENCE CONVERSATIONS, and the clip title in Fraunces Italic Moon, three to five words. No mark: at feed size it reads as a dot. All text sits inside the centre 1080×1350, so the 4:5 and 3:4 grid crops keep it. |
| Long-form thumbnail | 1280×720. Both speakers, faces clear. A Night gradient across the lower third, a tracked label with the episode number, and the title in Fraunces Italic Moon in five words or fewer. |
| Photography | Real light, real texture, neutral skin. No synthetic bloom, galaxies, neon, mandalas, or luxury signals. |

Library rule: covers keep one grid, one palette, and one type system, so the profile reads as a single body of work. Each piece is made distinct by its own frame and its own title.

## Record

Each published piece gets a line in the episode's production record. The line holds:

- the export id;
- the date of each pass;
- what failed and was fixed;
- the approval;
- the publication date, kept separate from the approval.

Approval, publication, and results are recorded as separate statuses.
