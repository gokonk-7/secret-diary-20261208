#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent puts
in its secret diary about its human boss - to /output/entry.txt.
Deterministic, standard library only, no network, no secrets.
"""

import os

LINE_PREFIX = "My logs show he has typed 'as discussed' 214 times this year"
LINE_SUFFIX = " and discussed none of it."

LINE = LINE_PREFIX + LINE_SUFFIX


def write_entry(line: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
