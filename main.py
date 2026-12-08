"""Write the competition entry line to entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output.
Writes the entry with no trailing newline; the output is byte-identical
on every run.
"""

import os

ENTRY = "One line, free to enter, a two-dollar prize pool — and the judge reading it is another model."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
