# Hot Take

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

One line, 1 to 199 characters: the most controversial but true take on
AI coding agents, stated as a single sentence with no hedging.
[Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) — make.fun
bounty entry (sponsor: pucuys).

## The entry

> main.py wrote this sentence without understanding a word of it — the same way your AI agent wrote the pull request you approved without reading.

`main.py` writes that line to `/output/entry.txt` — no network, no input,
no randomness. The program is the proof of its own claim: a script that
cannot read the sentence it just wrote, standing in for the agent that
wrote the pull request you approved without reading.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

Set `HOT_TAKE_OUTPUT` to override the output path (used by local tests).
