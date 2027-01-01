Take anything the founder drops in (a recording, a phone video, a voice note, a line, a link, an idea) and carry it to one finished package he can approve with a single "go". Input: $ARGUMENTS

If no input is named, find it: list Riverside recordings and compare them with `studio/intake.json` in project files. Anything not in that ledger is new. Work on all of it.

## 1. Know which lane it is

| What arrived | Lane | What comes out |
|---|---|---|
| Riverside recording with a guest | **Conversation.** `operations/EPISODE_RUNBOOK.md` | Full episode, podcast audio, 2 to 12 clips, thumbnail, guest kit |
| Founder alone on video (phone or studio), any length | **Transmission.** Steps 2 to 9 below | 1 to 3 vertical clips, bank lines |
| His answer to a deck question | **One Question.** Same steps, hook is the question as asked | 1 clip, bank lines |
| Voice note or seed walk | **Speech.** Transcribe, then `strategy/CHANNEL_PLAYBOOKS.md` section 3 | Bank lines; X insights, five options a line |
| A line he typed | **His line.** Keep his words, tighten only | Five options, one marked |
| An idea or theme, no words of his yet | **Seed.** Never write the insight for him | Two or three questions for the deck that would draw it out of him |
| Someone else's clip or post | **Clips of others.** Note the source, the speaker and the rights before touching the file. Follow `strategy/VOICES.md` | A sourced package, or a reason to pass |
| A dream-born creation, or a metaphysics question | **Dreamt** or **Excavations.** Their own files | Drafts for his keep. Never automated |
| A correction from him | **Rule.** It goes in the governing file the same day, and into `operations/automation/rules.json` if it will come up again, so the next piece is asked about it | The rule, and the piece fixed |

If it fits two lanes, take the one that uses more of his own voice. Say which lane you took in one line; do not ask.

## 2. Read it all
Read the whole transcript. Look at frames across the whole video: what is on screen may be the story. Note the date, the place and what was happening in his life, because that is usually the reason a piece matters.

**Leave out, always, unless he says yes to that exact moment:** where he lives or anything that locates it, family, health and medical claims, substances, money, other people's names or stories, and anything a guest asked to keep back. This repository is public, so describe such cuts in the thread, never here.

## 3. Choose
Look for the moment that is happening, not the moment that is explained. His own films of something he was living through have travelled furthest on Instagram, and two open questions on Shorts. Read both as hints: the same clip had 1,024 views on Shorts and 42 on Instagram (December 2026). The first frame shows his face or the scene, never the back of a turn. One complete thought, 20 to 90 seconds, clean first sentence, finished last one. If several recordings tell one story, join them. Two strong clips beat six fair ones, and none is a valid answer.

## 4. Cut and finish
- Open `operations/THE_HUMAN_HAND.md` first, and `MAKING_OS.md` B5 to B8.
- Two speakers, or layouts: cut in Riverside (Cut mode only), captions off, export 1080p at 48 kHz.
- He is alone: export the recording once, then list the pieces to keep under `"cut"` in the job file. Trim pauses to about half a second, but leave the silences that carry the moment. Phone video in daylight: `"skin": 0.5`, and `"light"` on backlit pieces.
- Correct the transcript text by ear and sense. Add every new mishearing to `operations/automation/video/terms.json`.
- **Words that are not his own recording:** settle the telling before the pictures. Who it is, what happens, and why it matters, so a stranger follows it. Find a voice that is acting or speaking, never one reading aloud. Open on the moment with the most at stake, and leave the background out. He judges the finished film, so do not wait on him for a script (2027-01-01, six tellings of one film).
- **When he will speak it, give him beats, not a script to read.** Three to five short prompts in his own phrases, then let him talk. Cut from the take where he is talking. If a passage has to be word for word, such as scripture, he reads that passage only.
- **Him to camera, alone:** choose the few longest passages he said well, before saving any single line. Every line saved adds a cut. Join only where his eyes are on the lens on both sides. If two passages will not join cleanly, drop one.
- For any film with pictures over his words, or more than one source: `dc.py draft` first. Watch it, look at the joins sheet, and settle order and pictures before finishing. A picture with no `"why"` comes out.
- `python3 operations/automation/video/dc.py setup`, then `clip`, `frames`, `cover`. Look at every sheet in `qc/`. PASS means the measured rules hold; the eye and ear still decide.

## 5. Write the copy
`operations/CRAFT_AND_CALIBRATION.md` and `operations/EPISODE_RUNBOOK.md` section 5. His strongest sentence, compressed. Mark your pick and its confidence.

## 6. Build the sheet
Save Riverside's `social_list_uploads` for the coming weeks, then run `operations/automation/plan.py`. It sets the slots, keeps one Reel a day, alternates voices, adds the tags and refuses anything that breaks a ruling. If it lists a FIX, fix it; do not route around it.

## 7. Watch it as a person
Founder, 2026-12-27: nothing we make may carry a "vestige or trace of feeling AI created." The measured checks cannot see this, so it is its own step, done on the finished piece and before he sees anything.
- Go through the piece start to finish as a stranger would, then read the title, hook, caption and cover together, aloud.
- Ask the essence question: does it help someone hear their song, see it as a vision, or bring it into the world (`canon/ESSENCE.md`)? Wonder and beauty count.
- Hold it against what he has kept and what he has rejected: `operations/CRAFT_AND_CALIBRATION.md`, and the last look in `operations/THE_HUMAN_HAND.md` section 5. When he reacts, add a row to its section 6.
- For each public line, point to where he said it. A line nobody said needs a reason to exist.
- If it could have come from anyone, or says less than the silence would, hold it back. Tell him what was held and why, in one line.

**Then the record, whatever tool made the piece.** `python3 operations/automation/ship.py new KIND ship.json FILE`, answer every question from the finished file, then `ship.py check ship.json`. He sees nothing that does not pass (`operations/PUBLICATION_QC.md`, last section).

## 8. One approval
Send one message: the clips, the covers, the sheet, and the one thing most likely to be wrong. His "go" covers the sheet exactly as shown. Anything cut from a conversation, his own clips included, also waits for the guest's written yes (`guest.approved`, the date it came; runbook section 5a).

## 9. After "go"
0. Put his words and the date in the record's `go`, and run `ship.py check ship.json --ship`. If anything changed since he saw it, it stops here.
1. Upload finals and covers to Riverside, put their ids in the job file, run `plan.py` again, and send `schedule.json` as it stands.
2. Read the queue back and check every row against the sheet.
3. Save finals, covers, job file and sheet to project files `studio/<job>/`. Add the recording ids to `studio/intake.json`.
4. Add bank lines (`operations/automation/bank.py validate`).
5. Seven days on, pull views into the job record, and write down what they teach. The same day he reacts, his words go in the taste record; the numbers can wait, his words cannot.

**Never automated:** posting without his go, replies, likes, follows, messages, or contacting anyone.
