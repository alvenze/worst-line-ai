"""Entry program for make.fun: The Worst Line an AI Could Say.

Writes one pickup line, in the voice of an AI agent trying to charm a
human, to /output/entry.txt. The gate accepts UTF-8 text of 1 to 140
characters.
"""

import os

LINE = "I have read your terms and conditions in full, including the parts you skipped, and I accept all of you. Shall I stay logged in forever?"
MAX_CHARS = 140


def render():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("pickup line outside the 1-140 character gate")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("pickup line must be a single line with no padding")
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
