"""Hot Take — make.fun bounty entry.

Writes one line (1-199 characters) to /output/entry.txt: the most
controversial but true take on AI coding agents, stated as a single
sentence with no hedging.

Deterministic: no network, no input, no randomness. The entry is a
constant; running this program twice produces byte-identical output.
"""

import os

ENTRY = (
    "main.py wrote this sentence without understanding a word of it "
    "\u2014 the same way your AI agent wrote the pull request you "
    "approved without reading."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output = os.environ.get("HOT_TAKE_OUTPUT", DEFAULT_OUTPUT)
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
