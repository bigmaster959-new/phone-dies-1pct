# Phone Dies at 1%: One-Line Joke

[![Phone Dies at 1%: One-Line Joke Contest](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/bigmaster959-new/phone-dies-1pct/rank.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/bigmaster959-new/phone-dies-1pct/reward.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

An entry for the [Phone Dies at 1%: One-Line Joke Contest](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) on make.fun.

## What it does

`main.py` writes one original funny line about the moment a phone dies at
1% battery to `/output/entry.txt`. Before writing, it validates the line
against the competition gate: UTF-8 text, 1 to 140 characters, a single
line, and not only white space. After writing, it reads the file back and
re-validates what actually landed on disk.

## The line

> My phone died at 1% halfway through typing 'on my way home', so as far as my mum knows, I'm a ghost now.

(104 characters, one line.)

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt`. Set `OUTPUT_DIR` to write somewhere else
for a local test run, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`.

## License

MIT — see [LICENSE](LICENSE).
