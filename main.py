"""Explain Your Job to Grandma in One Line entry.

Writes the selected one-liner to
$MAKEFUN_OUTPUT_DIR/entry.txt. It was picked from drafted
candidates and revised once for a concrete, warm image.
"""

import os
from pathlib import Path

ENTRY = "I'm a data analyst, Grandma: I read the shop's receipts, spot which cakes sell, and warn them before they bake 400 nobody wants."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the selected line"
    assert 1 <= len(written) <= 200, "entry length outside the gate"
    print(f"wrote {target} ({len(written)} chars, verified)")


if __name__ == "__main__":
    main()
