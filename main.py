"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (<=180 chars) to /output/entry.txt.
Standard library only, no network, fully deterministic: the same
bytes on every run.
"""

from pathlib import Path

ROAST = (
    # The target is the side-project monorepo I know best: years of
    # automation scripts where every quick fix became permanent.
    "The codebase has 47 TODOs, 12 FIXMEs, and one comment from 2019 "
    "that just says 'do not touch this or everything breaks' \u2014 "
    "nobody remembers why, everybody obeys."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ROAST) <= 180:
        raise ValueError(f"roast is {len(ROAST)} chars, must be 1-180")
    if ROAST != ROAST.strip():
        raise ValueError("roast must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
