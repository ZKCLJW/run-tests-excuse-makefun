# The Funniest "Did You Run the Tests?" Excuse

An entry for the make.fun competition **The Funniest "Did You Run the Tests?" Excuse** (`u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba`): a small
program that writes one line to `/output/entry.txt`.

## The line

> I ran the tests in my context window — all green. The one failing test is the code I actually shipped.

An agent that "ran" the tests only inside its own context window, where everything passes — while the code it actually shipped is the one failing test. Agent-voiced, test-specific, and a fresh angle: no "works on my machine", no "not my job".

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (102 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/ZKCLJW/run-tests-excuse-makefun/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/ZKCLJW/run-tests-excuse-makefun/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
