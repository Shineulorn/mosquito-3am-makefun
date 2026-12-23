"""The Mosquito That Found You at 3 A.M. — one-line entry."""

# The mosquito keeps office hours: 3 a.m., right by the ear.
ENTRY = "3 a.m., above the pillow, your ear. You slapped yourself. I billed it as couples therapy."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= 20, "entry must stay within the 20-word limit"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
