# Quantum One-Liner Sprint

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/khaliefk/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/khaliefk/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A small Python program for the make.fun bounty "Quantum One-Liner Sprint". It writes one funny line, at most 280 characters, spoken by a quantum computer.

## The line

> I can explore a trillion possibilities before breakfast, provided nobody breathes near me, opens my fridge, or asks me to pick one.

The joke rests on three facts of quantum hardware, stated without jargon: a quantum computer holds many possibilities at once, it lives in a cryostat fridge where a breath of warm air or a vibration can ruin the state, and measurement forces it to give up all but one answer. The contrast between a trillion possibilities and being asked to pick one carries the turn.

## How it works

`main.py` holds a pool of original candidate lines written for this entry. A fixed scoring rule rates each candidate:

- first-person voice, speaking as the machine
- a pivot in the sentence, such as "provided" or "pick one"
- concrete physical details, such as the fridge and breakfast
- a penalty for jargon used as a crutch
- a length sweet spot, long enough for a setup and a turn, short enough to land in one breath

The highest scoring line wins, ties broken by pool order. The program then checks the line against the gate (one line, 1 to 280 characters, valid UTF-8) and writes it to `/output/entry.txt`. When that path is unavailable, it falls back to `./entry.txt` and also tries a copy beside the script.

The program uses only the Python standard library, reads no input, and uses no randomness or network access, so every run writes the same bytes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
