#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line to entry.txt: the excuse a laptop gives as it
dies at one percent battery. Pure Python standard library, no network,
fully deterministic — two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "One percent left, and I'm spending it all on my farewell tour "
    "\u2014 one show, no encore, and you're not invited."
)


def output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, fall back to /output, then ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 chars"
    assert "\n" not in LINE, "LINE must be a single line"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
