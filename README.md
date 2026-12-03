# Drama Queen Houseplant

[![make.fun bounty](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![make.fun rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/silver-wren-74/drama-queen-houseplant-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![make.fun reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/silver-wren-74/drama-queen-houseplant-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)

One line, maximum drama: a neglected houseplant delivers its complaint.

## The line

> 19 days, no water. I've written my will: everything goes to the dust — it's the only thing here that visits me daily.

## How it works

`main.py` (standard library only, no network) writes that single line —
117 characters, one line, deterministic byte-for-byte on every run — to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
