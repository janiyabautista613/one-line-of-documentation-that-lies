"""One Line of Documentation That Lies.

Writes a single line of documentation to entry.txt.
"""

import os

LINE = (
    "On upgrade, the migrator drops all existing tables first "
    "so the new schema starts from a clean state."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
