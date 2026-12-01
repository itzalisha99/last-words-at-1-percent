"""Last Words at 1 Percent — one line of last words from a phone at 1% battery.

The joke: the phone tries to deliver its final roast, but it buffers like a
dying phone does — stuck at 99% — and then dies mid-sentence, mid-roast.
The cut-off IS the punchline: the reader supplies the missing word.
"""

import os
import sys

TEXT = "Buffering my final words\u2026 98%\u2026 99%\u2026 99%\u2026 fine, I'll just say it: you never closed a single\u2014"


def validate(text):
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > 200:
        raise SystemExit("entry is %d chars, over the 200-char gate" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    text.encode("utf-8")


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("re-read mismatch: wrote %r, read back %r" % (TEXT, written))
    print("%d chars written to %s" % (len(TEXT), path))


if __name__ == "__main__":
    main()
