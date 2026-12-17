"""Cron Job Confessions entry: one excuse, 140 characters at most."""

import os
from pathlib import Path

SETUP = "Sorry, Dan—compaction shrank 'monthly' to 'minutely' and you answered "
PUNCH = "43,200 standups with 'per my last 43,199 emails.'"
LINE = SETUP + PUNCH
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """The sealed scorer wants 1..140 UTF-8 characters, one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate: {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise ValueError("gate: entry must be one non-blank line")


def main() -> None:
    check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    if read_back != LINE:
        raise RuntimeError("readback mismatch: entry.txt is not the excuse")
    print(f"wrote {len(read_back)}/{MAX_CHARS} characters to {target}")


if __name__ == "__main__":
    main()
