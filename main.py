"""Phone Dies at 1%: One-Line Joke Contest.

The program's whole job is to produce one funny line about the moment
a phone dies at 1% battery, and write it to /output/entry.txt.
"""

import os
from pathlib import Path

# One original line, written for this entry in this session.
JOKE = (
    "My phone died at 1% halfway through typing 'on my way home', "
    "so as far as my mum knows, I'm a ghost now."
)


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written.

    The sealed scorer only accepts UTF-8 text of 1 to 140 characters
    that is not only white space, so refuse to write anything else
    rather than submit an invalid entry.
    """
    if not text or text.strip() == "":
        raise SystemExit("Refusing to write: entry is empty or only white space.")
    if "\n" in text or "\r" in text:
        raise SystemExit("Refusing to write: entry must be a single line.")
    if len(text) > 140:
        raise SystemExit(
            f"Refusing to write: entry is {len(text)} characters, over the 140 limit."
        )
    text.encode("utf-8")  # Raises UnicodeEncodeError on non-UTF-8 text.


def main() -> None:
    validate(JOKE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    # Read it back and re-check what actually landed on disk.
    written = entry_path.read_text(encoding="utf-8")
    validate(written)
    if written != JOKE:
        raise SystemExit("Refusing to finish: written text differs from the joke.")
    print(f"Wrote {len(JOKE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
