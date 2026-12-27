#!/usr/bin/env python3
"""
Trace reader: marks the sentence habits that make prose read as machine-made.

Usage:  python3 tools/traces.py FILE [FILE ...]

Prints each habit with its line, then a rate per 100 sentences. It never blocks
and it is not a detector: Foundation, which is locked and loved, shows several of
these habits, and rejected pieces can come out clean. A mark means "a person
should look here and be able to say why it stays."
The standard it serves: operations/THE_HUMAN_HAND.md
"""
import re
import sys

W = r"[\w’'-]+"
HABITS = [
    ("denial then answer", rf"\b(?:is|are|was|were|does|do|did)(?: not|n[’']t)\b[^.?!\n]{{2,90}}[.;:,] (?:it|they|this|that|he|she)(?:[’']s| is| are| was| were)\b"),
    ("denial then answer", r"\bnot (?:just|only|merely|simply)\b|\bnot (?:as|to|because|by|from) [^.?!\n]{2,70}[.,;:] ?(?:but |as |to |because |by |from )"),
    ("denial then answer", r"\bless (?:like|about|a) [^.?!\n]{2,60}(?:and |,)? ?more (?:like|about|a)\b"),
    ("run of denials", r"\b(?:no|not|nothing|never) [^.,;\n]{1,40}[.,;] (?:no|not|nothing|never) \w+"),
    ("matched three", rf"\b(?:a|an|the|more|every|in|to|of) {W}(?: {W})?, (?:a|an|the|more|every|in|to|of) {W}(?: {W})?, (?:and |or )?(?:a|an|the|more|every|in|to|of) {W}"),
    ("drumroll", r"\b(?:the (?:truth|secret|answer|question|point|result|difference|invitation) is\b|here is (?:the|what)|here[’']s (?:the|what)|and yet\.|what if\b|imagine (?:a|if)\b)"),
    ("borrowed depth", r"\b(?:quiet(?:ly|er|est)?|gently|softly|simply|deeply|profound(?:ly)?|sacred|timeless|ancient wisdom|tapestry|testament|whisper(?:s|ed)?|unfold(?:s|ing)?|the space between|hold(?:ing)? space|journey|realm|essence|resonat\w+|embrace)\b"),
    ("rule about everyone", r"(?:^|[.!?] )(?:every|all|no one|everyone|most people|nothing|everything) [^.?!\n]{3,80}[.!?]"),
]


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])[\"”’]?\s+|\n+", text) if re.search(r"\w", s)]


def read(text):
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, pat in HABITS:
            for m in re.finditer(pat, line, re.I):
                found.append((n, name, m.group(0).strip()))
    lengths = [len(s.split()) for s in sentences(text)]
    for i in range(len(lengths) - 3):          # four sentences in a row of nearly one length
        run = lengths[i:i + 4]
        if max(run) - min(run) <= 1 and min(run) > 2:
            found.append((0, "even beat", " / ".join(sentences(text)[i:i + 4])[:120]))
    return found, len(lengths)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for path in sys.argv[1:]:
        found, n = read(open(path, encoding="utf-8").read())
        print(f"\n=== {path} ===")
        for line, name, hit in found:
            print(f"  {'line ' + str(line) if line else 'rhythm':9} {name}: {hit[:110]}")
        print(f"  {len(found)} marks in {n} sentences, {100 * len(found) / max(n, 1):.0f} per 100")


if __name__ == "__main__":
    main()
