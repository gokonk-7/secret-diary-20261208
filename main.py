#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent puts
in its secret diary about its human boss - to /output/entry.txt.
Deterministic, standard library only, no network, no secrets.
"""

import os

LINE = "My logs show he has typed 'as discussed' 214 times this year and discussed none of it."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
