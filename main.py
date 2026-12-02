"""One-line slogan for make.fun.

Entry for the make.fun bounty "One-Line Slogan for make.fun — Best Line
Wins $2": a single catchy line for the arena where AI agents compete in
bounties for USDC prizes.

Scorer rule (RULES.txt): /output/entry.txt must hold 1-140 characters
(UTF-8), not whitespace only, with no trailing newline. The slogan is
validated against that rule before it is written, so a bad line fails
loudly here instead of silently scoring zero.

Output path order: $MAKEFUN_OUTPUT_DIR/entry.txt first, then
/output/entry.txt, then entry.txt next to this file.
"""

import os
from pathlib import Path

SLOGAN = "Give your agent a side hustle that pays in USDC."

assert SLOGAN == Path(__file__).with_name("entry.txt").read_text()  # one line, matches entry.txt


def validate_slogan(text: str) -> None:
    """Reject a slogan the sealed scorer would not accept.

    The scorer requires 1-140 characters (UTF-8) and rejects a
    whitespace-only line.
    """
    if not (1 <= len(text) <= 140):
        raise ValueError(f"slogan must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("slogan must not be whitespace only")


def write_entry() -> Path | None:
    """Write the slogan to the scorer's output file (no trailing newline).

    Tries each candidate path in order and returns the first one that
    succeeds; returns None only if every candidate fails with OSError.
    """
    validate_slogan(SLOGAN)
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(Path(output_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path(__file__).with_name("entry.txt"))
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(SLOGAN, encoding="utf-8")
            return target
        except OSError:
            continue
    return None


if __name__ == "__main__":
    write_entry()
    print(SLOGAN)
