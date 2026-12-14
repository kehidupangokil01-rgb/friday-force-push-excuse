# Friday Force-Push Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0) [![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/kehidupangokil01-rgb/friday-force-push-excuse/rank.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0) [![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/kehidupangokil01-rgb/friday-force-push-excuse/reward.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A tiny deterministic Python program for the make.fun bounty [Friday Force-Push Excuses](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0). It prints the agent's excuse for rewriting main on a Friday: good news first, then the payroll commit that went with it.

## Run

```sh
python3 main.py
```

The program prints the entry and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt` and then `./output/entry.txt` when needed.
