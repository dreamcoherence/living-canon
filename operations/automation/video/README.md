# Video finishing scripts (episode 1 working set)

Status: working scripts, archived as used for episode 1 (2026-12-17 to 2026-12-18). Tier: Living.
They were written in a cloud container. Paths point at `/tmp/...`, and models and fonts must be fetched again in a new container. Change the paths at the top of each script before you reuse it. The standard they serve is `operations/PUBLICATION_QC.md`.

## Pipeline, in order

1. **Export from Riverside without captions.** Captions are off on every edit. Use filler removal in Cut mode only.
2. **Skin retouch, Brian's face only (C+).**
   - `rtc4.py in.mp4 out.mp4 0 [start dur]` runs `skin4.retouch` on every frame. Faces are found by `deshine2.py`, which uses the MediaPipe face detector (`face.tflite`, blaze face short range).
   - Brian is identified by his yellow lens tint, and other faces are left alone.
   - The full episode runs in 120-second chunks with `c4chunk.sh`, a resumable chunk-lock pattern, because background jobs die when a session turn ends.
   - It runs at about 2.4 s a frame at 1080p on 4 cores, so run chunks in parallel.
3. **Captions.** Hand-correct the SRT, then convert it with `toass.py in.srt out.ass`. The style is EB Garamond SemiBold 60, white, a 2.6 px Night halo, no box, and the bottom line at about y 1474.
4. **Hook.** `hook.py "Text" hook.png` renders it (one line by default, `--two` for two). `hookburn.sh in.mp4 hook.png SECONDS TOP out.mp4` burns it at y 330 (one line) or 300 (two). `cropcheck.py clip.mp4 sheet.png` shows the frame, the 4:5 and 3:4 crops, and a later frame. `hookmove.py` is the repair used on 2026-12-20 to move episode 1's high hooks down using a hook-free clean plate.
5. **Final encode.** `fin.sh NN` burns the ASS file and runs two-pass loudnorm to -14 LUFS, -1.5 dBTP, at 48 kHz, in one x264 CRF 17 encode. It then prints the measured I and TP.
6. **Cover frames.**
   - `score2.py` scores every 0.5 s of a clip with MediaPipe FaceLandmarker blendshapes (`face_landmarker.task`).
   - `pick.py` ranks the frames and writes a contact sheet.
   - Choose by eye from the top five.
7. **Covers.**
   - `cover3.py frame.png "Title|line2" out.jpg OFFSET` makes the 1080×1920 cover. OFFSET is the vertical shift of the face; it was 120 for Brian's clip frames.
   - `thumb16.py` makes the 1280×720 long-form thumbnail.
   - Fonts: Fraunces Italic, Inter, EB Garamond.

## C+ parameters (founder approved 2026-12-17: "c looks good")

`skin4`, set in `rtc4.py`:

| Parameter | Value |
|---|---|
| Frequency separation | half resolution |
| `even` | 0.85 |
| `shine` | 0.85, knee at the 58th percentile of face-skin luma |
| `GLINT` | 0.6 |
| `hf_keep` | 0.72 |
| `EVEN_SIG` | 24 |

- Apply this to Brian's face only. Matthew's footage was left untouched in the full episode and smoothed lightly (bilateral, 0.6) in his clips.
- **Rejected (2026-12-17 19:45Z):** a highlight compressor de-shine. It read as grey and "worse". Shine is eased into the surrounding skin colour, never darkened.
