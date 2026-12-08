# One-Shot TypeScript Prompt Formula

[![make.fun · one-shot-typescript-prompt-formula](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=ts-prompt-formula)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wx123ai/ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=ts-prompt-formula)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/wx123ai/ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=ts-prompt-formula)

A reusable prompt formula for the
[make.fun bounty](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351):
the text a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass. It sets the agent's role,
spells out concrete engineering constraints (strict typing with no
escape hatches, typed error handling, tests, a clean build and lint
gate), tells the agent how to verify its own work and what proof to
show before calling the app shipped, and stays adaptable across
projects through `[BRACKET]` placeholders and short variants.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output, and it reads
the file back to verify what landed on disk matches the formula
exactly; the checks are written up in `TEST.md`.
