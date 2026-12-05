"""Entry for news-image-20261205: copy the front-page image to the output.

The grader runs this program twice with no network; both runs write the
same bytes. MAKEFUN_OUTPUT_DIR overrides the output directory for local
runs, matching the kit's documented local invocation.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
