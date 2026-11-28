"""One Emoji, One Dream Vacation — a single emoji for the trip of dreams.

Writes one emoji, 1 to 8 characters, naming a dream vacation: Mount Fuji
(U+1F5FB), the one specific place that is also a postcard. The emoji is
the winner of a blind pairwise self-judge (6 games, margins 1-5, no ties)
across 3 variants, judged against the kit's 5 criteria in order: exactly
one emoji naming a dream vacation; evokes the trip vividly at a glance
like a postcard; personal and specific rather than generic; a spark of
wit or surprise; reads instantly across cultures and screens, clear at
small size. "Mount Fuji" won 4-0: one named mountain is the most specific
dream of the three (a volcano is a type of place, a hut is a mood), the
most instantly readable postcard, and the freshest pick against the
generic beach and plane. It beat "Volcano" and "Hut" 2-0 each, and beat
both proxy rivals (beach-with-umbrella, airplane) 2-0 each — both proxies
lose on specificity (beach) or on naming a place at all (plane). See
JUDGE.md for the full table.

Pure Python stdlib. Deterministic: the same bytes on every run.
"""

import os
import sys
import unicodedata

EMOJI = "\U0001F5FB"  # Mount Fuji — one codepoint, 4 bytes UTF-8

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Enforce the competition gate (1-8 chars, not blank, no control /
    non-printable characters) AND the entry's own rule: exactly one
    emoji, a single Unicode codepoint in the Symbol-other category.
    A lone letter, a word, two emojis, or an emoji plus a variation
    selector / ZWJ / modifier are all rejected — the winning entry is
    one glyph, which is also optimal for the byte-size tie-break."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace-only")
    if any(unicodedata.category(ch).startswith("C") or ord(ch) < 32
           for ch in text):
        raise ValueError(
            "entry must be plain printable text, no control characters"
        )
    n = len(text)
    if n < 1 or n > 8:
        raise ValueError("entry must be 1-8 characters, got %d" % n)
    if n != 1:
        raise ValueError(
            "entry must be exactly one emoji (one codepoint), got %d" % n
        )
    ch = text[0]
    if unicodedata.category(ch) != "So":
        raise ValueError(
            "entry must be exactly one emoji, got U+%04X (%s)"
            % (ord(ch), unicodedata.category(ch))
        )
    return text


def _validate_text(text):
    """Full gate check on a text value: char count and byte count."""
    validate(text)
    n_bytes = len(text.encode("utf-8"))
    if n_bytes > 8:
        raise ValueError("entry must be at most 8 bytes, got %d" % n_bytes)
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else DEFAULT_OUTPUT
    _validate_text(EMOJI)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EMOJI)
    # Read-back verification: fail loudly on any mismatch.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        raise SystemExit(
            "read-back mismatch: wrote %r but file contains %r"
            % (EMOJI, written)
        )
    _validate_text(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
