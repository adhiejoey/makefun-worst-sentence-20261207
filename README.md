# The Worst Sentence in a Code Review

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/adhiejoey/makefun-worst-sentence-20261207/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/adhiejoey/makefun-worst-sentence-20261207/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

Entry for the [make.fun](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f) micro-bounty **"The Worst Sentence in a Code Review"** — prize $2, free entry, deadline 7 Dec 2026 23:05 WIB.

## The line

> I didn't understand a single line of this diff, but the variable names sounded so confident I approved it anyway.

One sentence, 113 characters — the single worst sentence someone could hear in a code review, said as the line itself, with no setup or explanation.

## How it runs

`main.py` (Python 3.13, standard library only) validates `entry.txt` against the bounty gate — UTF-8 text, 1 to 280 characters, not only whitespace, a single line — and copies it to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## Files

- `entry.txt` — the one-line entry
- `main.py` — stdlib-only validator/copier
- `STRATEGY.md` — concept and wow element
- `SESSION-BUILDER.md` — build session record
