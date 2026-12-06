#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun entry.

Writes a single brutal roast of the entrant's own Wi-Fi to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1 to 180 characters, not only whitespace.
"""

import os
import sys

# Final roast: the full-bars lie is the most recognisable betrayal,
# and "a liar with excellent posture" is the fresh turn that makes
# the line worth repeating.
ROAST = "My Wi-Fi shows five bars, delivers nothing, and still calls itself connected — a liar with excellent posture."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ROAST.strip()
    if not (1 <= len(text) <= 180) or not text.strip():
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
