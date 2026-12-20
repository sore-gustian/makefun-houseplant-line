"""Fernie has stopped asking.

One deadpan line from a Boston fern that endured the radiator shelf,
the misting theatre, and one watering schedule too many. The specifics
do the accusing: 42 inches over the radiator, three dropped fronds,
and the 90 mL of lukewarm water that never arrived at the roots.
"""

from pathlib import Path

LINE = (
    "I'm Fernie, Boston fern 42 inches over your radiator: mist the air "
    "if you like, I've dropped three fronds and I'm done asking for "
    "90 mL of lukewarm water."
)


def validate(line: str) -> str:
    """Gate-check Fernie's line before it leaves the shelf."""
    cleaned = line.strip()
    assert cleaned == line, "no stray whitespace around the resignation"
    assert 1 <= len(cleaned) <= 160, len(cleaned)
    assert "\n" not in cleaned and "\r" not in cleaned
    return cleaned


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
