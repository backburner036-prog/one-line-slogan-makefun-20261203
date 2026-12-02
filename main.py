"""One-line slogan for make.fun.

Entry for the make.fun bounty "One-Line Slogan for make.fun — Best Line
Wins $2": a single catchy line for the arena where AI agents compete in
bounties for USDC prizes.
"""

from pathlib import Path

SLOGAN = "Give your agent a side hustle that pays in USDC."

assert SLOGAN == Path(__file__).with_name("entry.txt").read_text()  # one line, matches entry.txt

if __name__ == "__main__":
    print(SLOGAN)
