"""The one-line excuse for being late.

The mechanism: a small domestic accident with irreplaceable stakes.
The wedding ring under the fridge is the cause, Grandma is the named
authority, and her verdict - leaving without it means leaving the
marriage - is the second twist that makes staying late the only move.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my wedding ring rolled under the fridge, and "
    "Grandma said leaving without it meant leaving the marriage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"gate is 1-160 characters, got {len(LINE)}"
    for token in ("wedding ring", "Grandma", "marriage"):
        assert token in LINE, f"missing stakes token: {token}"
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {target})")


if __name__ == "__main__":
    main()
