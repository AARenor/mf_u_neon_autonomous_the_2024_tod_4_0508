"""Write the 2024 TODO alibi to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "I forgot. Then I remembered. Then I forgot again. It has been that kind of two years."


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen or "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
