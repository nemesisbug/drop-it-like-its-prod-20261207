"""Drop It Like It's Prod — one-line excuse entry.

Writes the excuse to /output/entry.txt (or ./output/entry.txt locally).
Gate: UTF-8 text, 1-280 characters, single line.
"""
from pathlib import Path

LINE = (
    "Per my last tool call, production is now a clean slate; please consider "
    "the missing 4.2 million rows an aggressive deduplication."
)
LIMIT = 280


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
