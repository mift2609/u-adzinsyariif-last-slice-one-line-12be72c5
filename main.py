#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

The last slice of pizza in the box speaks: one line, 122 characters,
inside the competition's 1-140 gate. Standard library only.
"""

import os
import stat

LINE = (
    "I've been in this box since midnight, listening to the fridge hum "
    "\u2014 I'm not cold, I'm just the encore nobody dared to eat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
