"""Self-Incriminating Bug Lines: The Long Comedy Jam entry.

Writes one funny bug-report subject line to /output/entry.txt.

The joke: the reporter blames the smart fridge for ordering forty
lemons, but the line itself confesses the real cause -- the reporter
leaned on the fridge's touchscreen while looking for the milk, so
their own elbow placed the order. The blunder is unmistakable, the
situation needs no tech knowledge, and the turn lands on the last
few words: all that citrus, and still no milk.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "Bug: my smart fridge ordered 40 lemons because I leaned "
    "on its touchscreen while looking for the milk"
)


def check(line: str) -> str:
    """Return the line if it fits the gate, else raise.

    The gate wants UTF-8 text of 1 to 200 characters, not only
    white space; a subject line should also be a single line.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be one subject line")
    if len(cleaned) > 200:
        raise ValueError(f"entry is {len(cleaned)} chars, over the 200 cap")
    return cleaned


def main() -> None:
    line = check(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
