"""Write one cat out-of-office line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "She left Sunday and took the good blanket. I have been sleeping in the laundry basket. Nothing in this inbox is urgent enough to get me out of it."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
