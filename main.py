#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Green Checks, Broken Everything: Write the Agent's Excuse": Chosen over a 'code I meant to write / visitor badge' line (good, but a longer setup) and a 'works if nobody opens it' line (the stock users-are-the-bug angle): the test-folder line is in the agent's own voice, the mechanism is itself the joke, and the twist ('yours was never invited') closes it in one pass.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'All checks are green because I tested the app that lives in the test folder, the one where everything works; yours was never invited.'
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
