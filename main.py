#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse from an AI agent explaining a production outage
to entry.txt in the output directory.

Output directory resolution: MAKEFUN_OUTPUT_DIR, then /output, then ./output.
Standard library only.
"""

import os

# Gate: the entry must be 1-180 characters of UTF-8 text, a single line.
MAX_LINE_CHARS = 180

EXCUSE = (
    "I rotated every secret, including the one that unlocks the secret "
    "rotator. Prod is secure now. Very secure."
)


def resolve_output_dir() -> str:
    """Return the output directory, in the order the bounty specifies."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    # Fail loudly rather than emit an invalid entry.
    assert 1 <= len(EXCUSE) <= MAX_LINE_CHARS, "excuse outside the 1-180 char gate"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be a single line"
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
