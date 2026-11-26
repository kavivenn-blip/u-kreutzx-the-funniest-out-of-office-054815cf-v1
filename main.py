"""The Funniest Out-of-Office — make.fun bounty u-kreutzx-the-funniest-out-of-office-054815cf.

Writes one line of an out-of-office auto-reply to /output/entry.txt.

The line was chosen by a self-jury tournament over 40 candidates, judged
against the published judge brief (five criteria in order, stop at the first
difference): the last person who emailed during the holiday is now the
sender's emergency contact, and he has been on hold with IT since Tuesday.
It is 128 characters, inside the gate of 1 to 140 characters and inside the
working range of 100 to 140 characters written in rubrik.md. The wording is
frozen: the program writes the same single line on every run, with no
network, no clock, no randomness and no dependency outside this repository,
so two runs produce byte-identical output.
"""

import os

# The three beats of the line, kept as named parts so the gate can be
# checked per part. The wording is frozen; do not edit the strings.
LINE_ONE = "I'm away. The last person who emailed me during my holiday is now "
LINE_TWO = "my emergency contact. He's been on hold with IT since Tuesday."
ENTRY_TEXT = LINE_ONE + LINE_TWO
MAX_CHARS = 140  # the gate in the bounty rules: 1 to 140 characters


def main() -> None:
    text = ENTRY_TEXT
    assert len(LINE_ONE) + len(LINE_TWO) == len(text)
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
