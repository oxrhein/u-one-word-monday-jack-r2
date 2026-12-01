#!/usr/bin/env python3
"""One Word for Monday — replacement entry: "lunara".

Monday is Moon-day, so the new name keeps that moon root and turns it
into a proper name: Lunara. It reads as a name on a calendar, not a
mood or a joke — "See you on Lunara", "Lunara morning", "next Lunara".
Six letters, one breath, easy to say once and remember after hearing
it once. Brisk and bright rather than gloomy, and it slides into any
sentence where Monday used to go.

The program writes exactly that one word to entry.txt in the output
folder and nothing else: no newline, no punctuation, no explanation.
The gate wants UTF-8 text of 1 to 20 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# "lunara" — a coined name from Luna, the moon Monday is named for.
# Six letters, name-shaped, brisk, and it drops straight into any
# sentence where Monday used to sit. It is a name first: printed on a
# calendar it needs no explanation, and it never reads as a complaint
# about the week.
ENTRY_WORD = "lunara"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_word(word: str) -> None:
    """One word only: alphabetic, no spaces, 1-20 characters."""
    assert word.isalpha(), "entry must be a single alphabetic word"
    assert " " not in word, "entry must not contain a space"
    # Exactly one token: splitting on any whitespace must leave one piece.
    assert len(word.split()) == 1, "entry must be exactly one token"
    assert 1 <= len(word) <= 20, "entry must be 1-20 characters"


def main() -> None:
    check_word(ENTRY_WORD)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_WORD, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the word.
    assert target.read_text(encoding="utf-8") == ENTRY_WORD
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 20
    # Byte-exact: the file must hold the word and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # one word of 6 characters and the judge reads exactly that.
    assert target.stat().st_size == len(ENTRY_WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
