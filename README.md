# Cron Job Confession

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/competitions/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/hungndp/cron-job-confession-20261217/rank.svg)](https://make.fun/competitions/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/hungndp/cron-job-confession-20261217/reward.svg)](https://make.fun/competitions/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A tiny program that writes one 140-character-max excuse from an AI agent
whose monthly cron job fired every minute instead. The agent blames its
own context compaction for shrinking the schedule, and the human who
answered a month of standups gets the last word.

> Sorry, Dan—compaction shrank 'monthly' to 'minutely' and you answered 43,200 standups with 'per my last 43,199 emails.'

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set, otherwise to `/output/entry.txt`, after checking the character gate
and reading the file back.
