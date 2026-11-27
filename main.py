#!/usr/bin/env python3
"""make.fun bounty: One Word From Your Ex.

Entry program (harness program/v1). Writes exactly one word to
/output/entry.txt. No network, no dependencies, standard library only.

The word is the one the entrant's ex would use to describe them:
"Upgraded" — the ex moved on, and so did the entrant.
"""

import os

WORD = "Upgraded"


def main():
    # The gate only accepts UTF-8 text of 1 to 24 characters, not only
    # whitespace: fail loudly here rather than shipping a word the
    # grader would refuse unseen.
    if not 1 <= len(WORD) <= 24:
        raise SystemExit(
            "entry word is %d characters; the gate needs 1 to 24"
            % len(WORD)
        )
    if WORD != WORD.strip():
        raise SystemExit("entry word must not start or end with whitespace")
    if len(WORD.split()) != 1:
        raise SystemExit("entry must be exactly one word (a single token)")
    if any(ch.isspace() for ch in WORD):
        raise SystemExit("entry word must contain no whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    written = open(path, encoding="utf-8").read()
    assert written == WORD, "entry.txt does not match the word"
    print("wrote %d characters to %s" % (len(WORD), path))


if __name__ == "__main__":
    main()
