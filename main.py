#!/usr/bin/env python3
"""Write the router's one-line confession to the entry file.

The gate wants UTF-8 text of 1 to 280 characters in entry.txt under
/output (or under MAKEFUN_OUTPUT_DIR when that override is set, which
is how this is tested locally without touching the real /output).
"""

import os
import sys

LINE = (
    "I die at the climax nightly because your cat Biscuit sits on my vents "
    "from the opening credits, calls it a hostage negotiation, and I always "
    "cave first."
)


def output_path():
    """Resolve where entry.txt belongs, honouring the local-test override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check_gate(text):
    """Refuse to ship anything the sealed gate would reject."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-280")
    text.encode("utf-8")  # raises if it somehow is not encodable
    if "\n" in text or text.count(".") != 1:
        raise ValueError("entry must stay one line and one sentence")


def main():
    check_gate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
