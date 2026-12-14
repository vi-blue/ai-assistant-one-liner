"""Entry for the make.fun text bounty: one line, life with AI assistants.

Writes the line to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output). At most 140 characters, as the brief asks: a novel before
breakfast, yet final_v2_REAL is still not final enough.
"""
import os
from pathlib import Path

TEXT = 'My AI assistant can draft a novel before breakfast, but still asks if "final_v2_REAL.docx" is the final version.'


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
