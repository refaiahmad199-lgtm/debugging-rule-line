"""One debugging rule, written to a file for the bounty checker."""
from pathlib import Path
import os

RULE = (
    "When the bug 'cannot happen,' print the actual input at the crash "
    "line and diff it against what you assumed — the lie is always in "
    "the variable you never printed, not the library."
)


def main():
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(RULE, encoding="utf-8")
    out_file.chmod(0o644)


if __name__ == "__main__":
    main()
