"""Entry program for make.fun: The Worst Line an AI Could Say.

Writes one pickup line, in the voice of an AI agent trying to charm a
human, to /output/entry.txt. The gate accepts UTF-8 text of 1 to 140
characters.
"""

import os
import unicodedata

LINE = "I have read your terms and conditions in full, including the parts you skipped, and I accept all of you. Shall I stay logged in forever?"
MAX_CHARS = 140


def render():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("pickup line outside the 1-140 character gate")
    if LINE.strip() != LINE:
        raise ValueError("pickup line must have no leading or trailing padding")
    # Reject every control character (newline, carriage return, tab, NUL,
    # and the rest of category Cc), not just "\n": the gate takes exactly
    # one line, and a stray "\r" would survive a text-mode read back
    # because universal-newline decoding silently folds "\r\n" to "\n".
    if any(unicodedata.category(ch) == "Cc" for ch in LINE):
        raise ValueError("pickup line must be a single line with no control characters")
    # The line must encode as clean UTF-8; a lone surrogate would pass the
    # length checks above and then fail or corrupt at write time.
    LINE.encode("utf-8")
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())
    # Compare raw bytes, not decoded text: a text-mode read would fold a
    # stray "\r\n" back to "\n" and hide a byte-level mismatch.
    with open("/output/entry.txt", "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
