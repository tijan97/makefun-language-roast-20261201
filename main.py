"""One-Line Language Roast entry.

Writes a single roast line (at most 160 characters) to entry.txt in the
output directory. Python 3.13 standard library only; no network, no
randomness, fully deterministic.
"""

import os
from pathlib import Path

# One line, one language, punch packed into the last few words.
# Kotlin's headline promise is null safety, yet null-pointer crashes still
# happen through platform types and `!!` -- the therapy metaphor lands
# because every Kotlin dev recognises the flinch. "Baggage / boundaries"
# keeps the therapy vocabulary all the way through and cuts the wordier
# "coping mechanisms" middle for a tighter triplet.
ENTRY = (
    "Kotlin is Java after therapy: same baggage, "
    "better boundaries, still flinches at null."
)


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-160")
    if text.count("\n"):
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
