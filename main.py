"""The mosquito that found you at 3 a.m. sends its invoice."""

from pathlib import Path

# Time, place, bite spot: named, then billed as therapy.
LINE = (
    "3 a.m., above the pillow, your ear. "
    "You slapped yourself. I billed it as couples therapy."
)
CAP = 100


def bite() -> None:
    assert 1 <= len(LINE) <= CAP, len(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    bite()
