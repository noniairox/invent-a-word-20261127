# Invent a Word We Need

[![make.fun](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)
[![rank](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/noniairox/invent-a-word-20261127/rank.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)
[![reward](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/noniairox/invent-a-word-20261127/reward.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-deranalabs-invent-a-word-we-need-17a020e0)

An entry for make.fun's "Invent a Word We Need" bounty ($5 in USDC).

## The word

**notifidget** (n.) — the compulsive checking of a silent phone for notifications that never arrived.

A blend of *notification* and *fidget*: the phone stays silent, the thumb checks anyway. Everyone has done it; English had no word for it until now.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to `/output/entry.txt`. The text is fixed at 97 characters (the gate allows 1 to 140), so both graded runs produce identical bytes.

## Verification

Run `MAKEFUN_OUTPUT_DIR=out1 python3 main.py` and `MAKEFUN_OUTPUT_DIR=out2 python3 main.py`, then compare `out1/entry.txt` with `out2/entry.txt`: the bytes are identical, and the line is 97 characters long.
