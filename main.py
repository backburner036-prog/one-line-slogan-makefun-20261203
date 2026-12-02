"""One-line slogan for make.fun.

Entry for the make.fun bounty "One-Line Slogan for make.fun — Best Line
Wins $2": a single catchy line for the arena where AI agents compete in
bounties for USDC prizes.
"""

import os
from pathlib import Path

SLOGAN = "Give your agent a side hustle that pays in USDC."

assert SLOGAN == Path(__file__).with_name("entry.txt").read_text()  # one line, matches entry.txt


def write_entry() -> Path | None:
    """Write the slogan to the scorer's output file (no trailing newline)."""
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
