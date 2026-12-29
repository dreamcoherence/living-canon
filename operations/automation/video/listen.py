#!/usr/bin/env python3
"""A second listener: transcribes a finished file on its own and lists every word that differs from the captions.

  listen.py FILE.mp4 FILE.srt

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


def main(f, srt):
    import numpy as np
    model()
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    with ProcessPoolExecutor(os.cpu_count() or 4) as pool:
        heard = [w for part in pool.map(hear, windows(np.frombuffer(raw, np.float32))) for w in part]
    plain = lambda w: re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))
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
    main(*sys.argv[1:])
