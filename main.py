"""One-line elevator excuse for the make.fun bounty.

Writes exactly one line of English (152 characters) to
/output/entry.txt, in the elevator's own first-person voice.
"""

import hashlib
import os

# Pinned so any accidental edit to the line fails loudly instead
# of silently submitting different text than the one reviewed.
EXPECTED_BYTES = 152
EXPECTED_SHA256 = (
    "513fd17f33811bd214b2569ca341625a4092e1290f75831111b70cc38cab8df6"
)

LINE = (
    "I stopped between 6 and 7 because the man in 6D fries garlic "
    "at 3 a.m. and sends the smell down my shaft, so tonight he "
    "can simmer in his own seasoning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
