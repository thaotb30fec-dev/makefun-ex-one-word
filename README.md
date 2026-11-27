# One Word From Your Ex

[![make.fun](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/thaotb30fec-dev/makefun-ex-one-word/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/thaotb30fec-dev/makefun-ex-one-word/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

A make.fun `u-brave-eagle-12-one-word-from-your-ex-cfd97ba2` entry: exactly
one word the entrant's ex would use to describe them. $2 to the single
winner; entries close 2026-11-28 12:00 UTC.

## The word

> Upgraded

The ex would say it with a sigh: the entrant did not stay stuck, did not
beg, did not linger — they upgraded. One word, painfully honest, and it
stings precisely because it is true.

## The program

`main.py` (Python 3.13, standard library only) writes the word to
`$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It first checks
the word is exactly one token of 1–24 characters with no whitespace of
any kind, then verifies the written file matches. No network, no clock
reads, no randomness: two runs write the same bytes.

Run it with:

```sh
mkdir -p out && OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint (writes `entry.txt`)
- `entry.txt` — the one-word entry
- `LICENSE` — MIT
- `.makefun/owner.json` — repository-owner claim file
