"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

Writes one sentence (171 characters, within the 180-character gate)
to /output/entry.txt. Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "By late 2027 agents will ship better everyday apps, not because they "
    "understand users, but because they can disappoint 10,000 of them before "
    "breakfast and fix it by lunch."
)


def main() -> None:
    assert len(ENTRY) <= 180 and ENTRY.endswith(".")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
