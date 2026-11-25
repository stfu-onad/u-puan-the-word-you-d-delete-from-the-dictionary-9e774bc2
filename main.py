"""The Word You'd Delete From the Dictionary: one word, erased.

Writes a single word to /output/entry.txt (UTF-8, 1-77 characters).
The word is "irregardless": a word that should never have made it
into the dictionary at all, so deleting it is the joke itself --
the dictionary correcting its own mistake, one erasure undoing
decades of people insisting it counts. Standard library only.
"""

import os

WORD = "irregardless"

MIN_CHARS = 1
MAX_CHARS = 77


def char_count(text):
    return len(text)


def check(text):
    chars = char_count(text)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise SystemExit(
            "char count %d outside %d-%d" % (chars, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if text.strip() != text:
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text.strip():
        raise SystemExit("entry must be a single word on one line")
    if len(text.split()) != 1:
        raise SystemExit("entry must be exactly one word")
    if not text.isalpha():
        raise SystemExit("entry must be a single dictionary word")
    return chars


def main():
    chars = check(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(WORD + "\n")
    print("wrote /output/entry.txt: %d chars" % chars)


if __name__ == "__main__":
    main()
