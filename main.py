#!/usr/bin/env python3
"""Write the noodle's one-line Yelp review to the output file."""

import os
import stat
from pathlib import Path

LINE = (
    "★★☆☆☆ Ambiance: fridge hum at 2am. He ate me over the sink in his coat and one shoe, "
    "whispered 'we tell no one' — sir, I was dinner, not evidence."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
