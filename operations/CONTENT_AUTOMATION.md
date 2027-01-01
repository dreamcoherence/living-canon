# Content Automation

**Living tier. Version 1.0, 2026-12-15. How the posting system runs off the curated canon, what is automated, what stays human, and what X's rules allow. Sits under `strategy/CHANNEL_PLAYBOOKS.md` section 6.**

## As operated, 2026-12-27

- **One route in.** Anything the founder drops in goes through `.claude/commands/produce.md` (`/produce`): it names the lane, the steps, and the single approval. A daily check looks for new Riverside recordings, so an upload is the only signal needed. `operations/automation/plan.py` builds every posting sheet.
- **Buffer is not connected.** Riverside schedules YouTube, X and Instagram Reels. TikTok is out (founder, 2026-12-30). It cannot post Instagram carousels, and X thread replies take video only.
- **X has Premium+** (checked 2026-12-27): long posts and video up to 10 minutes.
- **Nothing auto-posts.** G5 allows approved bank lines on X without per-post approval, but the founder rejected canon lines and tightened quotes as X insights on 2026-12-18. The pool stays off unless he reopens it, and every post needs his go (`operations/PUBLICATION_QC.md`).
- **The recording day moves.** The run stays on Thursday and uses whatever has been recorded.
- **Dreamt and Excavations** never enter the bank or any automated pool (`strategy/CONTENT_ENGINE.md` section 1).
- **Volumes** are in `strategy/CHANNEL_PLAYBOOKS.md` section 6. Before writing copy, the run reads `operations/CRAFT_AND_CALIBRATION.md`.

Where the sections below differ, this block wins.

## Replies on X, checked again 2026-12-31

- **Written approval.** X's developer guidelines dropped the approval requirement for apps that post AI replies on 17 November 2026. The Help Center page still asks for it. The two disagree (moderate: read in secondhand reports and a stored copy of the change).
- **It does not open the door to strangers.** Automated replies still go only to people who engaged first. Since 23 February 2026 the self-serve API refuses a reply unless the author mentioned or quoted the account. Only Enterprise is exempt, from $50,000 a month. Scripting the website risks permanent suspension.
- **So the rule stands:** Claude and Grok find and draft, the founder posts. X staff are reported to call that a writing aid, and to ask that replies to people who have not engaged be written by the person. X's code is also reported to hold a label for machine-made text that can limit an account. A draft is a start, and he changes it before he sends it (moderate to low; vendor reports of staff posts).

## The strongest counterargument

The founder asked for Claude to reply on X for him. X's automation rules (help.x.com, checked 2026-12-15) say that **AI reply bots require X's prior written approval**, that replies triggered by keyword searches are not permitted, and that automated replies go only to people who asked for contact first, one per interaction, with an opt-out. An unapproved reply bot risks the account, and replies are the one place the founder's real presence builds the relationship that grows X. So: **Claude drafts replies; the founder posts them.** (High confidence on the rule text; X can change it.)

## What X allows, checked 2026-12-15

| Action | Allowed automatically? |
|---|---|
| Scheduled original posts | Yes, if not duplicative or spammy, and not about trending topics |
| Automated reposts and quote posts | Yes, if not bulk or aggressive (not used here) |
| Automated replies to mentions | Only to people who asked for contact, one per interaction, with opt-out. AI-generated replies need X's written approval. **Not used.** |
| Replies from keyword search | No |
| Automated likes | No |
| Bulk follow or unfollow | No |

## The three parts

### 1. The content bank

`content/bank/bank.jsonl`, schema in `content/bank/README.md`. Seeded 2026-12-15 with the ten Locked recognitions. After each recording, Claude extracts the founder's quotable lines verbatim with timestamps as `candidate`; the weekly approval pass promotes them. The tool `operations/automation/bank.py` validates (schema, Seed Law, lint), picks the week's lines per channel (no reuse within 60 days, founder lines before the canon reserve), and marks what posted.

### 2. The weekly queue (scheduled, Thursday)

A scheduled task wakes the working Claude session every Thursday at 9:41 AM Guayaquil time, the morning after the Wednesday conversation. It:

1. reads the newest Riverside transcripts through the Riverside connector: the conversation and the week's transmissions (`strategy/CHANNEL_PLAYBOOKS.md` section 6);
2. ranks 3 to 10 conversation clips (the founder's range) against the rubric (`strategy/CHANNEL_GROWTH_ENGINE.md` section 5) and drafts hooks, captions, titles;
3. extracts candidate lines into the bank on a branch, and validates;
4. builds the week: X and Threads from `bank.py pick`, clips for Instagram and YouTube Shorts, plus carousels and the Sunday letter;
5. makes covers and thumbnails and runs every video through the triple check in `operations/PUBLICATION_QC.md`;
6. sends the founder one keep-or-cut list in the project thread (about 25 minutes);
7. after approval, renders in Riverside, loads Buffer at spaced times, marks bank items posted, and merges the bank update.

Every week (2026-12-27): the run gives each piece the last look before the list goes to the founder, and adds the week's readings and his reactions to `operations/THE_HUMAN_HAND.md` section 6.

Editorial steps (2026-12-17): the run also mines founder lines with timestamps and territory tags, balances the week across the seven territories, and refreshes the One Question deck, per `strategy/CONTENT_ENGINE.md` v2.0 section 9. It never writes new recognitions to fill a gap.

Channel gate (founder, 2026-12-16): the run queues the full episode for YouTube and Shorts for YouTube and X. Instagram is held until the week of 21 December, when the founder's solo posts have shaped the profile; the held Instagram cuts go into that week's queue.

Update (founder, 2026-12-17): Instagram is included for clips from episode 1 onward, curated on-wedge (`strategy/CHANNEL_PLAYBOOKS.md` section 6). The Instagram hold above no longer applies.

X posting runs through Buffer, so it needs no X API access and costs nothing beyond the Buffer channel (moderate confidence that Buffer's X integration covers text, images, and video; verify at setup).

### 3. The daily reply sheet (scheduled, once X API reads are set up)

Every morning, a fresh scheduled session:

1. reads the latest posts from a curated list of 50 to 100 accounts in the territory (consciousness, dreaming, contemplative practice, active inference, the guests), using X's API;
2. picks 8 to 12 posts worth a real reply: recent (under 2 hours where possible), substantive, and in the wedge. Prefer large threads that are still rising (about 50,000 impressions or more), and keep one or two places for aligned peers of any size;
3. drafts one reply for each in the founder's voice: specific to the post, no links, no self-promotion, lint-clean, to the standard in `operations/CRAFT_AND_CALIBRATION.md` section 4;
4. publishes them to a private page as cards, each with a one-tap link (`x.com/intent/post?in_reply_to=…&text=…`) that opens X with the reply filled in. The founder edits if needed and presses Post. Target: 15 minutes.

The target list starts as a proposal Claude builds from search and the guests, and the founder approves it once.

**Cost.** X API is pay-per-use: about $0.005 per post read (2026). A daily read of about 150 posts is about $0.75 a day, roughly $20 to $25 a month, inside the budget. Posting through Buffer costs no API fees.

## Never automated

Replies, likes, follows, DMs, reposts of others, and any line not in the bank.

## What needs the founder's hands

1. Connect Buffer (five channels) and the Buffer connector to Claude. Unblocks part 2.
2. For part 3: create an X developer account (console.x.com), add a small prepaid credit (about $10 to start), and create a read-only Bearer token.
3. Store the token in the project's cloud environment as a secret named `X_BEARER_TOKEN`, and add `api.x.com` to the environment's allowed domains. Claude never sees or handles the token value.
4. Approve the reply target list once.

## Sources

- X automation rules: help.x.com/en/rules-and-policies/x-automation (accessed 2026-12-15).
- X API pricing: postproxy.dev/blog/x-api-pricing-2026 (accessed 2026-12-15).

◯

## How X teaches the work (2026-12-31)

One loop, run by the thread that owns X. It starts when the first batch and the first numbers arrive.

1. **In.** Posts found for replies, and the founder's bookmarks. A bookmark is a sign of his taste as well as a post to answer.
2. **Sorted.** Each bookmark gets one use: a reply, a quote post, a seed for a film, talk or guest, or a note on why it works. The notes name the move (how it opens, what it risks, what it leaves open), never wording to copy.
3. **Out.** Replies by his hand, originals on his "go".
4. **Read.** His edits and passes at each sitting. Views, profile visits and follows on Thursdays, gathered by Claude. He is not asked to fetch numbers (founder, 2027-01-01).
5. **Changed.** Thursdays: the brief for the tool that finds posts, the list of accounts, and one thing to try next. What he keeps or rejects goes to `CRAFT_AND_CALIBRATION.md` section 7 the same day.
6. **Carried across.** A post that earns follows is offered as a clip, a carousel or a question for a guest. A film or episode that lands gives X its next originals.

No pattern is called a rule under about 30 pieces of its kind.
