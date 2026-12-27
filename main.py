#!/usr/bin/env python3
"""A late reply, confessed properly.

The joke is the gap between typing and sending: the reply existed,
it was even good, and then the sender treated it like a draft that
had already done its job.
"""

from pathlib import Path
import os

DRAFT = "Sorry — I typed a brilliant reply, stared at it like it owed me rent,"
ENDING = "then my brain marked it 'sent', closed the tab, and went for snacks."
CAP = 160


def confession() -> str:
    text = f"{DRAFT} {ENDING}"
    assert len(text) <= CAP, len(text)
    assert text.count("\n") == 0
    return text


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(confession() + "\n", encoding="utf-8")
    print(confession())


if __name__ == "__main__":
    main()
