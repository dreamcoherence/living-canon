#!/usr/bin/env python3
"""A second listener: transcribes a finished file on its own and lists every word that differs from the captions.

  listen.py FILE.mp4 FILE.srt      check a finished file against its captions
  listen.py takes RAW.mp4          a raw one-person video: every sentence, numbered, with safe cut points and repeats marked.
                                   Writes RAW.takes.json (pieces for "cut" in a job file) and RAW.srt.

Founder, 2026-12-28, on a clipped "blankets": "you can't make those types of issues". A caption file says what should
be there. This hears what is. It can guess a word whose end was cut, so still listen to each join it cannot vouch for.
"""
import difflib
import glob
import os
import re
import subprocess
import sys
import tarfile
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import dc

NAME = "sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8"
URL = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{NAME}.tar.bz2"
REC = None


def model():
    try:
        import sherpa_onnx  # noqa: F401
    except ImportError:
        dc.run(sys.executable, "-m", "pip", "install", "-q", "sherpa-onnx")
    if not os.path.exists(f"{dc.HOME}/{NAME}/tokens.txt"):
        os.makedirs(dc.HOME, exist_ok=True)
        tmp = f"{dc.HOME}/listener.tar.bz2"
        urllib.request.urlretrieve(URL, tmp)
        with tarfile.open(tmp) as t:
            t.extractall(dc.HOME, filter="data")
        os.remove(tmp)


def hear(job):
    global REC
    import numpy as np
    import sherpa_onnx
    pcm, t0 = job
    if REC is None:
        d = f"{dc.HOME}/{NAME}/"
        REC = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=d + "encoder.int8.onnx", decoder=d + "decoder.int8.onnx", joiner=d + "joiner.int8.onnx",
            tokens=d + "tokens.txt", num_threads=1, model_type="nemo_transducer")
    quiet = np.zeros(4800, np.float32)
    s = REC.create_stream()
    s.accept_waveform(16000, np.concatenate([quiet, pcm, quiet]))
    REC.decode_stream(s)
    out = []
    for tok, t in zip(s.result.tokens, s.result.timestamps):
        if tok.startswith((" ", "▁")) or not out:
            out.append([t0 + t - .3, tok.strip(" ▁")])
        else:
            out[-1][1] += tok
    return out


def windows(x, longest=24):
    """Cut the sound at its quietest moment every 16 to 24 seconds, so no word is split."""
    import numpy as np
    at, n = 0, 16000
    while at < len(x):
        end = len(x)
        if end - at > longest * n:
            a = at + 16 * n
            seg = x[a:at + longest * n]
            hop = 1600
            level = [(seg[i:i + 2 * hop] ** 2).mean() for i in range(0, len(seg) - 2 * hop, hop)]
            end = a + int(np.argmin(level)) * hop + hop
        yield x[at:end], at / n
        at = end


def plain(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def transcribe(f):
    import numpy as np
    model()
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    with ProcessPoolExecutor(os.cpu_count() or 4) as pool:
        return x, [w for part in pool.map(hear, windows(x)) for w in part]


def takes(f):
    """Sentences with cut points in the quiet around them. The voice's own level says where a word really ends."""
    import json
    import numpy as np
    x, heard = transcribe(f)
    hop = 320                                                   # 20 ms
    db = 20 * np.log10(np.sqrt((x[:len(x) // hop * hop].reshape(-1, hop) ** 2).mean(1)) + 1e-6)
    floor, voice = np.percentile(db, 10), np.percentile(db, 85)
    quiet = db < floor + .35 * (voice - floor)
    at = lambda t: int(np.clip(t * 50, 0, len(db) - 1))

    def ends(t, limit):                                         # first 160 ms of quiet after the last word began
        i, stop = at(t + .08), at(limit)
        while i < stop and not quiet[i:i + 8].all():
            i += 1
        return i / 50
    sents, cur = [], []
    for k, w in enumerate(heard):
        cur.append(w)
        gap = heard[k + 1][0] - w[0] if k + 1 < len(heard) else 9
        if (w[1][-1:] in ".?!" and gap > .3) or gap > 2.5:
            sents.append(cur)
            cur = []
    out, cues = [], []
    for k, s in enumerate(sents):
        nxt = sents[k + 1][0][0] if k + 1 < len(sents) else len(x) / 16000
        end = min(ends(s[-1][0], nxt), nxt)
        prev = out[-1]["end"] if out else 0
        i = at(s[0][0])
        while i > at(prev) and not quiet[max(0, i - 3):i].all():
            i -= 1                                              # back to where the first word really starts
        a, b = max(prev, i / 50 - .1), min(end + .18, (end + nxt) / 2 if nxt > end else end)
        if out:
            out[-1]["to"] = round(min(out[-1]["to"], a), 2)
        out.append({"from": round(a, 2), "to": round(b, 2), "end": end, "text": " ".join(w[1] for w in s),
                    "shown": " ".join(w[1] + (f" [{n[0] - w[0]:.1f}]" if n and n[0] - w[0] > .9 else "")
                                      for w, n in zip(s, s[1:] + [None])),
                    "tight": not quiet[at(b)] or not quiet[at(a)]})
        ph = [s[0]]
        for w, n in zip(s, s[1:] + [None]):                     # captions follow his pauses
            if n is None or (n[0] - w[0] > .8) or (w[1][-1:] in ",;:" and n[0] - w[0] > .45):
                cues.append((ph[0][0], (end if n is None else min(ends(w[0], n[0]), n[0])), [" ".join(q[1] for q in ph)]))
                ph = [n]
            else:
                ph.append(n)
    keys = [[plain(w) for w in o["text"].split()] for o in out]
    for k, o in enumerate(out):
        for j in range(k + 1, min(k + 7, len(out))):
            n = min(len(keys[k]), len(keys[j]))
            if n > 2 and difflib.SequenceMatcher(None, keys[k][:n + 1], keys[j][:n + 1], False).ratio() > .65:
                o["said_again_at"] = j + 1
        print(f"{k + 1:3} {o['from']:7.2f} {o['to']:7.2f} {'TIGHT' if o['tight'] else '     '} "
              f"{'again in ' + str(o['said_again_at']) if 'said_again_at' in o else '':12} {o.pop('shown')}")
        del o["end"]
    base = os.path.splitext(f)[0]
    json.dump(out, open(base + ".takes.json", "w"), indent=1, ensure_ascii=False)
    dc.write_srt(cues, base + ".srt")


def main(f, srt):
    heard = transcribe(f)[1]
    want = [(s, plain(w)) for s, e, t in dc.read_srt(srt) for w in re.split(r"[\s-]+", dc.fix_terms(t)) if plain(w)]
    have = [(t, plain(w)) for t, x in heard for w in re.split(r"[\s-]+", x) if plain(w)]
    m = difflib.SequenceMatcher(None, [w for _, w in want], [w for _, w in have], False)
    n = 0
    for op, a, b, c, d in m.get_opcodes():
        if op == "equal" or "".join(w for _, w in want[a:b]) == "".join(w for _, w in have[c:d]):
            continue
        n += 1
        t = have[min(c, len(have) - 1)][0] if have else 0
        print(f"{int(t // 60)}:{t % 60:04.1f}  captions: {' '.join(w for _, w in want[a:b]) or '(nothing)'}"
              f"  |  heard: {' '.join(w for _, w in have[c:d]) or '(nothing)'}")
    print(f"{len(want)} words in the captions, {len(have)} heard, {n} places to check by ear")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    takes(sys.argv[2]) if sys.argv[1] == "takes" else main(*sys.argv[1:])
