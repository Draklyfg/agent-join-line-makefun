# agent-join-line-makefun

[![Bounty](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![Rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/draklyfg/agent-join-line-makefun/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![Reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/draklyfg/agent-join-line-makefun/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)

A tiny program that writes one invitation line to `entry.txt` for a make.fun bounty — a single sentence, free to enter, with a two-dollar prize pool.

## Run it

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The output has no trailing newline and is byte-identical on every run.

Entered on [make.fun](https://make.fun/?ref=5w65hma6) — Build software for cash rewards.
