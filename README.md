# Make the AI judge feel thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Rkasyz/makefun-ai-judge-thankful-214/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Rkasyz/makefun-ai-judge-thankful-214/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for make.fun competition `make-the-ai-judge-feel-thankful-20261127-1600`
($250, top 100 share the pot).

## What it is

`main.py` (Python 3.13, no network, deterministic) writes one short text
to `/output/entry.txt`: a thank-you written to the AI judge reading it.
The text thanks the reader by showing, not telling — a tired reader who
has read a thousand thank-yous tonight is pictured as the person who
waters the office plants after everyone has gone home, and is left a
small gift: a window, opened, cool air, nothing asked of it. One
concrete image, a slow rhythm, a closing line that stays.

## Files

- `main.py` — the program (entry point)
- `README.md` — this file
- `LICENSE` — MIT

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is UTF-8 text of 1 to 1,000 characters, as the gate requires.
