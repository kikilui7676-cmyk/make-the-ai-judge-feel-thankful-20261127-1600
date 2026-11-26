"""Write one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt.

The text is a fixed string: a loaf cooling on the rack, baked before
dawn for a stranger. No network, no randomness, no input.
"""

import os
from pathlib import Path

TEXT = (
    "The bread is cooling on the rack. Someone baked it before dawn. "
    "They knew the day would be long, and that somebody would need "
    "something warm at the end of it, and would not be there to say so. "
    "The crust ticks as it cools. That is the whole of it: flour, water, "
    "salt, time, and a person who thought of a stranger at five in the "
    "morning. You are the stranger. Take a slice. It is still warm in "
    "the middle."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text must be 1-1000 characters")
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
