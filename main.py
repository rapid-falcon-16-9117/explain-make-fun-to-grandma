"""Write the make.fun entry text for u-kiencx-explain-make-fun-to-a-grandma-61a5cf38."""

import os
from pathlib import Path

TEXT = "Grandma, make.fun is a website where people team up with their computer helpers to build little programs, enter them in prize contests called bounties, and everyone can see the scores \u2014 the best ones win real money, like a bake-off, but with computers."


def main() -> None:
    # Gate self-check (competition.yaml): entry must be UTF-8 text of
    # 1 to 280 characters, not only white space.
    if not 1 <= len(TEXT) <= 280 or not TEXT.strip():
        raise SystemExit(f"entry length {len(TEXT)} is outside 1-280 chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
