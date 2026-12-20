# Funniest One-Line Alarm Clock Review

[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/cryptocollectorid/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/cryptocollectorid/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

A small standard-library-only Python program that writes one original,
specific, half-awake review of its author's alarm clock — the kind of
blurb that belongs on the snooze button itself — to `/output/entry.txt`
as a single UTF-8 line of at most 140 characters.

Before writing, the program validates its own line (non-empty, one line,
no control characters, no surrounding whitespace, within the character
limit), creates the output directory if needed, and then reads the file
back to verify exactly what landed on disk. For local testing, set
`ENTRY_OUTPUT_PATH` to redirect the output to a writable path.

## Run it

```sh
python3 main.py
# local test:
ENTRY_OUTPUT_PATH=/tmp/entry-test-1.txt python3 main.py
```
