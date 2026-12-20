"""Out-of-office auto-reply entry for the make.fun one-line comedy bounty.

The program writes a single auto-reply line to entry.txt inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable, falling
back to /output when that variable is not set. Only the Python standard
library is used, so the entry runs unchanged in a clean sandbox.
"""

import os
from pathlib import Path

# The entry line itself: a setup that reads like a real away message,
# then a short punchline that hands authority to the houseplant. The
# concrete image keeps it clear of stock away-message cliches, and the
# length stays comfortably inside the 200-character gate.
AUTO_REPLY = (
    "Away until Friday: I've left my desk, my deadlines, and one (1) "
    "houseplant in charge. Direct complaints to the plant."
)

MAX_CHARACTERS = 200


def output_directory() -> Path:
    """Return the directory the grader expects entry.txt to land in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def validate(line: str) -> str:
    """Check the line against the sealed gate before anything is written."""
    if not line.strip():
        raise ValueError("auto-reply line must not be blank")
    if "\n" in line:
        raise ValueError("auto-reply must stay on a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"auto-reply is {len(line)} characters, over the {MAX_CHARACTERS} limit"
        )
    return line


def write_entry(line: str, directory: Path) -> Path:
    """Write the validated line to entry.txt and return its path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    """Validate the auto-reply and publish it as the entry text."""
    line = validate(AUTO_REPLY)
    write_entry(line, output_directory())


if __name__ == "__main__":
    main()
