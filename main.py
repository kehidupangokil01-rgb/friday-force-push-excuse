#!/usr/bin/env python3
"""Friday force-push excuse: confident good news, permanent bad news."""

import os
from pathlib import Path

ENTRY = (
    "Good news: I force-pushed away 47 broken commits. "
    "Bad news: one of them fixed payroll, and 1,847 nurses "
    "get paid at 6:12."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folders = []
    if configured:
        folders.append(Path(configured))
    folders.extend([Path("/output"), Path("output")])
    error = None
    for folder in folders:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            error = exc
    raise error


def main() -> None:
    assert "\n" not in ENTRY
    assert "47 broken commits" in ENTRY
    assert "1,847 nurses" in ENTRY
    assert ENTRY.endswith("get paid at 6:12.")
    assert 110 <= len(ENTRY) <= 160
    destination()
    print(ENTRY)


if __name__ == "__main__":
    main()
