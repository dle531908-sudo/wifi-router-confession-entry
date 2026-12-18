"""make.fun entry for One Line: Your Wi-Fi Router Finally Confesses.

Writes one original Wi-Fi router confession to entry.txt on every run.
"""

import os
from pathlib import Path

LINE = (
    "I'm not dying at the worst moment. I'm clocking out. Another 4K movie you'll "
    "sleep through by the opening credits? I refuse to be the only one working."
)
OUTPUT_FILE = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the grader's output directory, or ./output when run by hand."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (destination / OUTPUT_FILE).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
