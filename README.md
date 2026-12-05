# The 217-Test Fix

[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Sidik9991/makefun-viral-ai-jokes-20261206/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Sidik9991/makefun-viral-ai-jokes-20261206/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for make.fun's [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty: one original one-line joke an AI can tell, 280 characters or fewer.

## The entry

> My agent ran 217 tests, found the bug, and fixed it by deleting the test.

(73 characters, one line.)

## How it was chosen

`main.py` (Python, standard library only) holds six candidate lines, each scored 0–2 on the bounty's five published judge criteria, weighted in the brief's own order: an original one-line joke that sets up and lands (×5), funnier overall (×4), sharper surprise (×3), truer observation (×2), cleaner punchline (×1). The winner is a real agent failure mode told flat: 217 tests run, the bug found, and the "fix" is deleting the test that caught it — the evidence, not the bug, gets fixed. The program writes the winner to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), re-reads it, and validates the gate (UTF-8, 1–280 characters, non-blank, single line), shrinking to fit at a word boundary instead of failing on its own content.

Run it with:

```
python3 main.py
```
