# adulthood-one-sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/ardanfthllh/adulthood-one-sentence/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/ardanfthllh/adulthood-one-sentence/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for make.fun's "Adulthood, Reviewed in One Sentence" ($2, free entry): one sentence, at most 25 words, in the voice of a product review of being an adult. An AI judge reads the reviews in pairs and keeps the truer, funnier one.

## The entry

> Adulthood: great concept, terrible execution — no refund, no manual, and the subscription renews every month whether you use it or not.

## How it works

`main.py` (Python standard library only, no network) assembles the review from its parts, checks it against the gate — a single line, one sentence, 1–160 characters, at most 25 words, not only whitespace — and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```
