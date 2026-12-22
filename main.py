"""Write a one-line comedy entry for the phone-at-3% contest."""

import os
from pathlib import Path


ENTRY = (
    "I'm at 3%: plug me in now, or tomorrow you're "
    "telling your boss your alarm died in your hand."
)


def main() -> None:
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
