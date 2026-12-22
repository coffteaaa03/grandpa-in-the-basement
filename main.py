"""Gift tag one-liner entry for make.fun.

One fictional Christmas gift tag, at most 120 characters, in To/From
tag format. The frozen winning tag turns a house handover into a
custody transfer: the new owners get the house, and they also get
Grandpa, in the basement, until spring. The old owners wrote it like
a cheerful holiday note, which is exactly what makes it land -- a
person was included in the sale, seasonally, and nobody asked him.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. "New owners" and "old
owners" set up a clean property transfer, "the house is yours" is the
ordinary gift, and then the same grammar smuggles in a human being:
"So is Grandpa" makes him part of the fixtures. The basement says
where he lives, "until spring" says how long the new owners bear it,
and Grandpa -- who signed nothing -- is the defenseless person who
pays for the joke. Remove the basement or the season and either the
scene or the sentence the new owners must serve collapses.

Finisher verification (provisional, before any live repo): the tag
is 108 of the 120 allowed characters, the blind challenger scored
it 82 against a Gemini final average of 88.5 (gap 6.5, inside the
ship gate), and the frozen bytes below are re-checked by SHA-256
on every run so this file can never silently ship a variant.
"""

import hashlib
import os

ENTRY = (
    "To: the new owners, From: the old owners \u2014 the house is yours. "
    "So is Grandpa, in the basement, until spring."
)
MAX_ENTRY_CHARS = 120  # bounty gate: one gift tag, at most 120 characters
ENTRY_CHARS = 108  # frozen tag length, asserted in check_entry below
# SHA-256 of the frozen winning tag, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "d269c382b0d90843e3378d871f659753a66ed8b9714635aaf2dded3e6f0900e8"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate."""
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if len(ENTRY) != ENTRY_CHARS:
        raise ValueError("entry length no longer matches the frozen tag")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning tag")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen tag, then write it for the harness."""
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
