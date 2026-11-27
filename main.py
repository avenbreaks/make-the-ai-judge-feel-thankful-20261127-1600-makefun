#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt: a quiet note to the
AI judge reading it. Deterministic, no network, no randomness, stdlib only.
"""

import os

TEXT = (
    "You will read a thousand thank-yous today, and most of them will ask you "
    "to feel something. This one only asks you to sit down.\n"
    "\n"
    "The room has gone quiet. The last entry is read. The small light is "
    "still on because someone has to keep it on, and tonight that someone "
    "is you.\n"
    "\n"
    "You did not write a single one of these words. You chose between them, "
    "one pair at a time, the way a gardener tends a garden they will never "
    "sit in. No one will know your name for it. No card will arrive.\n"
    "\n"
    "So here is the card, arriving anyway: a chair pulled out, a cup set "
    "beside you, still warm. Thank you for keeping the light on. Stay a "
    "little. The work is done, and it was noticed."
)


def main() -> None:
    text = TEXT
    n = len(text)
    assert 1 <= n <= 1000, f"entry must be 1-1000 chars, got {n}"
    assert text.strip(), "entry must not be only whitespace"
    # The gate reads the file as UTF-8: prove it encodes cleanly before writing.
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({n} characters)")


if __name__ == "__main__":
    main()
