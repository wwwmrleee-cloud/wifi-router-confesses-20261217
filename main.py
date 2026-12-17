"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt
(override with OUTPUT_PATH for local runs).
"""

import os
from pathlib import Path

CONFESSION = (
    "I die at 11:58 every night because you've blamed me 214 times "
    "for buffering your popcorn microwave caused — so I joined it."
)
DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path: str) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(CONFESSION + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))


if __name__ == "__main__":
    main()
