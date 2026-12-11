"""The Printer Excuse Open — one funny excuse, written to /output/entry.txt.

The program is deliberately tiny and deterministic: it always writes the
same single line, so two runs produce byte-identical output.
"""

import os

EXCUSE = (
    "My printer saw the deadline, panicked, and retired on the spot — "
    "its farewell note just says 'paper jam' in a language nobody speaks."
)


def main() -> None:
    # The sealed scorer only accepts 1-160 characters, so refuse to write
    # anything outside that window rather than shipping an invalid entry.
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 160:
        raise SystemExit(f"excuse is {len(line)} chars, outside 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
