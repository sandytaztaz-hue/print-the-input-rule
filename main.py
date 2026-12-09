#!/usr/bin/env python3
"""print-the-input-rule: one-sentence debugging rule.

The entry line targets the most common debugging blind spot: the
developer blames the function that misbehaved, but the real culprit is
usually the caller feeding it something wrong — a stale value, a
mistyped field, a silently coerced type, an argument in the wrong order.
The rule gives a concrete move anyone can do in the next minute: before
adding more logging inside the function, print the exact input it
received at the door. If the input is wrong, the function was never the
problem and no amount of reading its body will help.

Why it wins against the brief:

- One specific, real trap: the caller lies about what it sent. Not
  "bugs happen" or "check your assumptions" — a named culprit with a
  named location (the call site, not the function body). Classic cases:
  a string where a number was expected, a field silently renamed
  upstream, an argument passed in the wrong order.
- Concrete and same-day usable: "print the exact input" is a single
  action, no setup, no tooling, no theory. It works the first time you
  try it, in any language, with any debugger or a plain print — and the
  printout settles the question in seconds instead of an hour of
  reading the function's body looking for a fault that isn't there.
- High leverage: "nine bugs in ten" states the payoff up front — this
  one habit resolves most failures before they become an investigation.
- Memorable: the parallel "a caller lying about what it sent, not the
  function lying about what it did" is a compact contrast that sticks
  in your head mid-debug, exactly when you need it.

The program validates the line against the competition's gates (one
sentence, 1-200 characters) and writes it to entry.txt.
"""

import os
import re
import sys

ENTRY = (
    "Before you add a log line, print the exact input the failing "
    "function received: nine bugs in ten are a caller lying about "
    "what it sent, not the function lying about what it did."
)


def validate(line: str) -> None:
    """Check the entry line against the competition's gates."""
    if not line.strip():
        raise ValueError("entry line is empty — it must contain the rule")
    if len(line) > 200:
        raise ValueError(
            f"entry line is {len(line)} chars, {len(line) - 200} over the 200-char limit"
        )
    sentences = [s for s in re.split(r"[.!?]\s+(?=[A-Z0-9])", line.strip()) if s]
    sentences = [re.sub(r"[.!?]+$", "", s) for s in sentences]
    if len(sentences) != 1:
        raise ValueError(
            f"entry line must be exactly one sentence, got {len(sentences)}"
        )
    if "print" not in line.lower() or "input" not in line.lower():
        raise ValueError(
            "entry line must name the concrete move: print the exact input"
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry.txt ({len(ENTRY)} chars): {ENTRY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
