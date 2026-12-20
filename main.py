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


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
