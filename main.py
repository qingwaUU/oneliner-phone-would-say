"""The Funniest Thing Your Phone Would Say.

Entry for the make.fun bounty
"The Funniest Thing Your Phone Would Say"
(u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef).

Writes exactly one line -- the funniest thing the phone would say --
to /output/entry.txt. Standard library only, deterministic, no network.
"""

from pathlib import Path
import os

ENTRY = "I'm at 2%, you're at 2 a.m., and somehow I'm the one who has to stay awake."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
